"""Campaign 3, sections 7-13 on the actual target: Bloch's cubical complex
z^2(E,5) -> z^2(E,4) -> z^2(E,3) for E/Q (E32: y^2 = x^3 - x, E37: y^2 + y = x^3 - x).

Everything is exact (Singular primary decomposition over Q; python-flint rational linear algebra).
No numerical sampling is used anywhere.

Generators.  A cycle in z^2(E,4) has dimension 1 + 4 - 2 = 3 and is the closure of the graph of
  (P, s, u) |-> (c1, c2, c3, c4),   P in E \\ O,
with c1 = (s-a)/(s-b), c2 = (u-c)/(u-d) (fractional-linear in the parameters, so every "parameter at
infinity" direction lands on c1 = 1 or c2 = 1, i.e. outside the cube) and c3, c4 drawn from a pool of
rational functions in x, y, s, u.  A chain in z^2(E,5) has dimension 4: parameters s, u, v with
c3 = (v-e)/(v-f).  Every candidate is checked on all 3^n faces (cycle_algebra.analyse) and rejected if
inadmissible, not prime, or of the wrong dimension; degenerate cycles are zero in the quotient complex.

Outputs (campaign3/cycles, campaign3/experiments, campaign3/certificates):
  * library of admissible cycles with exact boundaries,
  * d4 d5 = 0 checked on every actual 5-chain,
  * Dataset A (boundaries of 5-chains) and their recovery by the dual-witness solver,
  * Dataset B = nonzero elements of ker(d4) on the span of the 4-cycle library that are not already
    in the span of d5(library) -- the genuinely interesting closed targets --, with dual witnesses.
"""
import json
import random
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import flint

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cycle_algebra as CA          # noqa: E402
import boundary_discovery as BD     # noqa: E402
import qlin as L                    # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "campaign3"

POOL4 = [  # (num, den) in x, y, s, u
    ("x-s", "x-u"), ("y-s", "y-u"), ("x-s", "1"), ("u", "x"), ("y-1", "y+1"), ("x-1", "x+1"),
    ("y", "x"), ("x-s", "x-1"), ("y-u", "y+1"), ("x+u", "x-s"), ("s", "x"), ("y-s", "x-u"),
    ("x", "s"), ("x-2", "u"), ("y+s", "y-s"), ("s-u", "x"),
]
POOL5 = POOL4 + [("x-v", "x-s"), ("y-v", "y-u"), ("v", "x"), ("x-v", "1"), ("s-v", "x"),
         ("x-v", "x-u"), ("y-v", "y-s"), ("v-u", "x"), ("x-s*v", "1"), ("x+v", "y")]


def _distinct(rng, k, lo=-4, hi=4):
    vals = list(range(lo, hi + 1))
    rng.shuffle(vals)
    return vals[:k]


def realise(base, n, coords, params):
    try:
        c, d = CA.graph_cycle(base, n, 2, params, coords)
    except (ValueError, CA.SingularError):
        return None, "not prime / singular error"
    except Exception as e:   # timeout
        return None, f"error {type(e).__name__}"
    g = next(iter(c.terms))
    try:
        A = CA.info(base, n, 2, g)
    except Exception as e:
        return None, f"analyse error {type(e).__name__}"
    if not A["admissible"]:
        return None, "inadmissible"
    if A["degenerate_in"]:
        return None, "degenerate"
    return c, "ok"


def gen4(rng, base):
    a, b, c, d = _distinct(rng, 4)
    while True:   # a parameter occurring in one coordinate only gives a degenerate cycle
        f3, f4 = rng.sample(POOL4, 2)
        txt = "".join(f3 + f4)
        if "s" in txt and "u" in txt:
            break
    co = [(f"s-({a})", f"s-({b})"), (f"u-({c})", f"u-({d})"), f3, f4]
    return co, realise(base, 4, co, ["s", "u"])


def gen5(rng, base):
    a, b, c, d, e, f = _distinct(rng, 6)
    while True:
        f4, f5 = rng.sample(POOL5, 2)
        txt = "".join(f4 + f5)
        if "s" in txt and "u" in txt and "v" in txt:
            break
    co = [(f"s-({a})", f"s-({b})"), (f"u-({c})", f"u-({d})"), (f"v-({e})", f"v-({f})"), f4, f5]
    pos = rng.randrange(5)          # also move the "free" coordinates around
    co = co[3:4] + co[:3] + co[4:] if pos == 0 else co
    return co, realise(base, 5, co, ["s", "u", "v"])


def nullspace(cols, nrows):
    """Exact right nullspace of the matrix with the given columns."""
    if not cols:
        return []
    M = flint.fmpq_mat(nrows, len(cols), [flint.fmpq(cols[j][i].numerator, cols[j][i].denominator) for i in range(nrows) for j in range(len(cols))])
    R, rank = M.rref()
    piv, r = [], 0
    for j in range(len(cols)):
        if r < rank and R[r, j] != 0:
            piv.append(j)
            r += 1
    free = [j for j in range(len(cols)) if j not in piv]
    basis = []
    for fj in free:
        v = [F(0)] * len(cols)
        v[fj] = F(1)
        for r, pj in enumerate(piv):
            x = R[r, fj]
            v[pj] = -F(int(x.p), int(x.q))
        basis.append(v)
    return basis


def run(base="E32", n4=40, n5=25, seed=3, budget=1500):
    t0 = time.time()
    CA.TIMEOUT = 90      # a candidate whose face analysis takes longer is skipped (logged as error)
    rng = random.Random(seed)
    log = {"base": base, "seed": seed, "rejections": {}, "cycles4": [], "chains5": []}
    lib4 = []
    tries = 0
    while len(lib4) < n4 and tries < 6 * n4 and time.time() - t0 < budget / 2:
        tries += 1
        co, (c, why) = gen4(rng, base)
        log["rejections"][why] = log["rejections"].get(why, 0) + 1
        if c is None or any(c.terms.keys() == z.terms.keys() for _, z, _ in lib4):
            continue
        try:
            bd = CA.boundary(c)
        except Exception as e:
            log["rejections"]["boundary error"] = log["rejections"].get("boundary error", 0) + 1
            continue
        lib4.append((co, c, bd))
        print(f"[{time.time()-t0:6.0f}s] Z{len(lib4)-1} {co} |dZ|={len(bd.terms)}", flush=True)
    # 5-chains
    lib = BD.Library(base, 5, 2)
    dd_checks = []
    tries = 0
    while len(lib.chains) < n5 and tries < 6 * n5 and time.time() - t0 < budget:
        tries += 1
        co, (c, why) = gen5(rng, base)
        log["rejections"]["5:" + why] = log["rejections"].get("5:" + why, 0) + 1
        if c is None:
            continue
        try:
            added = lib.add(f"B{len(lib.chains)}", c, {"coords": co})
        except Exception:
            added = False
            why = "boundary error"
        if added:
            dB = lib.chains[-1]["boundary"]
            ddB = CA.boundary(dB)
            dd_checks.append({"chain": f"B{len(lib.chains) - 1}", "n_terms_dB": len(dB.terms),
                              "dd_zero": ddB.is_zero()})
            print(f"[{time.time()-t0:6.0f}s] B{len(lib.chains)-1} {co} |dB|={len(dB.terms)} ddB=0:{ddB.is_zero()}", flush=True)
        else:
            print(f"[{time.time()-t0:6.0f}s] 5-chain rejected: {why}", flush=True)
    log["dd_checks"] = dd_checks
    log["dd_all_zero"] = all(d["dd_zero"] for d in dd_checks)
    # also d3 d4 = 0 on the 4-cycles
    log["d3d4_all_zero"] = all(CA.boundary(bd).is_zero() for _, _, bd in lib4)
    # boundary matrix D4 on span(lib4)
    basis3 = sorted({k for _, _, bd in lib4 for k in bd.terms})
    idx3 = {k: i for i, k in enumerate(basis3)}
    cols = []
    for _, _, bd in lib4:
        v = [F(0)] * len(basis3)
        for k, x in bd.terms.items():
            v[idx3[k]] += x
        cols.append(v)
    ker = nullspace(cols, len(basis3)) if basis3 else [[F(int(i == j)) for i in range(len(lib4))] for j in range(len(lib4))]
    closed_from_lib4 = []
    for v in ker:
        z = CA.Cycle(base, 4, 2)
        for (co, c, _), x in zip(lib4, v):
            if x:
                z = z.add(c, x)
        closed_from_lib4.append((v, z))
    # Dataset A: boundaries of random combinations of 5-chains; recover them
    datasetA = []
    rngA = random.Random(seed + 1)
    for j in range(min(5, len(lib.chains))):
        coefs = {i: rngA.choice([-2, -1, 1, 2]) for i in rngA.sample(range(len(lib.chains)), min(3, len(lib.chains)))}
        z = CA.Cycle(base, 4, 2)
        for i, x in coefs.items():
            z = z.add(lib.chains[i]["boundary"], x)
        if z.is_zero():
            continue
        res = BD.solve(lib, z)
        entry = {"planted": {lib.chains[i]["name"]: x for i, x in coefs.items()}, "status": res["status"]}
        if res["status"] == "solved":
            cert = BD.certificate(lib, z, res["y"])
            entry.update({"m": cert["m"], "verified": cert["verified_dB_equals_m_z"]})
        datasetA.append(entry)
    # Dataset B: closed combinations of 4-cycles; boundary search with dual witness
    datasetB = []
    for v, z in closed_from_lib4:
        if z.is_zero():
            continue
        res = BD.solve(lib, z)
        e = {"combination": {f"Z{i}": str(x) for i, x in enumerate(v) if x}, "n_terms": len(z.terms),
             "status": res["status"]}
        if res["status"] == "solved":
            cert = BD.certificate(lib, z, res["y"])
            e.update({"m": cert["m"], "verified": cert["verified_dB_equals_m_z"]})
        else:
            e["witness_support"] = len(res["lam"])
            e["witness_kills_library"] = BD.witness_kills_library(lib, res["lam"])
        datasetB.append(e)
    # Dataset C (holdout): boundaries of independently generated 5-chains (different seed), frozen before
    # any search; tests whether the library transfers.  A failure only obstructs this library.
    datasetC = []
    rngC = random.Random(seed + 100)
    triesC = 0
    while len(datasetC) < 3 and triesC < 20 and time.time() - t0 < budget * 1.2:
        triesC += 1
        co, (c, why) = gen5(rngC, base)
        if c is None:
            continue
        try:
            z = CA.boundary(c)
        except Exception:
            continue
        res = BD.solve(lib, z)
        e = {"holdout_chain": co, "n_terms": len(z.terms), "status": res["status"]}
        if res["status"] == "witness":
            e["witness_support"] = len(res["lam"])
            e["witness_kills_library"] = BD.witness_kills_library(lib, res["lam"])
        datasetC.append(e)
        print(f"[{time.time()-t0:6.0f}s] holdout {co} -> {res['status']}", flush=True)
    log["datasetC_holdout"] = datasetC
    log.update({
        "n_cycles4": len(lib4), "n_chains5": len(lib.chains),
        "rank_D4_on_library": len(lib4) - len(ker), "dim_ker_D4_on_library": len(ker),
        "n_faces_basis_z2E3": len(basis3),
        "datasetA": datasetA, "datasetB": datasetB,
        "cycles4": [{"coords": co, "n_boundary_terms": len(bd.terms)} for co, _, bd in lib4],
        "chains5": [{"name": c["name"], "coords": c["provenance"]["coords"],
                     "n_boundary_terms": len(c["boundary"].terms)} for c in lib.chains],
        "seconds": round(time.time() - t0, 1),
    })
    return log


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "E32"
    n4 = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    n5 = int(sys.argv[3]) if len(sys.argv) > 3 else 25
    log = run(base, n4, n5)
    (OUT / "experiments").mkdir(parents=True, exist_ok=True)
    (OUT / "experiments" / f"e-cycles-{base}.json").write_text(json.dumps(log, indent=1, default=str))
    print(json.dumps({k: log[k] for k in ("base", "n_cycles4", "n_chains5", "rank_D4_on_library",
                                          "dim_ker_D4_on_library", "dd_all_zero", "d3d4_all_zero",
                                          "rejections", "seconds")}, default=str))
    print("datasetA", log["datasetA"])
    print("datasetB", log["datasetB"])
    print("datasetC", log["datasetC_holdout"])
