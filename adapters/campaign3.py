#!/usr/bin/env python3
"""Campaign 3 driver: corrected SA controls, the K2(Q) boundary laboratory (positive control for the
closed loop), the weight-one negative control, and the degree-4 elliptic experiments.

Usage: python3 -B adapters/campaign3.py [k2 | weight1 | sa | elliptic | all]
Outputs under campaign3/.
"""
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boundary_discovery as BD   # noqa: E402
import cycle_algebra as CA        # noqa: E402
import cycle_generators as G      # noqa: E402
import qlin as L                  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "campaign3"


def wj(p, obj):
    p = OUT / p
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, default=str) + "\n")


def fs(x):
    return str(x)


# ---------------------------------------------------------------- SA controls (exact part)
def sa_controls():
    rec = {}
    A = L.mat([[0, 1], [1, 0]])
    R = [L.vec([0, 1])]
    t = L.vec([1, 0])
    e = L.vec([1, 0])
    rec["swap"] = {"words": {str(list(w)): L.classify_word(t, [A], w, R, e) for w in [(), (0,), (0, 0)]},
                   "SA_star": L.sa_star(t, [A], R, 2)}
    P0 = L.mat([[0, 0], [0, 1]])
    rec["annihilating_pi0"] = {"words": {str(list(w)): L.classify_word(t, [P0], w, R, e) for w in [(), (0,)]},
                               "SA_star": L.sa_star(t, [P0], R, 2)}
    # alpha = beta : coordinate involvement without identifiability
    rec["alpha_eq_beta"] = L.identifiability(L.vec([1, 0]), [L.vec([1, -1])], ["0"])
    # zero functional vs nonzero functional with value 0 (affine)
    rec["zero_vs_value_zero"] = {
        "trivial": L.classify_word(L.vec([1, 0]), [L.mat([[0, 0], [0, 0]])], (0,), R, e),
        "nonzero_value_zero": L.identifiability(L.vec([0, 1]), R, ["0"]),
    }
    wj("controls/sa-controls.json", rec)
    return rec


# ---------------------------------------------------------------- K2(Q) laboratory
TARGETS_B = [(2, 3), (3, 2), (2, 2), (5, -1), (-1, 3), (2, 5), (3, 3), (-2, -2)]      # frozen
TARGETS_C = [(6, 7), (F(2, 3), 5), (4, 9), (-3, F(1, 2)), (10, 3)]                    # holdout


H = 10    # height window for the K2 laboratory


def in_window(cyc, h=None):
    h = h or H
    for k in cyc.terms:
        pt = G.point_t(k)
        if pt is None:
            return False
        for c in pt:
            if c == "inf" or abs(c.numerator) > h or c.denominator > h:
                return False
    return True


def k2_lab(blind=120, rounds=24):
    t0 = time.time()
    lib = BD.Library("pt", 3, 2)
    _add = lib.add

    def add_windowed(name, cyc, prov):
        try:
            bd = CA.boundary(cyc)
        except ValueError:
            return False
        if not in_window(bd):
            return False
        return _add(name, cyc, prov)
    lib.add = add_windowed
    for spec in G.random_curves(seed=2026, count=blind):
        cyc = G.realise(spec)
        if cyc is not None:
            lib.add(f"rand{len(lib.chains)}", cyc, {"family": spec[0], "params": spec[1]})
    blind_size = len(lib.chains)
    print("blind library", blind_size, flush=True)
    report = {"blind_library_size": blind_size, "height_window": H, "datasets": {}}

    # Dataset A: known boundaries (positive control of solver and checker)
    import random
    rng = random.Random(7)
    dsA = []
    for k in range(5):
        pick = rng.sample(range(blind_size), 3)
        B = CA.Cycle("pt", 3, 2)
        for j in pick:
            B = B.add(lib.chains[j]["cycle"], rng.choice([1, -1, 2]))
        z = CA.boundary(B)
        if z.is_zero():
            continue
        r = BD.solve(lib, z)
        cert = BD.certificate(lib, z, r["y"]) if r["status"] == "solved" else None
        dsA.append({"target": z.to_json(), "status": r["status"],
                    "certificate_ok": cert and cert["verified_dB_equals_m_z"], "m": cert and cert["m"]})
    report["datasets"]["A_known_boundaries"] = dsA

    # Dataset B/C targets frozen before the search
    def tgt(pt):
        return CA.point_cycle(2, [fs(pt[0]), fs(pt[1])])
    frozen = {"B": [(p, tgt(p)) for p in TARGETS_B], "C": [(p, tgt(p)) for p in TARGETS_C]}
    wj("cycles/k2-frozen-targets.json", {k: [[fs(p[0]), fs(p[1]), z.to_json()] for p, z in v] for k, v in frozen.items()})

    def status_all(dataset):
        return {str(p): BD.solve(lib, z)["status"] for p, z in frozen[dataset]}

    report["blind_status"] = {"B": status_all("B"), "C": status_all("C")}

    # Adaptive loop on dataset B only (C is the holdout)
    trace = []
    for rnd in range(rounds):
        unresolved = [(p, z) for p, z in frozen["B"] if BD.solve(lib, z)["status"] != "solved"]
        if not unresolved:
            break
        p, z = unresolved[rnd % len(unresolved)]
        r = BD.solve(lib, z)
        lam = r["lam"]
        ranked = sorted(lam, key=lambda k: -abs(lam[k]))[:6]       # largest witness weights first
        support = [G.point_t(k) for k in ranked]
        support = [s for s in support if s is not None]
        stalls = sum(1 for t_ in trace if t_["target"] == str(p) and t_["nonzero_on_witness"] == 0)
        stalled = stalls > 0
        specs = ((G.lambda_guided_stage2(support) if stalls >= 2 else []) +
                 (G.lambda_guided_escalated(support) if stalled else []) + G.lambda_guided(support))
        added, useful = [], 0
        for spec in specs:
            cyc = G.realise(spec)
            if cyc is None:
                continue
            bd = CA.boundary(cyc)
            hit = sum(lam.get(k, 0) * x for k, x in bd.terms.items())
            name = f"g{rnd}_{len(lib.chains)}"
            if lib.add(name, cyc, {"family": spec[0], "params": [fs(x) for x in spec[1]],
                                   "generated_from_witness_of": str(p), "round": rnd}):
                added.append({"name": name, "family": spec[0], "params": [fs(x) for x in spec[1]],
                              "lambda_of_boundary": fs(hit)})
                useful += hit != 0
        print(f"round {rnd}: target {p}, support {support}, admitted {len(added)}, useful {useful}", flush=True)
        trace.append({"round": rnd, "target": str(p), "escalation_stage": min(stalls, 2), "witness_support": [[fs(a), fs(b)] for a, b in support],
                      "witness_size": len(lam), "candidates": len(specs), "admitted": len(added),
                      "nonzero_on_witness": useful, "added": added,
                      "status_after": status_all("B")})
    report["adaptive_trace"] = trace
    report["after_B"] = {"B": status_all("B"), "C_holdout_transfer": status_all("C")}
    # separate adaptive phase on the holdout (reported separately from the transfer result)
    traceC = []
    saved = frozen["B"]
    frozen["B"] = frozen["C"]
    for rnd in range(rounds, rounds + 16):
        unresolved = [(p, z) for p, z in frozen["B"] if BD.solve(lib, z)["status"] != "solved"]
        if not unresolved:
            break
        p, z = unresolved[rnd % len(unresolved)]
        lam = BD.solve(lib, z)["lam"]
        ranked = sorted(lam, key=lambda k: -abs(lam[k]))[:6]
        support = [x for x in (G.point_t(k) for k in ranked) if x is not None]
        stalls = sum(1 for t_ in traceC if t_["target"] == str(p) and t_["useful"] == 0)
        stalled = stalls > 0
        specs = ((G.lambda_guided_stage2(support) if stalls >= 2 else []) +
                 (G.lambda_guided_escalated(support) if stalled else []) + G.lambda_guided(support))
        useful = 0
        for spec in specs:
            cyc = G.realise(spec)
            if cyc is None:
                continue
            bd = CA.boundary(cyc)
            hit = sum(lam.get(k, 0) * x for k, x in bd.terms.items())
            if lib.add(f"h{rnd}_{len(lib.chains)}", cyc, {"family": spec[0], "params": [fs(x) for x in spec[1]],
                                                          "generated_from_witness_of": str(p), "round": rnd, "phase": "holdout"}):
                useful += hit != 0
        traceC.append({"round": rnd, "target": str(p), "useful": useful, "escalation_stage": min(stalls, 2)})
        print(f"holdout round {rnd}: {p} useful {useful}", flush=True)
    frozen["B"] = saved
    report["holdout_adaptive_trace"] = traceC
    report["final_status"] = {"B": status_all("B"), "C_holdout": status_all("C")}
    certs = {}
    for ds in ("B", "C"):
        for p, z in frozen[ds]:
            r = BD.solve(lib, z)
            if r["status"] == "solved":
                c = BD.certificate(lib, z, r["y"])
                certs[f"{ds}{p}"] = {"m": c["m"], "verified": c["verified_dB_equals_m_z"], "chains": c["chains"],
                                     "B": c["B"]}
            else:
                certs[f"{ds}{p}"] = {"status": "unresolved", "witness_support":
                                     [list(map(fs, G.point_t(k) or ())) for k in r["lam"]]}
    report["library_size_final"] = len(lib.chains)
    report["seconds"] = round(time.time() - t0, 1)
    wj("certificates/k2-certificates.json", certs)
    wj("experiments/k2-lab.json", report)
    return report


# ---------------------------------------------------------------- weight-one negative control
def weight_one(blind=60):
    """CH^1(Q,1)_Q = Q^* (x) Q != 0.  Proven invariant: mu([a]) = prime-exponent vector of a,
    which annihilates every boundary by Weil reciprocity on P^1 (Nesterenko-Suslin/Totaro)."""
    import random
    import sympy
    rng = random.Random(11)
    lib = BD.Library("pt", 2, 1)
    consts = [-3, -2, -1, 2, 3, 5, F(1, 2)]
    for k in range(blind):
        f = rng.choice([G.S, G.mul(G.lin(rng.choice(consts)), G.inv(G.lin(rng.choice(consts))))])
        g = G.mul(G.lin(rng.choice(consts)), G.inv(G.lin(rng.choice(consts))))
        try:
            cyc, _ = CA.graph_cycle("pt", 2, 1, ["s"], [f, g])
        except (ValueError, CA.SingularError):
            continue
        if CA.info("pt", 2, 1, list(cyc.terms)[0])["admissible"]:
            lib.add(f"w{k}", cyc, {"family": "random-weight1"})

    def mu(cyc):
        v = {}
        for k, c in cyc.terms.items():
            t = G.point_t(k)[0]
            for p, e in sympy.factorint(abs(t.numerator)).items():
                v[p] = v.get(p, 0) + c * e
            for p, e in sympy.factorint(t.denominator).items():
                v[p] = v.get(p, 0) - c * e
        return {p: x for p, x in v.items() if x != 0}
    mu_on_boundaries = all(not mu(c["boundary"]) for c in lib.chains)
    tgt = CA.point_cycle(1, ["2"]).scale(1)
    tgt = CA.Cycle("pt", 1, 1, {list(tgt.terms)[0]: 1})
    r = BD.solve(lib, tgt)
    out = {"library": len(lib.chains), "mu_kills_all_library_boundaries": mu_on_boundaries,
           "mu_of_target": {str(k): str(v) for k, v in mu(tgt).items()},
           "solver_status": r["status"],
           "conclusion": "target [2] is NOT a boundary (certified by the proven invariant mu, not by the finite library)"}
    wj("controls/weight-one-negative-control.json", out)
    return out


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("sa", "all"):
        print(json.dumps(sa_controls(), indent=1, default=str)[:1500])
    if what in ("weight1", "all"):
        print(json.dumps(weight_one(), indent=1))
    if what in ("k2", "all"):
        r = k2_lab()
        print(json.dumps({k: r[k] for k in ("blind_library_size", "blind_status", "final_status", "library_size_final", "seconds")}, indent=1))
        for t in r["adaptive_trace"]:
            print(t["round"], t["target"], "support", t["witness_support"][:6], "admitted", t["admitted"], "useful", t["nonzero_on_witness"])
