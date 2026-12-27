"""Replay projected determinant evaluations, signs, rank tests and all exterior rows.

    python3 -IB roadmap/projective_symbols.py --engine ../Riemann-Encabulator-2

Work over the algebraic closure of F_1021 on y^2=x^3+17. All functions
are in x. Simple roots away from the branch values lift to two distinct
points with identical data. Chain arithmetic and RE2 ranks are rational.
"""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_loops import apply, load_engine, rank

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

P = 1021


# Polynomials in ascending order, with the empty tuple for zero.
def poly(a):
    t = [c % P for c in a]
    while t and not t[-1]:
        t.pop()
    return tuple(t)


def add(a, b, scale=1):
    return poly((a[i] if i < len(a) else 0)+scale*(b[i] if i < len(b) else 0)
                for i in range(max(len(a), len(b))))


def mul(a, b):
    t = [0]*(len(a)+len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            t[i+j] += x*y
    return poly(t)


def rem(a, b):
    while a and len(a) >= len(b):
        a = add(a, (0,)*(len(a)-len(b))+b, -a[-1]*pow(b[-1], -1, P))
    return a


def coprime(a, b):
    while b:
        a, b = b, rem(a, b)
    return len(a) == 1


def value(a, x):
    r = 0
    for c in reversed(a):
        r = (r*x+c) % P
    return r


def interpolate(data):
    a, d = (), (1,)
    for x, y in data:
        a = add(a, d, (y-value(a, x))*pow(value(d, x), -1, P))
        d = mul(d, (-x, 1))
    return a


def split(xs):
    a = (1,)
    for x in xs:
        a = mul(a, (-x, 1))
    return a


def roots(a):
    xs = [x for x in range(P) if not value(a, x)]
    assert len(xs) == len(a)-1
    return xs


def independent_count(f, cols):
    # Rank is unchanged by separable splitting and evaluation at all roots.
    pivots = {}
    for c in cols:
        v = rem(c, f)
        while v and len(v) in pivots:
            v = add(v, pivots[len(v)], -v[-1])
        if v:
            pivots[len(v)] = mul(v, (pow(v[-1], -1, P),))
    return len(pivots)


def signed(xs, cols):
    # Normalize each column at the first point. Try each column as
    # a reference to remove the simultaneous row scalings.
    vectors = []
    for c in cols:
        factor = pow(value(c, xs[0]), -1, P)
        vectors.append(tuple(value(c, x)*factor % P for x in xs))
    if len(set(vectors)) != len(cols):
        return None, 0
    choices = {}
    for v in vectors:
        inv = tuple(pow(x, -1, P) for x in v)
        key = [tuple(x*y % P for x, y in zip(w, inv)) for w in vectors]
        sign = (-1)**sum(x > y for i, x in enumerate(key) for y in key[i+1:])
        row = tuple(sorted(key))
        if choices.setdefault(row, sign) != sign:
            return None, 0
    first = min(choices)
    return (tuple(xs), first), choices[first]


def evaluate(ts, project):
    out = Counter()
    seen = (17, 0, 0, 1)
    for i, f in enumerate(ts):
        assert len(f) > 1 and coprime(f, seen)
        assert coprime(f, poly(j*f[j] for j in range(1, len(f))))
        seen = mul(seen, f)
        cols = ts[:i]+ts[i+1:]
        if project and independent_count(f, cols) < len(cols):
            continue
        if not project and any(independent_count(f, pair) == 1 for pair in combinations(cols, 2)):
            continue
        row, sign = signed(roots(f), cols)
        if sign:
            out[row] += (-1)**i * sign
    return {i: x for i, x in out.items() if x}


def circuit(f):
    a = [split(xs) for xs in ((147, 245, 588, 679), (410, 611, 740, 863), (24, 325, 411, 946))]
    a.append(mul(add(add(*a[:2]), a[2]), (-1,)))
    b = split((875, 883))
    assert not rem(add(a[0], f, -1), b)
    assert independent_count(f, a+[b]) == 4
    assert all(independent_count(f, c) == 3 for c in combinations(a, 3))
    moves = [evaluate([f]+a+[b], False)]
    for i, g in enumerate(a):
        u, v, w = a[:i]+a[i+1:]
        assert not rem(add(add(u, v), w), g)
        # Match g at the two outsider determinants, keep values mod g.
        h = interpolate([(x, value(g, x)) for x in roots(f)+roots(b)] +
                        [(x, value(u, x)) for x in roots(g)])
        assert not rem(add(h, g, -1), mul(f, b))
        lifts = [h, v, mul(add(h, v), (-1,))]
        moves.append(evaluate([g]+lifts+[f, b], False))
    return a+[b], moves


def pencil(f):
    a = []
    for j in range(1, 6):
        t = (1,)
        for _ in range(5):
            t = mul(t, (-j, 1))
        a.append(add(t, (1,), -1))
    assert independent_count(f, a) == 5
    moves = [evaluate([f]+a, True)]
    for i, g in enumerate(a):
        cols = [f]+a[:i]+a[i+1:]
        assert independent_count(g, cols) == 5
        lifts = [rem(t, g) for t in cols]
        assert all(len(t) <= 5 for t in lifts)
        moves.append(evaluate([g]+lifts, True))
    return a, moves


def replay(f, case, engine):
    cols, moves = case(f)
    xs = roots(f)
    target, sign = signed(xs, cols)
    assert sign and moves[0][target] == sign and len(moves[0]) == len(moves)
    # Independent row and column scaling preserves this orientation.
    b = [mul(c, (5*j+1,)) for j, c in enumerate(cols)]
    b = [mul(c, (3, 1)) for c in b]
    assert signed(xs, b) == (target, sign)
    assert signed(xs, [b[1], b[0]]+b[2:]) == (target, -sign)
    coeff = {0: sign}
    for i, c in enumerate(moves[1:], 1):
        (row, t), = c.items()
        assert row != target
        coeff[i] = -sign*moves[0][row]*t
    assert apply(dict(enumerate(moves)), coeff) == {target: 1}
    full = rank(moves)
    assert full == len(moves)
    for j in range(len(moves)+1):
        chosen = moves[:j]+moves[j+1:]
        ok = int(j == len(moves))
        assert rank(chosen+[{target: 1}])-rank(chosen) == 1-ok
        if engine:
            res = engine.coverage([target], chosen, {i: {} for i in moves[0]})
            assert res["wanted"] == 1 and res["covered"] == ok
            assert res["outside"] == full-1
    return len(moves), full-1


def check(root=None):
    assert all(P % i for i in range(2, 32))
    engine = load_engine(root) if root else None
    f = poly((-1, 0, 0, 0, 0, 0, 1))
    return replay(f, circuit, engine), replay(f, pencil, engine)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    print("circuit pencil (moves, exterior)", *check(parser.parse_args().engine))
