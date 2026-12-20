#!/usr/bin/env python3
"""Campaign 2 orchestrator: baseline replay, exact diagnostics, quotient families,
word searches, strategy grid, word-sum identities, controls and the adaptive
exclusion loop.  Every engine call goes through the local Encabulator discovery
companions (discover.py, verify.py, strategy_cli.py, strategy_check.py) and every
problem / evidence / result is persisted under campaign2/.

Usage:  python3 -B adapters/campaign2.py [--enc PATH_TO_companions/discovery] [--quick]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qlin as L          # noqa: E402
import typed_ops as T     # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "campaign2"
STACK = ROOT / "stack"
DEFAULT_ENC = ROOT.parent / "Riemann-Encabulator-2" / "companions" / "discovery"
ENC = Path(os.environ.get("ENCABULATOR_DISCOVERY", DEFAULT_ENC))

ORIGINAL_SHA = {
    "S0": "eec1b1b0cddd782b2713fbeef26252f1f18c0412cdc2dc6b65d20a632030c337",
    "S1a": "072d70595771a965490b2554032ba9ce8b04c561760db3df07a1c32e3f9599e9",
    "S1b": "eba143e7e4f12e30327fd7adb3ff862e825a90348cdb25202b7836445db4401e",
    "S2a": "cc305016a4ded5ff7cd342829d41e918799fdf1c125aebb723a541badf8179db",
    "S2b": "be6b04dd632924823adcceaaaab5cb2edc75ebbe82856c2d72a2af8f26d49e42",
}


# ----------------------------------------------------------------------------- io
def wj(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, sort_keys=False) + "\n")
    return path


def rj(path):
    return json.loads(Path(path).read_text())


def run(script, *args, allow_fail=False):
    cmd = [sys.executable, "-B", str(ENC / script)] + [str(a) for a in args]
    p = subprocess.run(cmd, cwd=ENC, capture_output=True, text=True, timeout=600)
    out = p.stdout.strip()
    try:
        data = json.loads(out) if out else {}
    except json.JSONDecodeError:
        data = {"raw_stdout": out[:2000]}
    if p.returncode != 0:
        data = {"returncode": p.returncode, "stderr": p.stderr.strip()[-1500:], **(data if isinstance(data, dict) else {})}
        if not allow_fail:
            raise RuntimeError(f"{script} {args}: {data}")
    return data


def rel(p):
    return str(Path(p).resolve().relative_to(ROOT))


def strip_metrics(d):
    """Keep the mathematically relevant part of an engine reply (timings are not reproducible)."""
    if not isinstance(d, dict):
        return d
    keep = {}
    for k in ("evidence", "result", "status", "kind", "problem_sha256", "returncode", "stderr"):
        if k in d:
            keep[k] = d[k]
    if "route_evidence" in d:
        keep["route_evidence"] = {"evidence": d["route_evidence"].get("evidence")}
    if "stages" in d:
        keep["stages"] = [{k: s.get(k) for k in ("step", "status", "reason") if s.get(k) is not None}
                          for s in d["stages"]]
    if "trace" in d and "stages" not in d:
        keep["trace"] = [{k: s.get(k) for k in ("step", "status", "reason") if s.get(k) is not None}
                         for s in d["trace"]]
    return keep


# ------------------------------------------------------------------- engine calls
def engine_observable(problem, tag, folder, route="direct", reuse=None):
    """discover.py + verify.py on an observable problem; persist everything."""
    d = OUT / folder
    pp = wj(d / f"{tag}.problem.json", problem)
    ev = d / f"{tag}.{route}.evidence.json"
    if ev.exists():
        ev.unlink()
    args = [pp, "--route", route, "--write-evidence", ev]
    if reuse:
        args += ["--reuse", reuse]
    out = run("discover.py", *args)
    ver = run("verify.py", pp, ev, allow_fail=True)
    rec = {
        "problem": rel(pp), "route": route, "evidence": rel(ev),
        "certificate": out["evidence"]["certificate"],
        "problem_sha256": out["evidence"]["problem_sha256"],
        "verify": {k: ver.get(k) for k in ("status", "kind", "problem_sha256", "returncode", "stderr") if k in ver},
        "reuse_review": [s for s in out.get("trace", []) if s.get("step") == "review_reuse"],
    }
    if "route_evidence" in out:
        rp = wj(d / f"{tag}.{route}.route_evidence.json", out["route_evidence"]["evidence"])
        qp = wj(d / f"{tag}.{route}.quotient_problem.json", out["route_evidence"]["problem"])
        qv = run("verify.py", qp, rp, allow_fail=True)
        rec["route_evidence"] = rel(rp)
        rec["route_evidence_verify"] = {k: qv.get(k) for k in ("status", "kind") if k in qv}
        cert = out["route_evidence"]["evidence"]["certificate"]
        rec["quotient_dimension"] = len(cert["basis"])
    return rec


def engine_quotient(problem, tag, folder):
    d = OUT / folder
    pp = wj(d / f"{tag}.quotient.json", problem)
    ev = d / f"{tag}.quotient.evidence.json"
    if ev.exists():
        ev.unlink()
    out = run("discover.py", pp, "--write-evidence", ev)
    ver = run("verify.py", pp, ev, allow_fail=True)
    cert = out["evidence"]["certificate"]
    return {
        "problem": rel(pp), "evidence": rel(ev),
        "problem_sha256": out["evidence"]["problem_sha256"],
        "dimension": len(cert["basis"]), "basis": cert["basis"], "actions": cert["actions"],
        "output_map": cert["output_map"],
        "verify": {k: ver.get(k) for k in ("status", "kind") if k in ver},
    }


def engine_strategy(problem_path, tag, folder, mode=None, policy=None, knowledge=None,
                    write_knowledge=False, max_work=None):
    d = OUT / folder
    ev = d / f"{tag}.strategy.evidence.json"
    kn = d / f"{tag}.knowledge.json"
    for p in (ev, kn):
        if p.exists():
            p.unlink()
    args = [problem_path, "--write-evidence", ev]
    if mode:
        args += ["--mode", mode]
    if policy:
        args += ["--policy", policy]
    if knowledge:
        args += ["--knowledge", knowledge]
    if write_knowledge:
        args += ["--write-knowledge", kn]
    if max_work:
        args += ["--max-work", max_work]
    out = run("strategy_cli.py", *args, allow_fail=True)
    rec = {"mode": mode or "auto", "policy": policy or "qualified",
           "result": out.get("result"), "status": out.get("status"),
           "auxiliary": bool(out.get("auxiliary")),
           "stages": [s.get("step") + ":" + str(s.get("status")) + (":" + s["reason"] if s.get("reason") else "")
                      for s in out.get("stages", [])],
           "returncode": out.get("returncode", 0)}
    if out.get("reason"):
        rec["reason"] = out.get("reason")
    if out.get("returncode"):
        rec["stderr"] = out.get("stderr")
    if ev.exists():
        chk = run("strategy_check.py", problem_path, ev, allow_fail=True)
        rec["check"] = {k: chk.get(k) for k in ("status", "result", "returncode", "stderr") if k in chk}
        rec["evidence"] = rel(ev)
    if write_knowledge and kn.exists():
        rec["knowledge"] = rel(kn)
    return rec


# ------------------------------------------------------------- problem builders
def diag(vals):
    n = len(vals)
    return [[str(vals[i]) if i == j else "0" for j in range(n)] for i in range(n)]


def unit(n, i, c=1):
    return [str(c) if j == i else "0" for j in range(n)]


def baseline_problems():
    L0 = rj(STACK / "L0_realizations_vanish.problem.json")
    L1 = rj(STACK / "L1_plus_borel_pairing.problem.json")
    n = 9
    s1a = dict(L1, target=unit(n, 7))
    link_pair = ["-1", "0", "0", "0", "0", "0", "0", "1", "0"]     # <alpha,gamma> = alpha
    link_spec = ["-1", "0", "0", "1", "0", "0", "0", "0", "0"]     # sp_v(alpha) = alpha
    s2a = dict(L1, rows=L1["rows"] + [link_pair], rhs=L1["rhs"] + ["0"])
    s2b = dict(L1, rows=L1["rows"] + [link_spec], rhs=L1["rhs"] + ["0"])
    return {"S0": L0, "S1a": s1a, "S1b": L1, "S2a": s2a, "S2b": s2b}


def close_rows(rows, ops):
    """Close a set of *universal* relations under the operator action (row -> row*A)."""
    basis = L.span_basis([L.vec(r) for r in rows])
    frontier = list(basis)
    while frontier:
        new = []
        for r in frontier:
            for a in ops:
                w = L.vecmat(r, a)
                if not L.in_span(w, basis):
                    basis = L.span_basis(basis + [w])
                    new.append(w)
        frontier = new
    return basis


# Families of finite *models*.  Every entry below is a scalar/companion fact from the
# typed registry; nothing else is invented.
def family_Q0():
    b = baseline_problems()["S1b"]
    return {"name": "Q0 baseline (psi^2, [2]^*)", "dimension": 9, "operators": b["operators"],
            "rows": b["rows"], "target": b["target"], "alpha": unit(9, 0),
            "op_names": ["psi2", "mul2"], "inputs": ["typed: psi_k", "typed: mul_n_pull"]}


def family_Q1():
    f = family_Q0()
    n = 9
    ident = diag([1] * n)
    zero = diag([0] * n)
    return dict(f, name="Q1 + Chow-Kunneth projectors (pi^1 = id, pi^0 = 0 on the h1 summand)",
                operators=f["operators"] + [ident, zero], op_names=f["op_names"] + ["pi1", "pi0"],
                inputs=f["inputs"] + ["typed: pi1", "typed: pi0"])


def family_Q2(d=1):
    """CM by Q(sqrt(-d)): coordinates (x, theta x) for x in {alpha, r_D, r_l, sp}."""
    n = 8
    theta = [["0"] * n for _ in range(n)]
    for k in range(4):
        i, j = 2 * k, 2 * k + 1
        # column vector (a, theta a) -> (theta a, theta^2 a) = (theta a, -d a)
        theta[i][j] = "1"
        theta[j][i] = str(-d)
    psi2 = diag([4] * n)
    mul2 = diag([2] * n)
    rows = [unit(n, i) for i in range(2, n)]
    return {"name": f"Q2 CM by Q(sqrt(-{d})) (theta^2 = -{d})", "dimension": n,
            "operators": [psi2, mul2, theta], "rows": rows, "target": unit(n, 0), "alpha": unit(n, 0),
            "op_names": ["psi2", "mul2", "theta"], "inputs": ["typed: cm_theta", "typed: psi_k", "typed: mul_n_pull"]}


def family_Q3():
    """Quadratic L/K: coordinates (a, sigma a, r(a), r(sigma a), N a) with N = cor."""
    n = 5
    sigma = [["0"] * n for _ in range(n)]
    sigma[0][1] = sigma[1][0] = "1"
    sigma[2][3] = sigma[3][2] = "1"
    sigma[4][4] = "1"
    psi2 = diag([4] * n)
    rows = [unit(n, 2), unit(n, 3), ["-1", "-1", "0", "0", "1"]]   # r=0, cor(a) = a + sigma a
    return {"name": "Q3 Galois descent / transfer (quadratic L/K)", "dimension": n,
            "operators": [psi2, sigma], "rows": rows, "target": unit(n, 0), "alpha": unit(n, 0),
            "op_names": ["psi2", "sigma"], "inputs": ["typed: res", "typed: cor", "typed: psi_k"]}


def family_Q4():
    """Kimura/Kunnemann tensor square: coordinates (a, s = a(x)a, b in H^{-2}(K,Q(3)), r(a))."""
    n = 4
    psi2 = diag([4, 16, 16, 4])
    mul2 = diag([2, 4, 4, 2])
    rows = [unit(n, 2), ["0", "1", "-1", "0"], unit(n, 3)]   # Borel b=0, Prop K: s = iota(b), r(a)=0
    return {"name": "Q4 tensor square through Sym^2 M1(E) = Q(1)[2] (p even)", "dimension": n,
            "operators": [psi2, mul2], "rows": rows, "target": unit(n, 0), "alpha": unit(n, 0),
            "op_names": ["psi2", "mul2"], "inputs": ["P6 Prop K (needs I-KUN)", "Borel"]}


def family_Q5a():
    """Q0 plus a *hypothetical* transport endomorphism T (x_0 <- x_3).  Endomorphisms only move
    values; they cannot express injectivity, so this family documents that failure mode."""
    f = family_Q0()
    n = 9
    T = [["0"] * n for _ in range(n)]
    T[0][3] = "1"      # (T x)_0 = x_3
    for i in range(1, n):
        T[i][i] = "1"
    return dict(f, name="Q5a Q0 + hypothetical transport endomorphism (x_0 <- sp_v) [OPEN, operator form]",
                operators=f["operators"] + [T], op_names=f["op_names"] + ["transport_sp"],
                inputs=f["inputs"] + ["HYPOTHESIS transport (operator form)"])


def family_Q5b():
    """Q0 plus the hypothetical link *relation* sp_v(alpha) = alpha (S2b row)."""
    f = family_Q0()
    return dict(f, name="Q5b Q0 + hypothetical link relation sp_v injective on alpha [OPEN = OB-8]",
                rows=f["rows"] + [["-1", "0", "0", "1", "0", "0", "0", "0", "0"]],
                inputs=f["inputs"] + ["HYPOTHESIS link_spec (OPEN; equivalent to OB-8)"])


def frobenius_control(a=2, qf=5, w=2):
    """Finite-field control (Soule's argument): coordinates (alpha, alpha o pi).
    pi = Frobenius endomorphism of M1(E_v), P(T) = T^2 - a T + qf, acting by right composition;
    universal relation: alpha o pi = qf^w alpha (Frobenius acts by qf^w on weight w)."""
    C = [["0", "1"], [str(-qf), str(a)]]     # (x0,x1)=(alpha, alpha pi) -> (alpha pi, alpha pi^2)
    lam = qf ** w
    r = [str(-lam), "1"]
    rows = close_rows([r], [L.mat(C)])
    return {"name": f"F-Frob control: E/F_{qf}, a_v={a}, weight {w}", "dimension": 2,
            "operators": [C], "rows": [L.svec(x) for x in rows], "target": ["1", "0"], "alpha": ["1", "0"],
            "op_names": ["frob"], "inputs": ["Soule 1984 (Frobenius = qf^w)", "End(M1)=End(E) (x) Q"],
            "P_at_lambda": str(lam * lam - a * lam + qf)}


def qt_control():
    """Q(t) control (P0): coordinates (alpha, residues d_x alpha, beta in H^0(Q,Q(2)))."""
    n = 3
    psi2 = diag([4, 2, 4])
    rows = [unit(n, 1), unit(n, 2), ["1", "0", "-1"]]   # residues land in 0; Borel; exactness alpha = pi^* beta
    return {"name": "Q(t) control: localization + homotopy invariance", "dimension": n,
            "operators": [psi2], "rows": rows, "target": unit(n, 0), "alpha": unit(n, 0),
            "op_names": ["psi2"], "inputs": ["P0 (localization, A1-invariance)", "Borel"]}


def mw_control():
    """Mordell-Weil control: beta in E(K)(x)Q nonzero (observation beta=1) and beta(x)beta = 0."""
    n = 3
    psi2 = diag([2, 4, 4])
    rows = [unit(n, 0), unit(n, 2), ["0", "1", "-1"]]
    return {"name": "Mordell-Weil control for Prop K", "dimension": n, "operators": [psi2],
            "rows": rows, "rhs": ["1", "0", "0"], "target": unit(n, 1), "alpha": unit(n, 0),
            "op_names": ["psi2"], "inputs": ["rank E(K) >= 1", "weight one H^2(K,Q(1)) = 0"]}


def to_observable(fam, word=None, target=None):
    p = {"kind": "observable", "dimension": fam["dimension"], "operators": fam["operators"],
         "rows": fam["rows"], "rhs": fam.get("rhs", ["0"] * len(fam["rows"])),
         "target": target or fam["target"], "word": list(word or [])}
    return p


def to_quotient(fam, outputs=None):
    return {"kind": "quotient", "dimension": fam["dimension"], "operators": fam["operators"],
            "outputs": outputs or [fam["target"]]}


# ------------------------------------------------------------------ sections
def section1(rep):
    probs = baseline_problems()
    res = {}
    for tag, p in probs.items():
        rec = {"layer": tag}
        rec["direct"] = engine_observable(p, tag, "baseline", "direct")
        rec["quotient_route"] = engine_observable(p, tag, "baseline", "quotient")
        sha = rec["direct"]["problem_sha256"]
        rec["original_sha256"] = ORIGINAL_SHA[tag]
        rec["sha_match"] = sha == ORIGINAL_SHA[tag]
        pp = OUT / "baseline" / f"{tag}.problem.json"
        rec["strategy"] = engine_strategy(pp, tag, "baseline", policy="quotient-auto", write_knowledge=True)
        alpha = unit(9, 0)
        rec["diagnostics"] = L.diagnostics(p, alpha)
        rec["obstruction"] = L.obstruction_certificate(p)
        res[tag] = rec
    rep["section1"] = res
    wj(OUT / "baseline" / "baseline-replay.json", res)
    return res


def all_families():
    return [family_Q0(), family_Q1(), family_Q2(1), family_Q2(3), family_Q3(), family_Q4(), family_Q5a(), family_Q5b(),
            frobenius_control(), qt_control(), mw_control()]


def visibility(fam, maxlen):
    ops = [L.mat(a) for a in fam["operators"]]
    R = close_rows(fam["rows"], []) if fam["rows"] else []
    t = L.vec(fam["target"])
    alpha = L.vec(fam["alpha"])
    stats = {"words": 0, "controlled": 0, "trivial_controlled": 0, "detecting": 0, "first_detecting": None,
             "first_controlled_nontrivial": None}
    for w in L.words(len(ops), maxlen):
        stats["words"] += 1
        f = L.word_functional(t, ops, list(w))
        if L.in_span(f, R):
            stats["controlled"] += 1
            if all(x == 0 for x in f):
                stats["trivial_controlled"] += 1
            else:
                if stats["first_controlled_nontrivial"] is None:
                    stats["first_controlled_nontrivial"] = list(w)
            if sum(x * y for x, y in zip(f, alpha)) != 0:
                stats["detecting"] += 1
                if stats["first_detecting"] is None:
                    stats["first_detecting"] = list(w)
    return stats


def section3(rep):
    res = []
    for k, fam in enumerate(all_families()):
        tag = f"F{k}"
        q = engine_quotient(to_quotient(fam), tag, "quotients")
        ob = to_observable(fam)
        dg = L.diagnostics(ob, fam["alpha"])
        oc = L.obstruction_certificate(ob)
        e = engine_observable(ob, tag, "quotients", "quotient")
        res.append({"tag": tag, "name": fam["name"], "op_names": fam["op_names"], "inputs": fam["inputs"],
                    "quotient": q, "observable_quotient_route": e, "diagnostics": dg, "obstruction": oc,
                    **({"P_at_lambda": fam["P_at_lambda"]} if "P_at_lambda" in fam else {})})
    rep["section3"] = res
    wj(OUT / "quotients" / "quotient-families.json", res)
    return res


def section4(rep, maxlen):
    """Word search: exhaustive exact enumeration + engine confirmation of characteristic words."""
    res = []
    for k, fam in enumerate(all_families()):
        tag = f"F{k}"
        stats = visibility(fam, maxlen if len(fam["operators"]) <= 3 else max(2, maxlen - 2))
        nops = len(fam["operators"])
        sample = [[]] + [[i] for i in range(nops)]
        if nops >= 2:
            sample += [[0, 1], [1, 0]]
        if "pi1" in fam["op_names"]:
            i = fam["op_names"].index("pi1")
            sample += [[i, 0, i], [i, 1, i]]
        if "pi0" in fam["op_names"]:
            sample += [[fam["op_names"].index("pi0")]]
        # reuse the quotient route evidence of the empty word (same operators and target)
        # (an empty word produces no quotient route evidence, so the source is the word [0])
        base = engine_observable(to_observable(fam, [0]), f"{tag}_base", "words", "quotient")
        reuse = OUT / "words" / f"{tag}_base.quotient.route_evidence.json"
        checks = []
        for w in sample:
            name = f"{tag}_w" + "".join(map(str, w))
            e = engine_observable(to_observable(fam, w), name, "words", "quotient", reuse=reuse)
            local = L.forced(L.vec(fam["target"]), [L.mat(a) for a in fam["operators"]], w,
                             [L.vec(r) for r in fam["rows"]])
            checks.append({"word": w, "engine": e["certificate"]["kind"], "verify": e["verify"].get("status"),
                           "reuse_review": [r.get("status") for r in e["reuse_review"]],
                           "local_forced": local,
                           "agree": (e["certificate"]["kind"] == "forced") == local})
        res.append({"tag": tag, "name": fam["name"], "max_length": maxlen, "exhaustive": stats,
                    "engine_checks": checks, "base_quotient_dim": base.get("quotient_dimension")})
    rep["section4"] = res
    wj(OUT / "words" / "word-search.json", res)
    return res


MODES = ["auto", "direct", "classical", "structured", "compose", "fixed"]
POLICIES = ["qualified", "research", "quotient-auto", "quotient-ordered", "quotient-growth"]


def section5(rep):
    res = {}
    long_word = [0, 1] * 10       # longer than dimension*operators -> quotient attempt
    cases = {"S0": baseline_problems()["S0"], "S2b": baseline_problems()["S2b"],
             "Frob": to_observable(frobenius_control(), [0] * 5)}
    for tag, prob in cases.items():
        p = dict(prob)
        if tag != "Frob":
            p["word"] = long_word
        pp = wj(OUT / "strategy" / f"{tag}.long.problem.json", p)
        runs = []
        for m in MODES:
            runs.append(engine_strategy(pp, f"{tag}.mode-{m}", "strategy", mode=m))
        for pol in POLICIES:
            runs.append(engine_strategy(pp, f"{tag}.policy-{pol}", "strategy", policy=pol,
                                        write_knowledge=pol == "quotient-auto"))
        kn = OUT / "strategy" / f"{tag}.policy-quotient-auto.knowledge.json"
        feedback = []
        if kn.exists():
            for pol in ("quotient-ordered", "quotient-growth", "quotient-auto"):
                r = engine_strategy(pp, f"{tag}.reuse-{pol}", "strategy", policy=pol, knowledge=kn)
                r["reuse_admitted"] = any(s.startswith("review_reuse:complete") for s in r["stages"])
                feedback.append(r)
        res[tag] = {"problem": rel(pp), "runs": runs, "knowledge_feedback": feedback}
    rep["section5"] = res
    wj(OUT / "strategy" / "strategy-grid.json", res)
    return res


def ksym(n_dim=2):
    """Koszul swap on V(x)V for an odd 2-dim V (realization of M1): tau(u(x)v) = -v(x)u."""
    n = n_dim * n_dim
    tau = [[F(0)] * n for _ in range(n)]
    for i in range(n_dim):
        for j in range(n_dim):
            tau[j * n_dim + i][i * n_dim + j] = F(-1)
    I = L.identity(n)
    esym = [[(I[r][c] + tau[r][c]) / 2 for c in range(n)] for r in range(n)]
    ealt = [[(I[r][c] - tau[r][c]) / 2 for c in range(n)] for r in range(n)]
    return tau, esym, ealt


def word_sum_identities():
    """(name, operators, masks, weights, bridge, bridge_status)"""
    ids = []
    Q0 = family_Q0()
    ids.append(("commutator [psi2,[2]^*] = 0 (Q0)", [L.mat(a) for a in Q0["operators"]], [[0, 1], [0, 1]],
                ["0", "1", "-1", "0"], "psi^k commutes with pullbacks (functoriality of Adams operations)",
                "STANDARD_INPUT_VERIFIED"))
    tau, es, ea = ksym()
    I4 = L.identity(4)
    ids.append(("Sym projector e^2 - e = 0 (Koszul, odd M1)", [es, I4], [[0, 1], [0, 1]], ["1", "-1", "0", "0"],
                "e_sym = (1+tau)/2 with the Koszul sign rule for odd M1 (Kimura)", "STANDARD_INPUT_UNVERIFIED"))
    ids.append(("orthogonality e_alt e_sym = 0", [es, ea], [[0, 1], [0, 1]], ["0", "1", "0", "0"],
                "same", "STANDARD_INPUT_UNVERIFIED"))
    ids.append(("orthogonality e_sym e_alt = 0", [es, ea], [[0, 1], [0, 1]], ["0", "0", "1", "0"],
                "same", "STANDARD_INPUT_UNVERIFIED"))
    ids.append(("e_sym + e_alt = id", [es, ea, I4], [[0, 1, 2]], ["1", "1", "-1"], "same", "PROVED"))
    Q2 = family_Q2(3)
    th = L.mat(Q2["operators"][2])
    ids.append(("CM theta^2 + 3 = 0 (Q(sqrt-3))", [th, L.identity(8)], [[0, 1], [0, 1]], ["1", "0", "0", "3"],
                "theta in End(E) with minimal polynomial T^2+3", "STANDARD_INPUT_UNVERIFIED"))
    # pull-push on realization of h(E) = h0 + h1(2) + h2 for n=2
    pull = L.mat(diag([1, 2, 2, 4]))
    push = L.mat(diag([4, 2, 2, 1]))
    ids.append(("pull-push [2]_*[2]^* = 4", [pull, push, L.identity(4)], [[0, 2], [1, 2]], ["1", "0", "0", "-4"],
                "[n]_*[n]^* = deg[n] = n^2 (projection formula)", "STANDARD_INPUT_VERIFIED"))
    # transfer model V = V_K + V_L (dim 1 + 2): res: x_K -> (x,x); cor: (a,b) -> a+b
    res = L.mat([["0", "0", "0"], ["1", "0", "0"], ["1", "0", "0"]])
    cor = L.mat([["0", "1", "1"], ["0", "0", "0"], ["0", "0", "0"]])
    PK = L.mat(diag([1, 0, 0]))
    sig = L.mat([["0", "0", "0"], ["0", "0", "1"], ["0", "1", "0"]])
    PL = L.mat(diag([0, 1, 1]))
    ids.append(("transfer cor res = 2 on V_K", [res, cor, PK, L.identity(3)], [[0, 2], [1, 3]], ["1", "0", "0", "-2"],
                "cor o res = [L:K]", "STANDARD_INPUT_VERIFIED"))
    ids.append(("transfer res cor = 1 + sigma on V_L", [cor, res, PL, sig, L.identity(3)], [[0, 2, 3], [1, 4]],
                # lexicographic chronological words: (0,1)=res.cor, (0,4)=cor, (2,1)=res.PL, (2,4)=PL, (3,1)=res.sig, (3,4)=sig
                ["1", "0", "0", "-1", "0", "-1"],
                "res o cor = sum over Gal(L/K)", "STANDARD_INPUT_VERIFIED"))
    fc = frobenius_control()
    C = L.mat(fc["operators"][0])
    ids.append(("Frobenius P(pi) = pi^2 - 2 pi + 5 = 0", [C, L.identity(2)], [[0, 1], [0, 1]], ["1", "-1", "-1", "5"],
                "pi satisfies its characteristic polynomial in End(M1(E_v)) (End(M1)=End(E)(x)Q)",
                "STANDARD_INPUT_UNVERIFIED"))
    return ids


def section6(rep):
    res = []
    for k, (name, ops, masks, weights, bridge, bstatus) in enumerate(word_sum_identities()):
        n = len(ops[0])
        values = []
        ok = True
        for i in range(n):
            prob = {"kind": "orderedWordSumV1", "dimension": n, "operators": [L.smat(a) for a in ops],
                    "initial": unit(n, i), "masks": masks, "weights": weights}
            pp = wj(OUT / "wordsums" / f"W{k}_e{i}.json", prob)
            r = engine_strategy(pp, f"W{k}_e{i}", "wordsums")
            v = (r.get("result") or {}).get("value")
            chk = (r.get("check") or {}).get("status")
            values.append({"basis": i, "value": v, "check": chk})
            ok = ok and v is not None and all(x == "0" for x in v) and chk == "accepted"
        res.append({"id": f"W{k}", "identity": name, "masks_chronological": masks, "weights": weights,
                    "full_basis_zero": ok, "per_basis": values, "bridge": bridge, "bridge_status": bstatus})
    # research policy (accepted only for research goals) with knowledge write + reuse on W9, basis e0
    pp = OUT / "wordsums" / f"W{len(res)-1}_e0.json"
    r1 = engine_strategy(pp, "W9_research", "wordsums", policy="research", write_knowledge=True)
    r2 = None
    if r1.get("knowledge"):
        r2 = engine_strategy(pp, "W9_research_reuse", "wordsums", policy="research", knowledge=ROOT / r1["knowledge"])
    res.append({"id": "W9-research", "first": r1, "reuse": r2})
    rep["section6"] = res
    wj(OUT / "wordsums" / "word-sum-identities.json", res)
    return res


# --------------------------------------------------------- adaptive exclusion loop
CANDIDATES = [
    # (id, status, description, builder) ; builder(state) mutates/extends the model
    ("I1-borel-pairing", "PROVED", "Lemma R: <alpha,gamma> in H^1(K,Q(5)) and r_D injective there (S1 rows)", "pairing"),
    ("I2-galois-descent", "STANDARD_INPUT_VERIFIED", "res/cor for a quadratic L/K (conjugate coordinate)", "galois"),
    ("I3-kimura-square", "STANDARD_INPUT_UNVERIFIED", "Prop K: alpha(x)alpha = iota(b), b in H^{-2}(K,Q(3)) = 0 (needs I-KUN)", "kimura"),
    ("I4-integral-model", "STANDARD_INPUT_UNVERIFIED", "Prop D1: alpha extends uniquely to the regular model (I-LOC)", "model"),
    ("I5-generic-point", "STANDARD_INPUT_UNVERIFIED", "Prop D2: H^0(model,Q(2)) -> H^0(K(E),Q(2)) injective", "generic"),
    ("H1-pairing-link", "CIRCULAR", "<alpha,gamma> = alpha (pairing injective on alpha)", "link_pair"),
    ("H2-specialization-link", "OPEN", "sp_v injective on alpha (equivalent to OB-8)", "link_spec"),
    ("H3-weight-separation", "CIRCULAR", "a correspondence acting on alpha by a scalar off its spectrum (exists only in char p)", "frob"),
]
ADMISSIBLE = {"PROVED", "STANDARD_INPUT_VERIFIED", "STANDARD_INPUT_UNVERIFIED", "CONDITIONAL"}


class Model:
    def __init__(self):
        base = family_Q0()
        self.names = ["alpha", "r_D", "r_l", "sp_v", "x^*", "pi_*", "slot", "<a,g>", "r_D<a,g>"]
        self.ops = {"psi2": [4, 4, 4, 4, 4, 2, 2, 32, 32], "mul2": [2, 2, 2, 2, 1, 1, 1, 2, 2]}
        self.rows = [list(r) for r in base["rows"]]
        self.rows = [r for r in self.rows if r[7] == "0" and r[8] == "0"]   # start from L0
        self.extra_ops = {}

    def add_coord(self, name, psi, mul):
        self.names.append(name)
        self.ops["psi2"].append(psi)
        self.ops["mul2"].append(mul)
        self.rows = [r + ["0"] for r in self.rows]
        for k in self.extra_ops:
            M = self.extra_ops[k]
            for r in M:
                r.append("0")
            M.append(["0"] * (len(self.names) - 1) + ["1"])
        return len(self.names) - 1

    def row(self, coeffs):
        r = ["0"] * len(self.names)
        for i, c in coeffs.items():
            r[i] = str(c)
        self.rows.append(r)

    def problem(self):
        n = len(self.names)
        ops = [diag(self.ops["psi2"]), diag(self.ops["mul2"])] + [self.extra_ops[k] for k in sorted(self.extra_ops)]
        return {"kind": "observable", "dimension": n, "operators": ops, "rows": self.rows,
                "rhs": ["0"] * len(self.rows), "target": unit(n, 0), "word": [0, 1]}

    def apply(self, how):
        i = self.names.index
        if how == "pairing":
            self.row({8: 1})
            self.row({7: -1, 8: 1})
        elif how == "galois":
            j = self.add_coord("sigma alpha", 4, 2)
            k = self.add_coord("r_D(sigma alpha)", 4, 2)
            self.row({k: 1})
            n = len(self.names)
            S = [["1" if a == b else "0" for b in range(n)] for a in range(n)]
            for a, b in ((0, j), (1, k)):
                S[a][a] = S[b][b] = "0"
                S[a][b] = S[b][a] = "1"
            self.extra_ops["sigma"] = S
        elif how == "kimura":
            s_ = self.add_coord("alpha(x)alpha", 16, 4)
            b_ = self.add_coord("b in H^-2(K,Q(3))", 16, 4)
            self.row({b_: 1})
            self.row({s_: 1, b_: -1})
        elif how == "model":
            m = self.add_coord("alpha_model", 4, 2)
            self.row({0: -1, m: 1})
        elif how == "generic":
            g = self.add_coord("alpha_K(E)", 4, 2)
            self.row({0: -1, g: 1})
        elif how == "link_pair":
            self.row({0: -1, 7: 1})
        elif how == "link_spec":
            self.row({0: -1, 3: 1})
        else:
            raise ValueError(how)


def section9(rep):
    """Adaptive exclusion loop.  Each round admits the next candidate input whose status
    is admissible, re-runs the engine, records the comparison-table row and stops at the
    fixed point; inadmissible candidates are run only as *hypothetical* rounds."""
    m = Model()
    table = []

    def record(rnd, label, model, new_input, status, hypothetical=False):
        p = model.problem()
        tag = f"R{rnd}"
        e = engine_observable(p, tag, "loop", "direct")
        q = engine_observable(p, tag, "loop", "quotient")
        dg = L.diagnostics(p, unit(p["dimension"], 0))
        oc = L.obstruction_certificate(p)
        row = {"round": rnd, "representation": label, "operators": ["psi2", "mul2"] + sorted(model.extra_ops),
               "dimension": p["dimension"], "constraint_rank": dg["constraint_rank"],
               "ambiguity_dimension": dg["ambiguity_dimension"],
               "invariant_quotient_dimension": q.get("quotient_dimension"),
               "alpha_visible": not dg["alpha_in_ambiguity_space"],
               "alpha_forced": e["certificate"]["kind"] == "forced",
               "new_input": new_input, "verification": f"{e['verify'].get('status')} / route {q['verify'].get('status')}",
               "input_status": status, "hypothetical": hypothetical,
               "obstruction_SA_applies": oc["applies"], "problem_sha256": e["problem_sha256"]}
        table.append(row)
        return row

    rnd = 0
    record(rnd, "L0 (S0 model)", m, "realization/specialization rows", "STANDARD_INPUT_UNVERIFIED")
    for cid, status, desc, how in CANDIDATES:
        if status not in ADMISSIBLE:
            continue
        before = L.diagnostics(m.problem(), unit(len(m.names), 0))
        m.apply(how)
        rnd += 1
        row = record(rnd, f"+{cid}", m, desc, status)
        row["changed_alpha_status"] = (not before["alpha_in_ambiguity_space"]) != row["alpha_visible"]
    fixed = dict(table[-1])
    # hypothetical rounds from the fixed point
    import copy
    for cid, status, desc, how in CANDIDATES:
        if status in ADMISSIBLE or how == "frob":
            continue
        h = copy.deepcopy(m)
        h.apply(how)
        rnd += 1
        record(rnd, f"fixed point +{cid} [hypothetical]", h, desc, status, hypothetical=True)
    # controls
    for fam, status in ((frobenius_control(), "STANDARD_INPUT_UNVERIFIED"), (qt_control(), "PROVED")):
        rnd += 1
        p = to_observable(fam)
        tag = f"R{rnd}"
        e = engine_observable(p, tag, "loop", "direct")
        dg = L.diagnostics(p, fam["alpha"])
        table.append({"round": rnd, "representation": f"CONTROL {fam['name']}", "operators": fam["op_names"],
                      "dimension": fam["dimension"], "constraint_rank": dg["constraint_rank"],
                      "ambiguity_dimension": dg["ambiguity_dimension"],
                      "invariant_quotient_dimension": dg["common_invariant_row_closure_dim"],
                      "alpha_visible": not dg["alpha_in_ambiguity_space"],
                      "alpha_forced": e["certificate"]["kind"] == "forced",
                      "new_input": "; ".join(fam["inputs"]), "verification": e["verify"].get("status"),
                      "input_status": status, "hypothetical": False, "control": True,
                      "problem_sha256": e["problem_sha256"]})
    out = {"fixed_point": fixed, "table": table, "candidates": [
        {"id": c, "status": s, "description": d, "admitted": s in ADMISSIBLE} for c, s, d, _ in CANDIDATES]}
    rep["section9"] = out
    wj(OUT / "loop" / "exclusion-loop.json", out)
    md = ["| Round | Representation | Operators | Constraint rank | Ambiguity dimension | Invariant quotient dimension | α visible? | α forced? | New mathematical input | Input status | Verification status |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in table:
        md.append(f"| {r['round']} | {r['representation']} | {', '.join(r['operators'])} | {r['constraint_rank']} | "
                  f"{r['ambiguity_dimension']} | {r['invariant_quotient_dimension']} | "
                  f"{'yes' if r['alpha_visible'] else 'no'} | {'yes' if r['alpha_forced'] else 'no'} | "
                  f"{r['new_input']} | {r['input_status']}{' (hypothetical)' if r.get('hypothetical') else ''} | {r['verification']} |")
    (OUT / "loop" / "round-table.md").write_text("\n".join(md) + "\n")
    return out


def section2(rep):
    d = T.dump()
    reg = T.registry()
    names = list(reg)
    # type-check every 2-letter word; record ill-typed rejections
    good, bad = [], []
    for a in names:
        for b in names:
            try:
                T.compose([reg[a], reg[b]], [0, 1])
                good.append([a, b])
            except T.TypeErrorBS as e:
                bad.append([a, b, str(e)])
    refusals = []
    for k, o in reg.items():
        try:
            T.to_matrix(o, 3)
        except ValueError as e:
            refusals.append(str(e))
    d["two_letter_words"] = {"well_typed": len(good), "rejected": len(bad), "examples_rejected": bad[:10]}
    d["matrix_export_refusals"] = refusals
    rep["section2"] = {"well_typed": len(good), "rejected": len(bad), "refusals": len(refusals)}
    wj(OUT / "operators" / "operator-registry.json", d)
    return d


def cubical_check(nmax=5):
    """Campaign E support: the cubical face combinatorics of z^q(X,.) satisfies d^2 = 0.
    Faces of the n-cube are words in {*,0,inf}; d = sum_i (-1)^i (d_i^0 - d_i^inf)."""
    from itertools import product as P

    def d(chain):
        out = {}
        for face, c in chain.items():
            free = [i for i, x in enumerate(face) if x == "*"]
            for k, i in enumerate(free):
                for eps, sgn in (("0", 1), ("inf", -1)):
                    f2 = face[:i] + (eps,) + face[i + 1:]
                    out[f2] = out.get(f2, 0) + ((-1) ** k) * sgn * c
        return {f: c for f, c in out.items() if c}
    ok = True
    for n in range(1, nmax + 1):
        top = {tuple("*" * n): 1}
        ok = ok and d(d(top)) == {}
    return ok


def main():
    global ENC
    ap = argparse.ArgumentParser()
    ap.add_argument("--enc", type=Path, default=ENC)
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    ENC = a.enc.resolve()
    if not (ENC / "discover.py").exists():
        sys.exit(f"Encabulator discovery companions not found at {ENC}")
    rep = {"schema": "campaign2-report-v1", "encabulator": str(ENC)}
    try:
        rev = subprocess.run(["git", "-C", str(ENC), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        rep["encabulator_commit"] = rev
    except Exception:
        pass
    section1(rep)
    section2(rep)
    section3(rep)
    section4(rep, 4 if a.quick else 6)
    section5(rep)
    section6(rep)
    section9(rep)
    rep["campaignE_cubical_d2_zero"] = cubical_check()
    wj(OUT / "campaign2-report.json", rep)
    summary = {
        "baseline_sha_match": {k: v["sha_match"] for k, v in rep["section1"].items()},
        "baseline_kinds": {k: v["direct"]["certificate"]["kind"] for k, v in rep["section1"].items()},
        "families": {r["tag"]: {"name": r["name"], "qdim": r["quotient"]["dimension"],
                                "forced": r["observable_quotient_route"]["certificate"]["kind"],
                                "SA": r["obstruction"]["applies"]} for r in rep["section3"]},
        "wordsums_all_zero": all(w["full_basis_zero"] for w in rep["section6"] if "full_basis_zero" in w),
        "fixed_point": {k: rep["section9"]["fixed_point"][k] for k in ("round", "alpha_forced", "ambiguity_dimension")},
    }
    wj(OUT / "summary.json", summary)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
