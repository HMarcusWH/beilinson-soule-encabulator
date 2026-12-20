"""Parametrize the simple six-word diagram. Retain all matching factors."""
from itertools import permutations, product, combinations
from functools import lru_cache
from collections import Counter, defaultdict
import flint as fl
R = fl.fmpq_mpoly_ctx.get(('x', 'y', 'z'))
x, y, z = R.gens()
o = R.constant(1)
O = (0 * o, o)
I = (o, 0 * o)
U = (o, o)
T = range(4)
edges = list(combinations(T, 2))
base = (I, O, U)


def orbit(v):
    a, b = v
    return [(a, b, 1), (b, a, -1), (b - a, b, -1), (b, b - a, 1), (a, a - b, -1), (a - b, a, 1)]


def twist(t, r):
    return orbit(r)[t][:2]


def sig(t):
    return orbit(U)[t][-1]


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def cross(a, b, c, d):
    return (det(a, c) * det(b, d), det(a, d) * det(b, c))


def four(w):
    return [cross(*w[:i], *w[i + 1:]) for i in range(5)]


def norm(f):
    return str(f / f.leading_coefficient())


@lru_cache(None)
def poly(s):
    return fl.fmpq_mpoly(s, R)


@lru_cache(None)
def factors(s):
    f = poly(s)
    c, L = f.factor()
    a = R.constant(c)
    for h, m in L:
        a *= h ** m
    assert a == f
    return frozenset((norm(h) for h, m in L))


def fac(f):
    return factors(norm(f))


def chart(b, t):
    A = base + ((x, o), (y, o))
    B = base + (twist(b, (x, o)), (z, o))
    u, v = (four(A), four(B))
    C = [base + (u[i], twist(t[i], v[i])) for i in T]
    return [A, B] + C


def profiles():
    for b in (2, 3):
        for t in product([i for i in range(6) if sig(i) == sig(b)], repeat=4):
            yield (b, t)


def conditions(b, t):
    W = chart(b, t)
    V = [four(w) for w in W]
    old = V[0] + V[1][:4]
    new = [u[:3] for u in V[2:]]
    bad = {f for r in old + sum(new, []) for w in (r[0], r[1], r[0] - r[1]) for f in fac(w)}
    table = {}
    for i, j in edges:
        D = {}
        for p, q in product(range(3), repeat=2):
            for h in range(6):
                if sig(h) * (-1) ** (p + q + i + j) != -1:
                    continue
                g = det(new[i][p], twist(h, new[j][q]))
                D[p, q, h] = None if not g else fac(g) - bad
        table[i, j] = D
    return (table, bad)


def union(D):
    if None in D.values():
        return None
    return set().union(*D.values())
