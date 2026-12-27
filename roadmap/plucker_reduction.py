"""Check the signed comparison in COMPARING-LIFTS, including exterior rows.

    python3 -IB roadmap/plucker_reduction.py --engine ../Riemann-Encabulator-2

Use integer two-column data over Q on y^2=x^3+17. Direct integer
identities check all proportionalities. Good reduction checks the open
conditions. Orientation, cancellation and RE2 ranks are rational.
"""
import argparse
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pole_descent as pd
from matrix_loops import apply, load_engine, rank
from projective_symbols import P, coprime, poly

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


# Integer coefficients in the basis 1, x, y, x^2. Two long rows and five
# short rows. The short pairs have component orders at most 2 and 3.
ROWS = (
    ((3, -4, 9, 0), (4, 9, -1, -8)),
    ((0, -12, -1, 0), (3, -4, 8, 2)),
    ((10, 7, 0, 0), (-5, 5, -12, 0)),
    ((9, 7, 0, 0), (-8, 2, -1, 0)),
    ((-7, -2, 0, 0), (-6, -11, 6, 0)),
    ((-6, -10, 0, 0), (4, 9, -2, 0)),
    ((9, 0, 0, 0), (-10, -12, -11, 0)),
)


def trim(v):
    v = list(v)
    while v and not v[-1]:
        v.pop()
    return tuple(v)


def plus(a, b, s=1):
    return trim((a[i] if i < len(a) else 0)+s*(b[i] if i < len(b) else 0)
                for i in range(max(len(a), len(b))))


def prod(a, b):
    v = [0]*(len(a)+len(b))
    for j, t in enumerate(a):
        for i, u in enumerate(b):
            v[i+j] += t*u
    return trim(v)


def combine(a, b, s=-1):
    return tuple(plus(x, y, s) for x, y in zip(a, b))


def times(a, b):
    x, y = a
    z, w = b
    return plus(prod(x, z), prod(pd.CURVE, prod(y, w))), plus(prod(x, w), prod(y, z))


def unpack(r):
    return tuple((trim((a, b, d)), trim((c,))) for a, b, c, d in r)


def determinant(a, b):
    return combine(times(a[0], b[1]), times(a[1], b[0]))


def minors(rows, shifts):
    data = [unpack(r) for r in rows]
    for i, c in enumerate(shifts, 2):
        data[i] = tuple(combine(x, y, c) for x, y in zip(data[i], data[1]))
    return minor_table(data)


def minor_table(data):
    idx = range(7)
    t = {(i, j): determinant(data[i], data[j]) for i in idx for j in idx if i != j}
    for i, j in combinations(idx, 2):
        assert combine(t[i, j], t[j, i], 1) == ((), ())
        for k, l in combinations([u for u in idx if u not in (i, j)], 2):
            # Consequently [t_ik,...] and [t_jk,...] are proportional at
            # t_ij=0 with one common ratio across the retained columns.
            assert combine(times(t[i, k], t[j, l]), times(t[i, l], t[j, k])) == times(t[i, j], t[k, l])
    return t


def degree(pair):
    a, b = pair
    return max(2*(len(a)-1), 2*(len(b)-1)+3 if b else 0)


def replay(shifts, engine):
    return check_table(minors(ROWS, shifts), engine, 5, 7)


def check_table(raw, engine, lo, hi):
    t = {ij: tuple(map(poly, v)) for ij, v in raw.items()}
    idx = range(7)
    seen = (1,)
    counts = [0]*(hi-lo+1)
    for i, j in combinations(idx, 2):
        s = t[i, j]
        d = degree(s)
        a, b = s
        assert d == degree(raw[i, j])
        f = pd.norm(s)
        assert lo <= d <= hi and len(f) == d+1 and coprime(b, f)
        counts[d-lo] += 1
        assert coprime(f, seen) and coprime(f, pd.derivative(f))
        seen = pd.mul(seen, f)
        others = [t[i, k] for k in idx if k not in (i, j)]
        cols = [pd.rem(pd.add(pd.mul(c, b), pd.mul(z, a), -1), f) for c, z in others]
        assert all(coprime(v, f) for v in cols)
        assert pd.independent_count(f, cols) == 5
        for u in range(5):
            for v in range(5):
                if u != v and (u, v) != (0, 1):
                    test = [pd.mul(cols[0], cols[u]), pd.mul(cols[1], cols[u]), pd.mul(cols[0], cols[v])]
                    assert pd.independent_count(f, test) == 3
    # Incidence of a pair when the outer and inner omissions are ordered.
    # The label is unique by coprimality. Plücker gives the same column
    # order at each pair, with no possible negative stabilizer by the flags.
    stars = [{(min(i, j), max(i, j)): (-1)**(j-int(j > i)) for j in idx if i != j}
             for i in idx]
    target, moves = stars[0], stars[1:]
    coeff = {i: (-1)**i for i in range(6)}
    assert apply(dict(enumerate(moves)), coeff) == target
    assert rank(moves) == 6 and len(target) == 6
    wrong = [dict(col) for col in moves]
    wrong[0][1, 2] *= -1
    assert rank(wrong+[target]) == 7
    for i in range(7):
        cols = moves[:i]+moves[i+1:]
        hit = int(i == 6)
        assert rank(cols+[target])-rank(cols) == 1-hit
        if engine:
            res = engine.coverage(sorted(target), cols, {ij: {} for ij in combinations(idx, 2)})
            assert res["wanted"] == 6 and res["covered"] == hit and res["outside"] == 15
    return tuple(counts)


def check(root=None):
    assert P == 1021 and all(P % k for k in range(2, 32))
    engine = load_engine(root) if root else None
    return replay((0, 0, 0, 0, 0), engine), replay((1, 2, 0, 0, 0), engine)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    print("counts in degrees 5, 6, 7", check(parser.parse_args().engine))
