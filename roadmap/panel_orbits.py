"""Elliptic opposite panels with split degree-zero bundles, rank six.

    python3 -IB roadmap/panel_orbits.py --engine ../Riemann-Encabulator-2

Orbit keys are over the algebraic closure, using the diagonal action on
the actual evaluation flags in GENERIC-LINE.md. Incidences use Q. The
window has two apartments. No bound on a global minimum is assumed.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stable_flags import apply, load_engine, sign

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

P = 101
# Elliptic curve y^2 = x^3+x+1. Basis of H^0(6O) in increasing pole order.
SECTIONS = (
    (94, 49, 13, 57, 1, 0), (43, 53, 10, 18, 1, 0),
    (82, 8, 84, 18, 1, 0), (71, 36, 59, 2, 1, 0),
    (18, 66, 67, 57, 1, 0), (3, 7, 89, 77, 1, 1), (72, 96, 47, 35, 1, 1)
)


def values(point):
    if point is None:
        return (0, 0, 0, 0, 0, 1)
    x, y = point
    return (1, x, y, x*x, x*y, x**3)


def evaluate(f, point):
    return sum(a*b for a, b in zip(f, values(point))) % P


def reduced(rows):
    a = [list(v) for v in rows]
    pivots = []
    for j in range(len(a[0])):
        i = len(pivots)
        k = next((h for h in range(i, len(a)) if a[h][j] % P), None)
        if k is None:
            continue
        a[k], a[i] = a[i], a[k]
        inv = pow(a[i][j], -1, P)
        a[i] = [t*inv % P for t in a[i]]
        for k in range(len(a)):
            if k != i and a[k][j]:
                a[k] = [(v-a[k][j]*u) % P for u, v in zip(a[i], a[k])]
        pivots.append(j)
    assert len(pivots) == len(a)
    return tuple((j, tuple(a[i])) for i, j in enumerate(pivots))


def canonical(flag):
    """Quotient nested row spaces by the full geometric diagonal torus.

    A row with pivot i scales its j-th entry by d_j/d_i. Normalize a
    deterministic spanning forest to ones. The unused scalars count
    components, i.e. the dimension of the diagonal stabilizer algebra.
    """
    adj = [[] for _ in range(6)]
    for space in flag:
        for i, row in space:
            for j, a in enumerate(row):
                if i != j and a:
                    adj[i].append((j, pow(a, -1, P)))
                    adj[j].append((i, a))
    d = [0]*6
    dim = 0
    for i in range(6):
        if d[i]:
            continue
        dim += 1
        d[i] = 1
        queue = [i]
        for j in queue:
            for k, scale in adj[j]:
                if not d[k]:
                    d[k] = d[j]*scale % P
                    queue.append(k)
    inv = [pow(t, -1, P) for t in d]
    key = tuple(tuple((i, tuple(a*d[j]*inv[i] % P for j, a in enumerate(row)))
                      for i, row in space) for space in flag)
    return key, dim


def exceptional(space):
    """Count distinct forbidden projective directions of a two-row annihilator."""
    pivots = {i for i, _ in space}
    c, d = [i for i in range(6) if i not in pivots]
    directions = {(1, 0), (0, 1)}
    for _, row in space:
        a, b = row[c], row[d]
        assert a or b
        directions.add((1, b*pow(a, -1, P) % P) if a else (0, 1))
    return len(directions)


def check(engine=None):
    assert (4 + 27) % P
    points = [None] + [(x, y) for x in range(P) for y in range(P)
                       if (y*y-x**3-x-1) % P == 0]
    roots = [tuple(t for t in points if not evaluate(f, t)) for f in SECTIONS]
    assert all(len(v) == 6 for v in roots) and len(set(roots)) == 7
    assert all((None in v) == (i < 5) for i, v in enumerate(roots))
    evals = [[tuple(evaluate(f, t) for t in v) for f in SECTIONS] for v in roots]

    @lru_cache(None)
    def space(i, ids):
        return reduced([evals[i][j] for j in ids])

    labels = {}

    @lru_cache(None)
    def orbit(i, flag):
        key, dim = canonical(flag)
        return labels.setdefault((i, key), len(labels)), dim

    inside, columns = {}, []
    inner, cut, local, glue = {}, {}, {}, {}
    histogram = Counter()
    for b in (5, 6):
        basis = (*range(5), b)
        reduced([SECTIONS[i] for i in basis])
        column = {}
        for perm in permutations(basis):
            i = perm[0]
            flag = tuple(space(i, tuple(sorted(perm[1:h]))) for h in range(2, 6))
            row, dim = orbit(i, flag)
            assert row not in column
            column[row] = sign(perm)
            pos = perm.index(b)+1
            if pos == 6:
                assert dim == 2
                assert inside.setdefault(row, sign(perm)) == sign(perm)
            else:
                assert dim == 1
                histogram[exceptional(flag[-1])] += 1
            # Keep the bottom bundle throughout. Forget internal steps
            # for B9, and include forgetting the last step for B10.
            faces = {orbit(i, flag[:j]+flag[j+1:])[0]: (-1)**(j+1) for j in range(4)}
            last = orbit(i, flag[:-1])[0]
            short = {f: a for f, a in faces.items() if f != last}
            assert inner.setdefault(row, short) == short
            assert cut.setdefault(row, faces) == faces
            block = orbit(i, flag[-1:])[0]
            split = {(block, f): a for f, a in faces.items()}
            assert local.setdefault(row, split) == split
            glue.update({g: {g[1]: 1} for g in split})
        assert len(column) == 720 and not apply(cut, column)
        columns.append(column)
    assert len(inside) == 120 and not apply(inner, inside)
    assert apply(cut, inside)
    assert set(columns[0]) & set(columns[1]) == set(inside)
    # Invariance under independently rescaling all six summands.
    rows = evals[5][:4]
    def flag_key(v):
        return canonical(tuple(reduced(v[:j]) for j in range(1, 5)))
    assert flag_key(rows) == flag_key([[(i+2)*x % P for i, x in enumerate(v)] for v in rows])
    if engine:
        report = engine.coverage(sorted(inside), columns, inner)
        assert tuple(report[x] for x in ("wanted", "rank_A", "rank_out", "covered", "missing")) == (5, 2, 2, 0, 5)
        for column in columns:
            out = engine.joint_cancellation(local, glue, column)
            assert out["status"] == "joint_cancellation_only"
            wrong = dict(column)
            del wrong[next(f for f in wrong if f not in inside)]
            assert engine.joint_cancellation(local, glue, wrong)["status"] == "failed_cycle"
            try:
                engine.coverage(sorted(inside), [wrong], inner)
            except engine.Rejected:
                pass
            else:
                raise AssertionError("B9 accepted a missing panel")
    return len(cut), dict(sorted(histogram.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    size, counts = check(tool)
    print(f"union={size} unstable_directions={counts} B9_B10={bool(tool)}")
