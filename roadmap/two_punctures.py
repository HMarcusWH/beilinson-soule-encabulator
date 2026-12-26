"""Replay the two-puncture chain test on a finite double complex over Q.

    python3 -IB roadmap/two_punctures.py --engine ../Riemann-Encabulator-2

Product simplices exercise orientation and both partial boundaries.
Two additional abstract summands test the need for the side equation.
No finite example here asserts a fact about the unknown K-group.
"""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stable_flags import apply, load_engine

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def add(*chains):
    out = Counter()
    for chain in chains:
        out.update(chain)
    return {i: x for i, x in out.items() if x}


def neg(chain):
    return {i: -x for i, x in chain.items()}


def simplices(i):
    return list(combinations(range(5), i+1))


def faces(v):
    if len(v) <= 1:
        return {}
    return {v[:i]+v[i+1:]: (-1)**i for i in range(len(v))}


def matrices():
    d1, d2, swap, degree = {}, {}, {}, {}

    def put(z, a, b, x, y, t):
        assert z not in degree
        degree[z] = a, b
        d1[z], d2[z], swap[z] = x, y, t

    for a in range(5):
        for b in range(5):
            for u in simplices(a):
                for v in simplices(b):
                    put(("prod", u, v), a, b,
                        {("prod", w, v): k for w, k in faces(u).items()},
                        {("prod", u, w): (-1)**a*k for w, k in faces(v).items()},
                        {("prod", v, u): (-1)**(a*b)})

    for label in ("open", "filled"):
        for i in range(5):
            put((label, "e", i), i, 4-i, {}, {}, {(label, "e", 4-i): -1})
        for i in range(1, 5):
            put((label, "f", i), i, 5-i, {(label, "e", i-1): 1},
                {(label, "e", i): -1}, {(label, "f", 5-i): 1})
    put(("filled", "g", 3), 3, 2, {("filled", "e", 2): 1}, {}, {("filled", "g", 2): 1})
    put(("filled", "g", 2), 2, 3, {}, {("filled", "e", 2): -1}, {("filled", "g", 3): 1})

    total = {z: add(d1[z], d2[z]) for z in degree}
    for z, (a, b) in degree.items():
        assert all(degree[w] == (a-1, b) for w in d1[z])
        assert all(degree[w] == (a, b-1) for w in d2[z])
        assert not apply(total, total[z])
        assert apply(swap, swap[z]) == {z: 1}
        assert apply(d1, swap[z]) == apply(swap, d2[z])
        assert apply(d2, swap[z]) == apply(swap, d1[z])
    return degree, d1, d2, swap, total


def check(engine=None):
    degree, d1, d2, swap, total = matrices()
    skew = {}
    triangles = simplices(2)
    for u, v in combinations(triangles, 2):
        skew[("prod", u, v)] = {("prod", u, v): 1, ("prod", v, u): -1}
    for label in ("open", "filled"):
        middle = (label, "e", 2)
        skew[middle] = {middle: 1}
        comparison = {(label, "f", i): -1 for i in range(1, 5)}
        axis = {(label, "e", 4): 1}
        assert apply(swap, comparison) == comparison
        assert apply(total, comparison) == add(axis, apply(swap, axis))
        assert apply(d1, {(label, "f", 3): -1}) == {middle: -1}
        assert apply(d2, {(label, "f", 2): -1}) == {middle: 1}
        assert not apply(total, {middle: 1})

    following = {z: apply(total, chain) for z, chain in skew.items()}

    def column(a):
        left = apply(d1, a)
        full = add(left, neg(apply(swap, left)))
        coords = {z: k for z, k in full.items() if z in skew}
        assert apply(skew, coords) == full
        return coords

    # All tetrahedra times the triangle boundaries of all tetrahedra,
    # together with the closed extra (3,2) vector.
    available = [d2["prod", u, v] for u in simplices(3) for v in simplices(3)]
    available.append({("filled", "g", 3): 1})
    cols = []
    for a in available:
        assert not apply(d2, a)
        coords = column(a)
        assert not apply(following, coords)
        assert apply(total, add(a, neg(apply(swap, a)))) == apply(skew, coords)
        cols.append(coords)

    wrong = {("open", "f", 3): 1}
    assert apply(d2, wrong)
    assert column(wrong) == {("open", "e", 2): 2}
    assert apply(total, add(wrong, neg(apply(swap, wrong)))) != apply(skew, column(wrong))
    if engine:
        report = engine.coverage(sorted(skew), cols, following)
        assert (report["wanted"], report["covered"], report["missing"]) == (8, 7, 1)
        false = engine.coverage(sorted(skew), cols+[column(wrong)], following)
        assert false["missing"] == 0
        # Compare with ordinary total homology, retaining all degrees.
        rank = engine.rank
        def cells(n):
            return [z for z, pair in degree.items() if sum(pair) == n]
        assert len(cells(4))-rank([total[z] for z in cells(4)])-rank([total[z] for z in cells(5)]) == 1
        for label in ("open", "filled"):
            full = [total[z] for z in cells(5)]
            assert rank(full+[{(label, "e", 2): 1}])-rank(full) == int(label == "open")
        # B10 checks the internal cancellation of the comparison.
        local = {i: {(i, j): v for (_, _, j), v in total["open", "f", i].items() if 0 < j < 4}
                 for i in range(1, 5)}
        glue = {row: {row[1]: 1} for col in local.values() for row in col}
        x = {z: -1 for z in local}
        assert engine.joint_cancellation(local, glue, x)["status"] == "joint_cancellation_only"
        x[2] *= -1
        assert engine.joint_cancellation(local, glue, x)["status"] == "failed_cycle"
    return len(degree), len(skew), len(cols)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    size, coords, count = check(tool)
    print(f"cells={size} skew_coordinates={coords} columns={count} B9_B10={bool(tool)}")
