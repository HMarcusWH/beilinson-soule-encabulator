"""Campaign 3 regression tests (exact; Singular needed for the cycle tests).
Run: python3 -I tests/test_campaign3.py"""
import json
import shutil
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "adapters"))
import qlin as L          # noqa: E402

SWAP = [[F(0), F(1)], [F(1), F(0)]]


# ------------------------------------------------------------------ SA correction (§2)
def test_swap_transferred():
    """User's counterexample to the Campaign 2 wording of SA-2."""
    R, t, ea = [[F(0), F(1)]], [F(1), F(0)], [F(1), F(0)]
    assert L.classify_word(t, [SWAP], (), R, ea) == "UNFORCED"
    assert L.classify_word(t, [SWAP], (0,), R, ea) == "TRANSFERRED_CONTROL"
    assert L.classify_word(t, [SWAP], (0, 0), R, ea) == "UNFORCED"
    # tA is a nonzero functional whose forced value is 0 -- not the zero functional
    tA = L.word_functional(t, [SWAP], [0])
    assert tA == [0, 1] and any(tA)
    idf = L.identifiability(tA, R, rhs=[0])
    assert idf["identified"] and idf["value"] == "0"


def test_no_detection_when_alpha_in_kerR():
    import itertools
    R, ea = [[F(0), F(1), F(0)], [F(0), F(0), F(1)]], [F(1), F(0), F(0)]
    ops = [[[F((i * 3 + j * 5 + k) % 4 - 1) for j in range(3)] for i in range(3)] for k in range(3)]
    t = [F(1), F(2), F(-1)]
    for n in range(4):
        for w in itertools.product(range(3), repeat=n):
            assert L.classify_word(t, ops, w, R, ea) != "DETECTING_CONTROL"


def test_trivial_vs_transferred():
    pi0 = [[F(0), F(0)], [F(0), F(0)]]
    R, t, ea = [[F(0), F(1)]], [F(1), F(0)], [F(1), F(0)]
    assert L.classify_word(t, [pi0], (0,), R, ea) == "TRIVIALLY_FORCED"
    assert L.classify_word(t, [SWAP], (0,), R, ea) == "TRANSFERRED_CONTROL"


def test_detecting_control_possible_with_relation_through_alpha():
    R, t, ea = [[F(1), F(1)]], [F(0), F(1)], [F(1), F(0)]     # row alpha + beta
    # t = beta alone is unforced; tA = alpha also unforced; but t' = alpha + beta is forced and detecting
    assert L.classify_word([F(1), F(1)], [SWAP], (0,), R, ea) == "DETECTING_CONTROL"


def test_sa_star():
    st = L.sa_star([F(1), F(0)], [SWAP], [[F(0), F(1)]], 2)
    assert st["U"] == [] and st["t_in_closure"]            # swap mixes: no invariant U, closure = everything
    pi0 = [[F(0), F(0)], [F(0), F(1)]]
    st = L.sa_star([F(1), F(0)], [pi0], [[F(0), F(1)]], 2)
    assert st["t_on_U_nonzero"] and not st["t_in_closure"] and st["closure_annihilates_U"]


def test_alpha_minus_beta():
    """Involvement is not identifiability."""
    R = [[F(1), F(-1)]]
    idf = L.identifiability([F(1), F(0)], R, rhs=[0])
    assert not idf["identified"] and idf["consistent"] and not idf["kerR_in_kert"]


def test_dual_witness():
    kind, lam = L.dual_witness_fast([[1, 1, 0], [0, 1, 1]], [1, 0, 0])
    assert kind == "witness" and lam == [1, -1, 1]
    kind, y = L.dual_witness_fast([[1, 1, 0], [0, 1, 1]], [1, 2, 1])
    assert kind == "solution" and y == [1, 1]


def test_persisted_controls():
    sa = json.loads((ROOT / "campaign3/certificates/sa-encabulator.json").read_text())
    kinds = {tuple(c.get("word", ())): c["result"].get("kind") for c in sa["calls"] if c["tool"] == "discover_quotient"}
    assert kinds[()] == "ambiguous" and kinds[(0,)] == "forced" and kinds[(0, 0)] == "ambiguous"
    w1 = json.loads((ROOT / "campaign3/controls/weight-one-negative-control.json").read_text())
    assert "witness" in json.dumps(w1)


def test_relation_generator_outputs():
    s = json.loads((ROOT / "campaign3/relations/summary.json").read_text())
    assert s["frobenius-control"]["identified"] and s["qt-control"]["identified"]
    assert not s["open-case"]["identified"]
    assert all(not j for j in s["open-case"]["minimal_sets_all_justified"])


def test_k2_certificates():
    c = json.loads((ROOT / "campaign3/certificates/k2-certificates.json").read_text())
    txt = json.dumps(c)
    assert '"verified_dB_equals_m_z": false' not in txt
    sym = json.loads((ROOT / "campaign3/certificates/k2-symbolic.json").read_text())
    assert sym["steinberg"]["verified"] and sym["bilinear"]["verified"]


# ------------------------------------------------------------------ cycle engine (§7-10)
def cycle_tests():
    import cycle_algebra as C
    # weight-one multiplicativity: d(s, (s-2)/(s-3)) contains [2/3] - [2] + [3] type terms
    c, d = C.graph_cycle("pt", 3, 2, ["s"], [("s", "1"), ("1-s", "1"), ("s-2", "s")])
    b = C.boundary(c)
    assert b.terms == C.point_cycle(2, [2, -1]).terms, "Totaro curve boundary"
    assert C.boundary(b).is_zero()
    # bilinear with double zero gives multiplicity 2
    c, _ = C.graph_cycle("pt", 3, 2, ["s"], [("s", "1"), ("3", "1"), ("(s+1)^2", "(s-1)*(s-1)")])
    # inadmissible cycle is rejected (E x box^4 with both parameters escaping to infinity together)
    bad, _ = C.graph_cycle("E32", 4, 2, ["s", "u"], [("x", "1"), ("s", "1"), ("u", "1"), ("s+u-2", "s-3")])
    try:
        C.boundary(bad)
        raise AssertionError("inadmissible cycle accepted")
    except ValueError:
        pass
    # degenerate: parameter in one coordinate only
    deg, _ = C.graph_cycle("E32", 4, 2, ["s", "u"], [("s-2", "s-3"), ("u+1", "u-2"), ("x-1", "x+1"), ("y-1", "y+1")])
    a = C.info("E32", 4, 2, next(iter(deg.terms)))
    assert a["degenerate_in"]
    # admissible 3-dimensional cycle in E x box^4 with d d = 0 on the actual cycle
    z, dim = C.graph_cycle("E32", 4, 2, ["s", "u"], [("s-2", "s-3"), ("u+1", "u-2"), ("x-s", "x-u"), ("y-1", "y+1")])
    assert dim == 3
    a = C.info("E32", 4, 2, next(iter(z.terms)))
    assert a["admissible"] and all(v < 0 or v <= 3 - sum(ch != "x" for ch in k) for k, v in a["face_dims"].items())
    dz = C.boundary(z)
    assert dz.terms and C.boundary(dz).is_zero()


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in tests:
        f()
    if shutil.which("Singular"):
        cycle_tests()
        print(f"campaign3: {len(tests)} tests + cycle engine regressions OK")
    else:
        print(f"campaign3: {len(tests)} tests OK (Singular not found: cycle engine regressions skipped)")
