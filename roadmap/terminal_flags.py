"""Exact flags shared by D6 columns at different order-six determinants.

    python3 -IB roadmap/terminal_flags.py --engine ../Riemann-Encabulator-2

Use actual rational functions on y^2=x^3+17. Compute the dual bases in
the six-point algebra, then the flags in L4 at all thirty children. See
TERMINAL-FLAGS.md. Good reduction is used only for open conditions.
"""
import argparse
from collections import Counter
from itertools import combinations, permutations
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import terminal_differential as td
from grid_blocks import N, PIVOT, apply, load_engine, norm, parity, pl, rt, scale
from matrix_loops import modular_rank

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def residue(t, h):
    # The coefficient of x^2 y in the representative of order at most 7
    # without x^3 is the residue functional up to common scalar.
    assert h[0][-1] == 1 and pl.degree(h) == 6
    while max(map(len, t)) > 3:
        i = max((i for i in range(2) if len(t[i]) > 3), key=lambda i: 2*len(t[i])+3*i)
        shift = (0,)*(len(t[i])-4)+(t[i][-1],)
        mul = ((), shift) if i else (shift, ())
        t = pl.combine(t, rt.times(h, mul))
    return t


def primitive(q):
    den = lcm(*(x.denominator for x in q))
    integers = [int(x*den) for x in q]
    d = gcd(*integers)
    assert d
    if next(x for x in integers if x) < 0:
        d = -d
    return tuple(x//d for x in integers)


def basis(t):
    # The five trailing functions form a fixed basis of L5.
    v = [((3, 5, 2), (7, 4, 1)), ((4, 1, 3), (2, 1)), ((1, 4, 7), (3, 5)),
         ((7, 2, 1), (6, 3)), ((1, 3, 8), (4, 7)), ((6, 5, 4), (1, 2))]
    h = pl.combine(PIVOT, v[1], t)
    hnorm = rt.norm(h)
    products = [[residue(rt.times(a, b), h) for b in v] for a in v]
    gram = [[u[1][2] if len(u[1]) == 3 else 0 for u in row] for row in products]
    dual = [primitive(row) for row in td.inverse(gram)]
    for coeff in [*dual, *([int(i == j) for j in N] for i in N)]:
        u = rt.ZERO
        for c, a in zip(coeff, v):
            u = pl.combine(u, a, c)
        assert rt.coprime(rt.norm(u), hnorm)
    lifted = {}
    for i, j in permutations(N, 2):
        s = rt.ZERO
        for k, c in enumerate(dual[i]):
            s = pl.combine(s, products[k][j], c)
        assert pl.degree(s) == 5
        assert rt.coprime(rt.norm(norm(s)), hnorm)
        assert i or norm(s) == v[j]
        lifted[i, j] = s
    assert len(set(map(norm, lifted.values()))) == 30
    return h, lifted


def divide(t, h):
    q = rt.ZERO
    while max(map(len, t)) > 3:
        i = max((i for i in range(2) if len(t[i]) > 3), key=lambda i: 2*len(t[i])+3*i)
        shift = (0,)*(len(t[i])-4)+(t[i][-1],)
        mul = ((), shift) if i else (shift, ())
        q = pl.combine(q, mul, 1)
        t = pl.combine(t, rt.times(h, mul))
    assert t == rt.ZERO
    return norm(q)


def pairs(g, cols):
    # In the five-point algebra set y=-a/b for g=a+by. Nonzero b and
    # separable norm are checked in rt.norm. Every ratio takes >=3 values.
    f = rt.norm(g)
    a, b = g
    reps = [pl.plus(pl.prod(c, b), pl.prod(d, a), -1) for c, d in cols]
    for v in reps:
        assert rt.coprime(v, f)
    for v, w in combinations(reps, 2):
        rows = [rt.remainder(pl.prod(x, y), f) for x, y in ((v, v), (v, w), (w, w))]
        assert modular_rank([r+(0,)*(5-len(r)) for r in rows], rt.P) == 3


def l4(u):
    a, b = u
    assert pl.degree(u) == 4
    return a+(b[0] if b else 0,)


def flag(line):
    # Pluecker coordinates of the proper initial spans in dimension four.
    result = []
    for r in range(1, 4):
        minors = []
        for j in combinations(range(4), r):
            c = 0
            for p in permutations(j):
                z = parity(p)
                for k, l in enumerate(p):
                    z *= line[k][l]
                c += z
            minors.append(c)
        result.append(primitive(minors))
    return tuple(result)


def flags(t):
    h, s = basis(t)
    result = Counter()
    via_flags = Counter()
    for i, j in permutations(N, 2):
        g = s[i, j]
        mid = tuple(k for k in N if k not in (i, j))
        pairs(norm(g), [h]+[s[i, k] for k in mid])
        # Reversing i,j checks the dual pairs at another child, so check
        # the actual dual list at g separately as well.
        pairs(norm(g), [h]+[s[k, j] for k in mid])
        children = {}
        order = (-1,)+mid
        for k in order:
            if k == -1:
                y = {l: td.difference(g, s[i, l]) for l in mid}
            else:
                y = {-1: td.difference(g, s[k, j])}
                for l in mid:
                    if l != k:
                        y[l] = divide(pl.combine(rt.times(s[i, l], s[k, j]),
                                                rt.times(g, s[k, l])), h)
            cols = {a: l4(b) for a, b in y.items()}
            assert modular_rank(list(cols.values()), rt.P) == 4
            children[k] = cols
            for perm in permutations(y):
                key = (norm(g), flag([cols[l] for l in perm]))
                result[key] += (-1)**(i+j-int(j > i))*parity(perm+(k,))
        # A parent flag has j first, a permutation of mid, then i last.
        # Move h through all five positions after removing the endpoints.
        for interior in permutations(mid):
            sign = parity((j,)+interior+(i,))
            for pos in range(5):
                v = interior[:pos]+(-1,)+interior[pos:]
                cols = children[v[-1]]
                key = (norm(g), flag([cols[l] for l in v[:-1]]))
                via_flags[key] += sign*(-1)**(5+pos)
    assert result == via_flags
    assert len(result) == 3600 and all(abs(x) == 1 for x in result.values())
    return dict(result)


def check(root=None):
    cols = [flags(t) for t in (1, 2, 3)]
    together = set().union(*cols)
    shared = set.intersection(*map(set, cols))
    assert len({k[0] for k in together}) == 72
    assert Counter(Counter(k[0] for k in shared).values()) == {60: 8, 120: 1}
    assert all(len(set(a) & set(b)) == len(shared) for a, b in combinations(cols, 2))
    assert all(len({c[k] for c in cols}) == 1 for k in shared)
    coeff = {0: 1, 1: -3, 2: 2}
    target = apply(cols, coeff)
    assert not shared.intersection(target)
    if root:
        engine = load_engine(root)
        assert engine._solve(cols, target) == coeff
        assert engine._ranks(cols, set(target)) == (3, 1)
        assert all(engine._solve(cols[:i]+cols[i+1:], target) is None for i in range(3))
    assert (len(together), len(shared), len(target)) == (9600, 600, 9000)
    return len(together), len(shared), len(target)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print("order-six determinants and shared flags", check(parser.parse_args().engine))
