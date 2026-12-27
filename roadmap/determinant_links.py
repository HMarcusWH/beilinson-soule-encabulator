"""Exact detector and two simultaneous fillings in DETERMINANT-LINKS.md.

    python3 -IB roadmap/determinant_links.py --full --engine ../Riemann-Encabulator-2

The additive symbols are valuations of three independent prime ratios.
In full mode realize the squares and the filling grids by integral minors
on y^2=x^3+17. Modular arithmetic is only used for open conditions.
"""
import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rank_two as rt
from matrix_loops import apply, combine, load_engine, rank
from shared_faces import parity

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def clean(c):
    return {k: v for k, v in c.items() if v}


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def add(out, rows, cols, coeff):
    if len(set(rows)) != len(rows) or len(set(cols)) != len(cols):
        return
    a = min(rows+cols)
    key = tuple(tuple(sub(x, a) for x in sorted(t)) for t in (rows, cols))
    out[key] += coeff*parity(rows)*parity(cols)


def face(chain, side):
    out = Counter()
    for pair, coeff in chain.items():
        t = pair[side]
        for j in range(len(t)):
            u = list(pair)
            u[side] = t[:j]+t[j+1:]
            add(out, *u, coeff*(-1)**j)
    return clean(out)


def left(x):
    return face(x, 0)


def right(x):
    return face(x, 1)


def transpose(x):
    out = Counter()
    for (r, s), coeff in x.items():
        a = min(r+s)
        add(out, tuple(sub(a, z) for z in s), tuple(sub(a, z) for z in r), coeff)
    return clean(out)


def alternating(x):
    return combine(x, transpose(x), -1)


def cone(x, tag):
    # Cone on the right, with one constant choice per oriented left base.
    out = Counter()
    for (r, s), coeff in x.items():
        v = (tag+1, 2*tag+1, tag+2)
        apex = tuple(a+b for a, b in zip(min(r), v))
        add(out, r, (apex,)+s, coeff)
    y = clean(out)
    if any(s for r, s in x):
        assert all(s for r, s in x) and not right(x)
    assert right(y) == x
    return y


def eta(x):
    out = Counter()
    for (r, s), coeff in x.items():
        add(out, r+s, (), coeff)
    return clean(out)


def wedge(x):
    total = 0
    for (r, s), coeff in x.items():
        assert not s and len(r) == 4
        m = [sub(t, r[0]) for t in r[1:]]
        total += coeff*sum(parity(p)*prod(m[i][j] for i, j in enumerate(p))
                           for p in permutations(range(3)))
    return total


def cube():
    out = Counter()
    for order in permutations(range(3)):
        u = [0]*3
        t = [tuple(u)]
        for i in order:
            u[i] += 1
            t.append(tuple(u))
        add(out, tuple(t), (), parity(order))
    assert not left(out) and wedge(out) == 6
    return clean(out)


def cycles(t, tag):
    a = cone(t, tag)
    b = cone(left(a), tag+1)
    w = left(b)
    assert not left(w) and not right(w)
    # eta on a p-by-q grid concatenates row then column labels.
    for x in (a, b):
        p = len(next(iter(x))[0])
        assert left(eta(x)) == combine(eta(left(x)), eta(right(x)), (-1)**p)
    assert not left(eta(w)) and abs(wedge(eta(w))) == 6
    return a, b, w


def build():
    t = cube()
    a, b, w = cycles(t, 1)
    c, d, z = cycles(t, 4)
    h = cone(combine(a, c, -1), 7)
    k = cone(combine(combine(b, d, -1), left(h), -1), 8)
    y = combine(w, z, -1)
    assert left(right(k)) == y and right(left(k)) == y
    u, v = alternating(w), alternating(z)
    assert wedge(eta(u)) == wedge(eta(v)) and abs(wedge(eta(u))) == 12
    assert not left(eta(u)) and not left(eta(v))
    return u, v, k


def solve(engine, a, b, k):
    cols = {key: alternating(left(right({key: 1}))) for key in k}
    y = combine(a, b, -1)
    assert apply(cols, k) == y
    rows = set().union(*cols.values())
    out = {r: left({r: 1}) for r in rows}
    assert all(not apply(out, col) and not wedge(eta(col)) for col in cols.values())
    exterior = rows-set(y)
    if engine:
        result = engine.coverage(sorted(y), list(cols.values()), out)
        sol = engine._solve(list(cols.values()), y)
        assert sol and apply(cols, {list(cols)[i]: x for i, x in sol.items()}) == y
        assert all(engine._solve(list(cols.values()), z) is None for z in (a, b))
        dims = result["rank_A"], result["rank_out"]
    else:
        dims = rank(cols.values()), rank([{r: x for r, x in c.items() if r in exterior}
                                        for c in cols.values()])
    return len(y), len(exterior), len(cols), *dims


pl = rt.td.pl
scale = rt.td.scale
norm = rt.td.normalize
F = rt.times(((-2, 1), ()), ((-1,), (1,)))
# f has two points over x=2, with y=+5,-5, and three over y=1.
# Its conjugate multiplier gives (x-2)(x^3+16).
MULT = ((1,), (1,))
DEN = pl.prod((-2, 1), (16, 0, 0, 1))


def divf(v):
    def div(x):
        a = list(x)
        b = [0]*max(0, len(x)-len(DEN)+1)
        for i in reversed(range(len(b))):
            b[i] = a[i+len(DEN)-1]
            for j, t in enumerate(DEN):
                a[i+j] -= t*b[i]
        assert not any(a)
        return pl.trim(b)
    q = tuple(map(div, rt.times(v, MULT)))
    assert rt.times(q, F) == v
    return q


@lru_cache(None)
def lift(g):
    ratio = prod(Fraction(p)**a for p, a in zip((2, 3, 5), g))
    a, b = ratio.numerator, ratio.denominator
    assert a != b
    # Values 24*a at x=2 and 24*b at y=1. Generic multiples of
    # f separate different functions without changing either value.
    seed = 373
    for t in g:
        seed = (48271*(seed+173*t)) % rt.P
    r = ((16*a+8*b, 0, 0, a-b), ())
    x = pl.combine(r, scale(F, (seed % 100003)-50000), 1)
    assert pl.degree(x) == 6
    return x


def determinant(mat):
    total = rt.ZERO
    for p in permutations(range(len(mat))):
        x = rt.ONE
        for i, j in enumerate(p):
            x = rt.times(x, mat[i][j])
        total = pl.combine(total, x, parity(p))
    for _ in range(len(mat)-1):
        total = divf(total)
    return total


def normalized_entry(g):
    # lift(g) has denominator factor b. These factors must be separated
    # on rows and columns when expanding a minor.
    return prod(p**max(0, -a) for p, a in zip((2, 3, 5), g))


@lru_cache(None)
def minor(r, s):
    if not r:
        return norm(F)
    # Clear all denominators by a single scalar on this submatrix.
    den = prod(normalized_entry(sub(y, x)) for x in r for y in s)
    mat = [[scale(lift(sub(y, x)), den//normalized_entry(sub(y, x))) for y in s]
           for x in r]
    return norm(determinant(mat))


def full_grid(r, s):
    p = len(r)
    slots = tuple(range(p+len(s)))
    labels = {}
    for ii in combinations(slots, p):
        x = tuple(t for j, t in enumerate(r) if j not in ii)
        y = tuple(t for j, t in enumerate(s, p) if j in ii)
        f = minor(x, y)
        if x:
            rt.norm(f)
            assert rt.coprime(rt.norm(f), DEN)
            assert pl.degree(f) > 5
        labels[ii] = f
    for i, j in combinations(labels, 2):
        if len(set(i) & set(j)) == p-1 and norm(F) not in (labels[i], labels[j]):
            assert rt.disjoint(labels[i], labels[j])
    return labels


def test_grids(k):
    degrees = Counter()
    for (r, s) in k:
        labels = full_grid(r, s)
        degrees.update(map(pl.degree, labels.values()))
    return dict(degrees)


def invert(x):
    a, b = x
    return norm((a, tuple(-t for t in b)))


EDGES = tuple(combinations(range(4), 2))


@lru_cache(None)
def oriented(w):
    # All edge labels in these actual quadruples are distinct.
    assert len(set(w)) == 6
    edges = dict(zip(EDGES, w))
    p = sorted(range(4), key=lambda i: sorted(f for e, f in edges.items() if i in e))
    return tuple(edges[tuple(sorted((p[i], p[j])))] for i, j in EDGES), parity(p)


def signed_word(col, word, c):
    for w, factor in ((word, 1), (tuple(invert(z) for z in word), -1)):
        key, sign = oriented(w)
        col[key] += sign*c*factor


def span(word):
    return rank([{(i, j): c for i, poly in enumerate(f) for j, c in enumerate(poly)}
                 for f in word])


def square_links(w):
    out = Counter()
    for (r, s), coeff in w.items():
        labels = full_grid(r, s)
        word = tuple(labels[e] for e in EDGES)
        # 5 and 6 are coprime. Four independent minors exclude the cone.
        assert sorted(map(pl.degree, word)) == [5, 6, 6, 6, 6, 7]
        assert span(word) >= 4
        signed_word(out, word, coeff)
    return clean(out)


def actual_column(key):
    # Project then delete. Retain all thirty outputs before projecting.
    labels = full_grid(*key)
    assert len(set(labels.values())) == 20
    out = Counter()
    for i, j in permutations(range(6), 2):
        r = [a for a in range(6) if a not in (i, j)]
        w = tuple(labels[tuple(sorted((i, r[a], r[b])))] for a, b in EDGES)
        c = (-1)**(i+j-int(i < j))
        signed_word(out, w, c)
        signed_word(out, w[::-1], -c)
    return clean(out)


def geometry(engine, a, b, k):
    # f itself has two points with the same x. Their disjointness
    # from the other minors was checked in full_grid using DEN.
    def next_maps(r):
        out = Counter()
        for i in range(4):
            for op in (False, True):
                word = [f for e, f in zip(EDGES, r) if (i in e) == op]
                out[op, tuple(sorted(word))] += (-1)**(i+1-int(op))*parity(word)
        return clean(out)

    u, v = square_links(a), square_links(b)
    y = combine(u, v, -1)
    cols = {key: actual_column(key) for key in k}
    pivots = (norm(F), invert(F))
    def restrict(col):
        return {r: c for r, c in col.items() if any(f in r for f in pivots)}
    for key, col in cols.items():
        # This checks both complementary signs, all choices of pivot
        # and deletion, and all row/column permutations used in gluing.
        assert restrict(col) == square_links(alternating(left(right({key: 1}))))
    total = apply(cols, k)
    assert restrict(total) == y
    rows = set().union(*cols.values())
    # Even the off-pivot rows survive the strengthened projection.
    assert all(span(r) == 4 and {6, 7} <= set(map(pl.degree, r)) for r in rows)
    assert Counter(sum(pl.degree(f) == 6 for f in r) for r in total) == {
        4: 144, 3: 960, 1: 1728}
    nxt = {r: next_maps(r) for r in rows}
    assert all(not apply(nxt, col) for col in cols.values())
    assert not apply(nxt, total)
    missing = apply(nxt, y)
    assert all(any(op == side for op, _ in missing) for side in (False, True))
    if engine:
        inside = [restrict(col) for col in cols.values()]
        sol = engine._solve(inside, y)
        assert sol and {list(k)[j]: z for j, z in sol.items()} == k
        assert engine._solve(inside, u) is None and engine._solve(inside, v) is None
        assert engine._solve(list(cols.values()), y) is None
        assert engine._solve(list(cols.values()), total) == sol
    return len(y), len(restrict(dict.fromkeys(rows, 1)))-len(y), len(total)-len(y), len(rows)


def companion_test():
    # y^2 = x^3-x, P=(0,0), h=y/x.  Coordinates in the two
    # summands are (1,h) and (1,h,x) respectively.
    data = [(2, 5, 17), (7, 5, -12), (-3, 5, 13), (11, 5, 32), (8, 29, 19)]
    def vector(a, c, t):
        return a, 1, t*a, c*a+t, c
    def det(v, w):
        # x*det in the trivialization.  x*h^2=x^2-1, x*h=y.
        def cross(v, w):
            a, b, *_ = v
            _, _, u, t, s = w
            return (-b*t, a*u, a*s+b*t), (a*t+b*u, b*s)
        return pl.combine(cross(v, w), cross(w, v))
    def good(x):
        a, b = x
        n = pl.plus(pl.prod(a, a), pl.prod((0, -1, 0, 1), pl.prod(b, b)), -1)
        assert len(n) == pl.degree(x)+1 and n[-1] % rt.P
        assert rt.coprime(n, b) and rt.coprime(n, tuple(i*t for i, t in enumerate(n) if i))
        return n

    v = [vector(*t) for t in data]
    def volume(cols):
        return sum(parity(p)*prod(cols[i][j] for i, j in enumerate(p))
                   for p in permutations(range(5)))
    vol = volume(v)
    assert vol
    labels = {e: det(v[e[0]], v[e[1]]) for e in combinations(range(5), 2)}
    norms = list(map(good, labels.values()))
    assert all(rt.coprime(a, b) for a, b in combinations(norms, 2))
    hits = 0
    for i, (_, c, t) in enumerate(data):
        mate = (1, 0, t, c, 0)
        assert det(v[i], mate) == ((-c,), ())
        weights = [volume(v[:j]+[mate]+v[j+1:]) for j in range(5)]
        assert all(sum(x*y[h] for x, y in zip(weights, v)) == vol*mate[h]
                   for h in range(5))
        for j in range(5):
            if i == j:
                continue
            f = det(v[i], v[j])
            value = rt.ZERO
            for z, w in enumerate(weights):
                if z not in (i, j):
                    value = pl.combine(value, scale(det(v[i], v[z]), w), 1)
            assert pl.combine(value, scale(f, weights[j]), 1) == ((-c*vol,), ())
            hits += pl.degree(f) == 5
    assert hits == 8
    return hits


def reflection_test():
    # A variable point w=(y,xy,1) and five constant columns. Verify
    # every triple and all swaps at faces with two unit determinants.
    constants = [(1, 0, 0), (0, 1, 0), (2, 3, 1), (-1, 4, 1), (4, 7, 1)]
    w = (((), (1,)), ((), (0, 1)), rt.ONE)
    const = [tuple(scale(rt.ONE, t) if t else rt.ZERO for t in a) for a in constants]
    def det(triple):
        x = rt.ZERO
        for p in permutations(range(3)):
            y = rt.ONE
            for i, j in enumerate(p):
                y = rt.times(y, triple[i][j])
            x = pl.combine(x, y, parity(p))
        assert x != rt.ZERO
        return norm(x)

    for t in combinations(const, 3):
        assert det(t) == rt.ONE
    labels = {(i, j): det((w, const[i], const[j])) for i, j in combinations(range(5), 2)}
    assert [ij for ij, f in labels.items() if f == rt.ONE] == [(0, 1)]
    for ij, f in labels.items():
        if f == rt.ONE:
            continue
        rt.norm(f)
        for kl, g in labels.items():
            if ij != kl and g != rt.ONE and set(ij) & set(kl):
                assert rt.disjoint(f, g)
    for indices in combinations(range(5), 3):
        assert span([rt.ONE]+[labels[e] for e in combinations(indices, 2)]) == 3
    for t in const[2:]:
        def reflect(v):
            return tuple(pl.combine(rt.times(pl.combine(w[i], t[i], 1), v[2]),
                                    v[i]) for i in range(2)) + (v[2],)
        assert reflect(w) == t and reflect(t) == w
        for direction in const[:2]:
            assert reflect(direction) == tuple(scale(x, -1) for x in direction)
    return len(const)-2


def check(root=None, full=False):
    engine = load_engine(root) if root else None
    a, b, k = build()
    basic = solve(engine, a, b, k)
    extra = None
    if full:
        extra = test_grids(k), geometry(engine, a, b, k)
        assert extra == ({5: 48, 6: 432, 7: 480}, (144, 636, 2688, 4140))
    return (wedge(eta(a)), wedge(eta(b))), basic, companion_test(), reflection_test(), extra


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    print('wedges, local dimensions, companions, reflections, actual grid and exterior checks',
          check(args.engine, args.full))
