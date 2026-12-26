"""Two tetrahedra with a prescribed type in each and a diagonal orbit check.

    python3 -IB roadmap/anchor_pairs.py --engine ../Riemann-Encabulator-2

Use the join of a four-simplex with two vertices of one extra type in
each factor. The same involution exchanges the two vertices on both
sides. This finite simplicial model tests only the chain bookkeeping.
"""
import argparse
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stable_flags import apply, load_engine
from two_punctures import add, faces, neg

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def flip(x):
    return tuple(-3-i if i < 0 else i for i in x)


def orbit(x, y):
    return min((x, y), (flip(x), flip(y)))


def column(x, y):
    out = Counter()
    for u, a in faces(x).items():
        for v, b in faces(y).items():
            out[orbit(u, v)] += a*b
    return dict(out)


def boundary(x, y):
    # Both factors here are triangles.
    out = Counter()
    for u, a in faces(x).items():
        out[orbit(u, y)] += a
    for v, b in faces(y).items():
        out[orbit(x, v)] += b
    return dict(out)


def which(row):
    x, y = row
    return int(x[0] < 0), int(y[0] < 0)


def marginal_join(left, right, u, v):
    assert sum(left) == sum(right)
    lifts = {}
    for i, j in product(range(2), repeat=2):
        a = (left[i] if j == 0 else 0) + (right[j] if i == 0 else 0)
        if i == j == 0:
            a -= sum(left)
        lifts[i, j] = a
    assert [sum(lifts[i, j] for j in range(2)) for i in range(2)] == left
    assert [sum(lifts[i, j] for i in range(2)) for j in range(2)] == right
    out = Counter()
    for (i, j), a in lifts.items():
        out[orbit((-2+i,)+u, (-2+j,)+v)] += a
    return dict(out)


def gap_test():
    # A triangle omits 0. In the gap from its largest to its
    # smallest type the 0-lattice is selected by whole copies.
    checks = []
    for copies in range(1, 13):
        good = []
        for v in combinations(range(1, 6), 3):
            m = 6-v[-1]
            d = m+v[0]
            assert 2 <= d <= 4
            if (copies*m) % d:
                continue
            count = copies*m//d
            assert 0 < count < copies
            assert 8*copies*v[-1]+8*d*count == 48*copies
            good.append(count)
        if len(good) == 10:
            checks.append((copies, good))
    assert [n for n, _ in checks] == [12]
    return checks[0][1]


def check(engine=None):
    assert len(gap_test()) == 10
    ground = tuple(range(5))
    triples = list(combinations(ground, 3))
    pairs = list(combinations(ground, 2))
    t = triples + [(i,)+u for i in (-2, -1) for u in pairs]
    rows = {orbit(x, y) for x, y in product(t, repeat=2)}
    assert len(rows) == 500
    inside = {f for f in rows if which(f) == (1, 1)}
    assert len(inside) == 200
    following = {row: boundary(*row) for row in rows}
    tet = [(i,)+u for i in (-2, -1) for u in triples]
    keys = sorted({orbit(x, y) for x, y in product(tet, repeat=2)})
    assert len(keys) == 200
    cols = {row: column(*row) for row in keys}
    partition = {(0, 0): 1, (0, 1): 3, (1, 0): 3, (1, 1): 9}
    for (x, y), col in cols.items():
        assert col == column(flip(x), flip(y))
        assert not apply(following, col)
        assert Counter(which(f) for f in col) == partition

    # Coning either ordinary tetrahedron through one fixed anchor
    # preserves the column after applying the two partial boundaries.
    for u in combinations(ground, 4):
        for v in combinations(ground, 4):
            expanded = Counter()
            for a, i in faces(u).items():
                for b, j in faces(v).items():
                    expanded[orbit((-2,)+a, (-1,)+b)] += i*j
            assert apply(cols, expanded) == column(u, v)

    rectangles = []
    for u, v in product(triples, repeat=2):
        coeff = Counter()
        for i, j in product(range(2), repeat=2):
            coeff[orbit((-2+i,)+u, (-2+j,)+v)] += (-1)**(i+j)
        rect = apply(cols, coeff)
        assert len(rect) == 18 and rect.keys() <= inside
        assert set(rect.values()) == {-2, 2}
        assert not apply(following, rect)
        rectangles.append(rect)

    u, v = triples[0], triples[-1]
    a = marginal_join([3, -4], [-8, 7], u, v)
    b = marginal_join([-1, 0], [-1, 0], u, v)
    # Once the single-mark orbits are collected these choices have
    # identical marginals. Their difference must retain the paired rows.
    diff = apply(cols, add(a, neg(b)))
    assert diff and diff.keys() <= inside
    if engine:
        full = engine.coverage(sorted(inside), list(cols.values()), following)
        assert [full[k] for k in ("rank_A", "rank_out", "wanted", "covered", "missing")] == [136, 100, 36, 36, 0]
        cover = engine.coverage(sorted(inside), rectangles, following)
        assert (cover["covered"], cover["missing"]) == (36, 0)
        split = {key: {(key, row): a for row, a in col.items() if row not in inside}
                 for key, col in cols.items()}
        glue = {row: {row[1]: 1} for col in split.values() for row in col}
        joint = add(a, neg(b))
        assert engine.joint_cancellation(split, glue, joint)["status"] == "joint_cancellation_only"
        bad = dict(joint)
        del bad[next(iter(bad))]
        assert engine.joint_cancellation(split, glue, bad)["status"] == "failed_cycle"
        wrong = dict(rectangles[0])
        del wrong[next(iter(wrong))]
        try:
            engine.coverage(sorted(inside), [wrong], following)
        except engine.Rejected:
            pass
        else:
            raise AssertionError("B9 accepted an omitted paired row")
    return len(keys), len(rows), len(rectangles)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    cols, rows, rect = check(tool)
    print(f"columns={cols} rows={rows} rectangles={rect} B9_B10={bool(tool)}")
