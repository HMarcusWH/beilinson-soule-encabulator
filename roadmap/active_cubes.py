"""Replay the sign, type, cyclic face and graph calculations for ACTIVE-CUBES.

    python3 -IB roadmap/active_cubes.py --engine ../Riemann-Encabulator-2

The graph model is a four-edge circuit times a cube. The chamber model
uses the staircase of a unit five-cube, before bundle identifications.
B9 checks relative image on its boundary and B10 checks joint cancellation.
"""
import argparse
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stable_flags import apply, load_engine, sign
from two_punctures import add, faces, neg

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def extend(c, operation):
    return apply({k: operation(*k) for k in c}, c)


def horizontal(t):
    # Asterisk is an interval directed from 0 to 1.
    s = 1
    for j, a in enumerate(t):
        if a == "*":
            for end in (0, 1):
                yield t[:j]+str(end)+t[j+1:], s*(2*end-1)
            s = -s


def endpoints(f, t):
    return {(f[0:1], t): -1, (f[1:], t): 1} if len(f) == 2 else {}


def boundary(c):
    def column(f, t):
        return add(endpoints(f, t),
                   {(f, u): (-1)**(len(f)-1)*s for u, s in horizontal(t)})
    return extend(c, column)


def section_projection(c):
    return extend(c, lambda f, t: {((0,), t): 1} if len(f) == 1 else {})


def path(c):
    routes = ((), (((0, 1), 1),), (((0, 1), 1), ((2, 1), -1)), (((0, 3), 1),))
    return extend(c, lambda f, t: {(e, t): s for e, s in routes[f[0]]}
                  if len(f) == 1 else {})


def retract(c):
    vertex = {k: a for k, a in c.items() if len(k[0]) == 1}
    h = path(c)
    assert extend(h, endpoints) == add(vertex, neg(section_projection(c)))
    result = add(c, neg(section_projection(c)), neg(boundary(h)))
    assert all(len(f) == 2 for f, _ in result)
    return result


def graph_check():
    # Orient from even to odd. Two horizontal faces meet in a common face.
    circuit = {(0, 1): 1, (2, 1): -1, (2, 3): 1, (0, 3): -1}
    a, b = [{(e, t): s for e, s in circuit.items()} for t in ("00****", "0*0***")]
    assert len(boundary(a)) == len(boundary(b)) == 32
    u0 = add(a, neg(b))
    z0 = boundary(u0)
    assert len(z0) == 56 and not boundary(z0) and not extend(u0, endpoints)
    # First replace a cycle with an inactive component, then a filling.
    w = {((2, 3), "**0**0"): 1, ((2,), "*****1"): 2}
    z = add(z0, boundary(w))
    assert section_projection(z)
    zp = retract(z)
    witness = add(path(z), section_projection(w))
    assert add(z, neg(boundary(witness))) == zp and not boundary(zp)
    assert not extend(zp, endpoints)
    extra = {((2, 1), "*****1"): 1, ((3,), "******"): -1}
    u = add(u0, w, neg(witness), boundary(extra))
    assert boundary(u) == zp and section_projection(u)
    up = retract(u)
    assert boundary(up) == zp and not extend(up, endpoints)
    assert boundary(add(u, neg(boundary(path(u))))) == zp
    assert any(len(f) == 1 for f, t in add(u, neg(boundary(path(u)))))
    assert any(len(f) == 1 for f, t in add(u, neg(section_projection(u)), boundary(path(u))))
    return len(zp), len(up)


def cyclic_check():
    for d in range(1, 6):
        # Even a cyclic rotation or reverse reading cannot match type sets.
        for n in (21, 25, 29):
            families = [{tuple(sorted((i+l*j) % n for j in range(d+1)))
                         for i in range(n)} for l in (1, 2)]
            assert families[0].isdisjoint(families[1])
    tested = 0
    for r in range(4, 13):
        for omitted in range(r):
            indices = [i for i in range(r) if i != omitted]
            for line in range(r):
                # Full step i changes between i and i+1, including the wrap.
                projected = [(i-int(line < i)) % (r-1) for i in indices]
                chamber = len(set(projected)) == r-1
                assert chamber == (line in ((omitted-1) % r, omitted))
                tested += 1
        # A decomposable full chamber contributes zero on lower rows.
        for line in range(r):
            lower = Counter()
            for omitted in range(r):
                panel = tuple((i-int(line < i)) % (r-1)
                              for i in range(r) if i != omitted)
                if len(set(panel)) == r-1:
                    lower[tuple(sorted(panel))] += (-1)**omitted * sign(panel)
            assert lower and not any(lower.values())
    return tested


def unit_box(engine):
    coeff = {}
    for p in permutations(range(5)):
        v = [0]
        for j in p:
            v.append(v[-1] | (1 << j))
        coeff[tuple(v)] = sign(p)
    cols = {v: faces(v) for v in coeff}
    actual = apply(cols, coeff)
    rows = set().union(*cols.values())
    outside = rows - actual.keys()
    assert len(cols) == 120 and len(actual) == len(outside) == 240
    assert all(abs(a) == 1 for a in actual.values())
    assert all(v[0] == 0 and v[-1] == 31 for v in outside)
    expected = {}
    for j in range(5):
        for end in (0, 1):
            for p in permutations([i for i in range(5) if i != j]):
                v = [end << j]
                for i in p:
                    v.append(v[-1] | (1 << i))
                expected[tuple(v)] = (2*end-1)*(-1)**j*sign(p)
    assert expected == actual
    following = {v: faces(v) for v in rows}
    assert not apply(following, actual)
    if engine:
        report = engine.coverage(sorted(actual), list(cols.values()), following)
        assert [report[k] for k in ("wanted", "covered", "missing")] == [1, 1, 0]
        assert engine.coverage(sorted(actual), list(cols.values())[1:], following)["missing"] == 1
        split = {v: {(v, f): a for f, a in col.items() if f in outside}
                 for v, col in cols.items()}
        glue = {k: {k[1]: 1} for col in split.values() for k in col}
        result = engine.joint_cancellation(split, glue, coeff)
        assert result["status"] == "joint_cancellation_only"
        assert len(result["Hx"]) == 480 and not result["GHx"]
        bad = dict(coeff)
        bad[next(iter(bad))] *= -1
        assert engine.joint_cancellation(split, glue, bad)["status"] == "failed_cycle"
    return len(cols), len(actual), len(outside)


def check(engine=None):
    return graph_check(), cyclic_check(), unit_box(engine)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"graph_cyclic_box={check(tool)} B9_B10={bool(tool)}")
