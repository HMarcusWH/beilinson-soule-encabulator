"""Regression tests for campaign 2 that need no Encabulator install (exact local algebra),
plus consistency checks of the persisted engine records.  Run: python3 -I tests/test_campaign2.py"""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "adapters"))
import qlin as L          # noqa: E402
import typed_ops as T     # noqa: E402
import campaign2 as C     # noqa: E402


def obs(fam, w=()):
    return C.to_observable(fam, list(w))


def test_SA_families():
    for fam in (C.family_Q0(), C.family_Q2(1), C.family_Q2(3), C.family_Q3(), C.family_Q4()):
        assert L.obstruction_certificate(obs(fam))["applies"], fam["name"]
        ops = [L.mat(a) for a in fam["operators"]]
        R = [L.vec(r) for r in fam["rows"]]
        for w in L.words(len(ops), 4):
            assert not L.forced(L.vec(fam["target"]), ops, list(w), R), (fam["name"], w)


def test_projector_trivial_control_not_detection():
    fam = C.family_Q1()
    st = C.visibility(fam, 3)
    assert st["trivial_controlled"] == st["controlled"] > 0 and st["detecting"] == 0


def test_controls_forced():
    for fam in (C.frobenius_control(), C.qt_control(), C.family_Q5b()):
        assert L.forced(L.vec(fam["target"]), [L.mat(a) for a in fam["operators"]], [],
                        [L.vec(r) for r in fam["rows"]]), fam["name"]
    assert C.frobenius_control()["P_at_lambda"] == "580"


def test_mw_control_consistent():
    fam = C.mw_control()
    R = [L.vec(r) for r in fam["rows"]]
    rhs = [F(x) for x in fam["rhs"]]
    # consistency: rank(R) == rank([R | rhs])
    assert L.rank(R) == L.rank([r + [b] for r, b in zip(R, rhs)])
    assert L.forced(L.vec(fam["target"]), [L.mat(a) for a in fam["operators"]], [], R)


def test_koszul_symmetrizer():
    tau, es, ea = C.ksym()
    assert L.mul(es, es) == es and L.mul(ea, ea) == ea
    assert all(x == 0 for r in L.mul(es, ea) for x in r)
    assert L.rank(es) == 1 and L.rank(ea) == 3      # Sym2 M1(E) = Q(1)[2] has rank 1


def test_word_sum_identities_local():
    for name, ops, masks, weights, *_ in C.word_sum_identities():
        n = len(ops[0])
        from itertools import product
        total = [[F(0)] * n for _ in range(n)]
        for k, w in enumerate(product(*masks)):
            M = L.identity(n)
            for i in w:                      # chronological: first slot acts first
                M = L.mul(ops[i], M)
            total = [[a + F(weights[k]) * b for a, b in zip(r, q)] for r, q in zip(total, M)]
        assert all(x == 0 for r in total for x in r), name


def test_typed_library():
    reg = T.registry()
    try:
        T.compose([reg["cup_gamma"], reg["sym_proj"]], [0, 1])
        raise AssertionError("ill-typed composition accepted")
    except T.TypeErrorBS:
        pass
    T.compose([reg["psi_k"], reg["pi1"]], [0, 1])
    try:
        T.to_matrix(reg["diag_pull"], 2)
        raise AssertionError("invented matrix entries")
    except ValueError:
        pass
    assert all(o.model_dimension is None for o in T.OBJECTS.values())


def test_cubical():
    assert C.cubical_check(5)


def test_persisted_records():
    s = json.loads((ROOT / "campaign2" / "summary.json").read_text())
    assert all(s["baseline_sha_match"].values())
    assert s["baseline_kinds"] == {"S0": "ambiguous", "S1a": "forced", "S1b": "ambiguous",
                                   "S2a": "forced", "S2b": "forced"}
    assert s["wordsums_all_zero"] and s["fixed_point"]["alpha_forced"] is False
    loop = json.loads((ROOT / "campaign2" / "loop" / "exclusion-loop.json").read_text())
    for r in loop["table"]:
        if r["alpha_forced"] and not r.get("control"):
            assert r["hypothetical"] and r["input_status"] in ("CIRCULAR", "OPEN"), r


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f()
            print("ok", k)
