"""Standard-library checks of the roadmap tools. Run: python3 -I tests/test_roadmap.py

Covers roadmap/curves.py (G7) completely and the file formats of roadmap/encabulator.py (G1) and
roadmap/evidence (G10). The FLINT-dependent builders are exercised by roadmap/evidence.py and the
evidence audit.
"""
from fractions import Fraction as Q
import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "roadmap"))
import curves  # noqa: E402
import encabulator  # noqa: E402


def test_curve_acceptance():
    out = subprocess.run([sys.executable, "-I", str(ROOT / "roadmap/curves.py"), "check"],
                         capture_output=True, text=True, check=True).stdout
    assert "PASS." in out and "y in [-2, -1, 2, 4, 8, 43, 52, 5234]" in out, out


def test_group_law():
    E = curves.Curve(0, 17)
    P, R = E.point(-2, 3), E.point(-1, 4)
    assert E.add(P, R) == E.add(R, P) == (Q(4), Q(-9))
    assert E.add(E.add(P, R), E.point(2, 5)) == E.add(P, E.add(R, E.point(2, 5)))     # associativity
    assert E.add(P, E.neg(P)) is curves.O and E.mul(0, P) is curves.O
    assert E.mul(5, P) == E.add(E.mul(2, P), E.mul(3, P)) and E.on(E.mul(7, R))
    assert E.mul(-3, P) == E.neg(E.mul(3, P))


def test_torsion_of_known_curves():
    for a, b, size in ((0, 17, 1), (-1, 0, 4), (0, 1, 6), (0, -1, 2), (-43, 166, 7)):
        points, bound = curves.Curve(a, b).torsion()
        assert len(points) + 1 == size and bound % size == 0, (a, b, points)


def test_infinite_order_certificate():
    E = curves.Curve(0, 17)
    kind, k, R = E.order(E.point(-2, 3))
    assert kind == "infinite" and R == E.mul(k, E.point(-2, 3)) and not E.candidate(R)


def test_miller_on_ramified_and_split_fibres():
    E = curves.Curve(-1, 0)
    T = [E.point(-1, 0), E.point(0, 0), E.point(1, 0)]
    assert E.check_miller([(T[1], 2)]) == ([Q(0), Q(1)], [], [Q(1)])                  # y
    E.check_miller([(t, 1) for t in T])                                                 # x
    F = curves.Curve(0, 17)
    P, R = F.point(-2, 3), F.point(2, 5)
    F.check_miller([(P, 2), (R, 1), (F.neg(F.add(F.mul(2, P), R)), 1)])
    for bad in ([(P, 1)], [(P, 1), (R, 1)]):
        try:
            F.check_miller(bad)
        except ValueError:
            continue
        raise AssertionError("non-principal divisor accepted")


def test_divisor_check_catches_a_wrong_function():
    E = curves.Curve(0, 17)
    P, R = E.point(-2, 3), E.point(-1, 4)
    line = ([Q(-5), Q(-1)], [Q(1)], [Q(1)])                     # x - y - 5: the secant through P and R
    third = E.neg(E.add(P, R))
    assert E.divisor_of(line, [P, R, third]) == {P: 1, R: 1, third: 1, curves.O: -3}
    try:
        E.divisor_of(([Q(-6), Q(-1)], [Q(1)], [Q(1)]), [P, R, third])          # x - y - 6
    except ValueError:
        return
    raise AssertionError("a zero outside the support was not detected")


def test_secant_identity():
    E = curves.Curve(0, 17)
    info = E.letters(E.point(2, 5), E.point(8, 23))
    assert info["letters"] == ["x - 3*y + 1", "x + 3*y - 1"] and info["y_roots"] == ["-1", "2", "8"]


def test_rational_points_have_bounded_height():
    E = curves.Curve(0, 17)
    pts = E.rational_points(30)
    assert (Q(1, 4), Q(33, 8)) in pts and (Q(-8, 9), Q(109, 27)) in pts and all(E.on(P) for P in pts)
    assert all(max(abs(y.numerator), y.denominator) <= 30 for y, _ in pts)


def test_canonical_sparse_matrix():
    data, digest = encabulator.sparse([[0, 2, 0], [-1, 0, 3]], 3)
    assert data == b'{"format":"encabulator/sparse-matrix-v1","rows":2,"columns":3,"entries":[[0,1,"2"],[1,0,"-1"],[1,2,"3"]]}'
    assert digest == hashlib.sha256(data).hexdigest()


def test_evidence_registry_digests():
    folder = ROOT / "roadmap/evidence"
    registry = json.loads((folder / "registry.json").read_text())
    for entry in registry["entries"]:
        for item in [entry["certificate"], *entry["inputs"], entry.get("old_columns"),
                     entry.get("factorizations"), entry.get("labels")]:
            if item:
                assert hashlib.sha256((folder / item["file"]).read_bytes()).hexdigest() == item["sha256"], item
        J = json.loads((folder / entry["inputs"][0]["file"]).read_text())
        assert J["format"] == "encabulator/sparse-matrix-v1"
        if entry["certificate"]["kind"] == "solve":
            rhs = json.loads((folder / entry["inputs"][1]["file"]).read_text())
            assert rhs["format"] == "encabulator/sparse-vector-v1"
            assert J["rows"] == rhs["length"] == entry["inputs"][1]["length"]
        else:
            assert J["columns"] == entry["inputs"][1]["rows"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
