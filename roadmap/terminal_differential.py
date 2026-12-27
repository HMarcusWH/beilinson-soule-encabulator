"""Exact D5 D6 replay in TERMINAL-DIFFERENTIAL, on the 30-row example.

    python3 -IB roadmap/terminal_differential.py --engine ../Riemann-Encabulator-2

Use integer functions on y^2=x^3+17 over Q and exact proportionality
tests modulo the low determinants. Good reduction checks nonvanishing.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plucker_reduction as pl
import pole_descent as pd
from matrix_loops import apply, load_engine, modular_rank

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


P = 1000003
H = (16, -4, -4, 1), ()
IDX = tuple(range(6))


def inverse(a):
    rows = [[Fraction(x) for x in r]+[Fraction(i == j) for j in range(len(a))]
            for i, r in enumerate(a)]
    for i in range(len(a)):
        k = next(k for k in range(i, len(a)) if rows[k][i])
        rows[k], rows[i] = rows[i], rows[k]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for k in range(len(a)):
            if k != i:
                rows[k] = [x-rows[k][i]*y for x, y in zip(rows[k], rows[i])]
    return [r[len(a):] for r in rows]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def raw_lifts(matrix):
    # Use the rational points and lifting convention of pole_descent.
    h = pl.prod(pl.prod((2, 1), (-2, 1)), (-4, 1))
    assert h == H[0]
    ev = [(1, x, x*x, y, x*y) for x, y in pd.POINTS]
    interp = inverse(ev[:5])
    deriv = tuple(i*t for i, t in enumerate(h) if i)
    den = [2*y*dot(deriv, (1, x, x*x)) for x, y in pd.POINTS]
    lifts = {}
    for j, dual in enumerate(inverse(matrix)):
        group = {}
        assert all(dual)
        for i, column in enumerate(zip(*matrix)):
            if j == i:
                continue
            vals = [d*a*b for d, a, b in zip(den, dual, column)]
            t = [dot(row, vals[:5]) for row in interp]
            assert [dot(row, t) for row in ev] == vals
            group[i] = t
        scale = lcm(*(x.denominator for t in group.values() for x in t))
        for i, t in group.items():
            a, b, c, u, v = (int(x*scale) for x in t)
            assert v
            lifts[j, i] = ((a, b, c), (u, v))
    return lifts


def normalize(pair):
    c = gcd(*pair[0], *pair[1])
    assert c
    if next(x for r in pair for x in r if x) < 0:
        c = -c
    return tuple(pl.trim(x//c for x in r) for r in pair)


def scale(t, c):
    return tuple(pl.trim(x*c for x in r) for r in t)


def difference(a, b):
    return normalize(pl.combine(scale(b, a[1][1]), scale(a, b[1][1])))


def divide_h(t):
    def div(a):
        q = [0]*max(0, len(a)-3)
        while len(a) >= 4:
            i = len(a)-4
            q[i] = a[-1]
            a = pl.plus(a, (0,)*i+H[0], -q[i])
        assert not a
        return pl.trim(q)
    return normalize(tuple(div(a) for a in t))


def signed_drop(order, i):
    return (-1)**order.index(i)


def output(t):
    # The distinguished label -1 denotes H in each five-point term.
    for j, i in permutations(IDX, 2):
        s = t[j, i]
        order = (-1,)+tuple(k for k in IDX if k not in (i, j))
        sign = (-1)**j*signed_drop(tuple(k for k in IDX if k != j), i)
        for k in order:
            if k == -1:
                v = {l: difference(s, t[j, l]) for l in order if l != -1}
            else:
                v = {-1: difference(s, t[k, i])}
                for l in order:
                    if l not in (k, -1):
                        v[l] = divide_h(pl.combine(pl.times(t[j, l], t[k, i]),
                                                  pl.times(s, t[k, l])))
            for l in v:
                coef = sign*signed_drop(order, k)*signed_drop(tuple(v), l)
                cols = [s]+[v[b] for b in v if b != l]
                yield (j, i, k, l), v[l], coef, cols


def modulus(d):
    # y=-a/b where b is a nonzero constant. The quartic is monic
    # after scaling. All remainders below are computed over the integers.
    a, (b,) = d
    assert b and len(a) == 3
    return pl.plus(pl.prod(a, a), pd.CURVE, -b*b)


def reduce_poly(t, f):
    # Pseudo-remainder, up to a nonzero rational factor.
    while len(t) >= len(f):
        t = pl.plus(tuple(f[-1]*x for x in t), (0,)*(len(t)-len(f))+f, -t[-1])
    return tuple(t)+(0,)*(4-len(t))


def values(cols, d):
    f = modulus(d)
    a, b = d
    return [reduce_poly(pl.plus(pl.prod(c, b), pl.prod(z, a), -1), f) for c, z in cols]


def good(cols, d, flags=False):
    f = modulus(d)
    assert f[-1] % P and d[1][0] % P
    v = values(cols, d)
    assert modular_rank(v, P) == 4
    if flags:
        for i, j in permutations(range(4), 2):
            if (i, j) != (0, 1):
                tests = [(0, i), (1, i), (0, j)]
                assert modular_rank([reduce_poly(pl.prod(v[a], v[b]), f) for a, b in tests], P) == 3


def check_units(cols, d):
    f = modulus(d)
    # Multiplication by a unit is invertible. Test also the derivative.
    for t in [tuple(i*x for i, x in enumerate(f) if i)]+values(cols, d):
        assert modular_rank([reduce_poly((0,)*i+t, f) for i in range(4)], P) == 4


def same(a, b, d):
    x, y, f = values(a, d), values(b, d), modulus(d)
    for i in range(1, 4):
        u = reduce_poly(pl.prod(x[0], y[i]), f)
        v = reduce_poly(pl.prod(y[0], x[i]), f)
        assert any(u) and any(v)
        assert all(r*v[j] == s*u[j] for r, s in zip(u, v) for j in range(4))


def block(matrix, engine):
    pd.example(matrix)
    t = raw_lifts(matrix)
    groups = defaultdict(list)
    for tag, d, sign, cols in output(t):
        assert pl.degree(d) == 4
        good(cols, d, True)
        check_units(cols, d)
        groups[d].append((tag, sign, cols))
    assert Counter(map(len, groups.values())) == {2: 120, 4: 90}
    detectors = {key: {} for key in t}
    for number, (d, terms) in enumerate(groups.items()):
        if len(terms) == 2:
            (_, a, u), (_, b, v) = terms
            assert a == -b
            same(u, v, d)
            assert terms[0][0][:2] != terms[1][0][:2]
            for tag, sign, _ in terms:
                # The input coordinates are oriented by the incoming D6 signs.
                detectors[tag[:2]][number] = sign
            continue
        by_pair = defaultdict(list)
        for (j, i, k, l), sign, cols in terms:
            assert -1 not in (k, l)
            by_pair[i, l].append((j, k, sign, cols))
        assert len(by_pair) == 2
        merged = []
        for (i, l), pair in by_pair.items():
            (j, k, a, u), (jj, kk, b, v) = sorted(pair)
            assert (jj, kk, b) == (k, j, -a)
            assert u[0] == t[j, i] and v[0] == t[k, i]
            assert u[1] == v[1] == difference(u[0], v[0]) and u[2:] == v[2:]
            # [a,c,U] - [b,c,U] = [a,b,U] by one subdivision.
            w = [u[0], v[0]]+u[2:]
            good(w, d)
            merged.append((a, w))
        (a, u), (b, v) = merged
        assert a == -b
        same(u, v, d)
    incoming = dict.fromkeys(t, 1)
    assert pl.rank(list(detectors.values())) == 29
    assert not apply(detectors, incoming)
    assert all(len(c) == 8 for c in detectors.values())
    if engine:
        result = engine.coverage(sorted(t), [incoming], detectors)
        assert (result['wanted'], result['covered'], result['missing']) == (1, 1, 0)
        flipped = dict(incoming)
        flipped[0, 1] = -1
        try:
            engine.coverage(sorted(t), [flipped], detectors)
        except engine.Rejected:
            pass
        else:
            raise AssertionError('Sign reversal was accepted')
    # In each four-term group use the common intermediate as an exterior
    # row. These are formal row labels before further identifications.
    target = {0: 1, 1: -1, 2: -1, 3: 1}
    cols = [{0: 1, 1: -1, 4: -1}, {2: 1, 3: -1, 4: -1}]
    assert apply(dict(enumerate(cols)), {0: 1, 1: -1}) == target
    if engine:
        for chosen in (cols, cols[:1], cols[1:]):
            result = engine.coverage(sorted(target), chosen, {i: {} for i in range(5)})
            assert result["covered"] == len(chosen)-1 and result["outside"] == 1
    return t, groups


def check(root=None):
    assert all(P % i for i in range(2, 1001))
    engine = load_engine(root) if root else None
    t, first = block(pd.C, engine)
    changed = ((2,)+pd.C[0][1:],)+pd.C[1:]
    u, second = block(changed, engine)
    common = set(map(normalize, t.values())) & set(map(normalize, u.values()))
    assert len(common) == 5 and len(set(first) & set(second)) == 60
    assert all(normalize(t[0, i]) == normalize(u[0, i]) for i in range(1, 6))
    # These are precisely the five terms in list zero. Each has the same
    # determinant and remaining ordered columns, up to column scalings.
    a = {(0, j, i): 1 for j, i in t}
    b = {(int(j != 0), j, i): 1 for j, i in u}
    tests = {key: {} for key in a | b}
    count = 0
    for d, group in second.items():
        if len(group) != 2 or d in first:
            continue
        for (j, i, _, _), s, _ in group:
            assert j != 0
            tests[1, j, i][count] = s
        count += 1
    assert count == 90
    exclusive = [v for k, v in tests.items() if k[0]]
    assert len(exclusive) == 25 and pl.rank(exclusive) == 24
    # The second incoming vector has constant coordinate on its private
    # part. Remove the multiple selected by the pivot, then test block one.
    pivot = (1, 1, 0)
    for group in first.values():
        if len(group) != 2:
            continue
        shared = 0
        for (j, i, _, _), s, _ in group:
            tests[0, j, i][count] = s
            if j == 0:
                shared += s
        if shared:
            tests[pivot][count] = -shared
        count += 1
    assert len(tests) == 55 and count == 210 and pl.rank(list(tests.values())) == 53
    assert not apply(tests, a) and not apply(tests, b)
    if engine:
        for cols in ([a, b], [a], [b]):
            result = engine.coverage(sorted(tests), cols, tests)
            assert result["wanted"] == 2 and result["covered"] == len(cols)
    return sum(map(len, first.values())), len(first), len(tests), pl.rank(list(tests.values()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    print("terms, determinants, union, test rank", check(parser.parse_args().engine))
