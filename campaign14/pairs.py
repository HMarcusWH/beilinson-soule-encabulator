"""Enumerate exact exceptional curves for a relation on two nonzero five-point classes."""
from collections import defaultdict
import flint as fl
from sympy import Matrix
if not __debug__:
    raise RuntimeError('Assertions required')
R = fl.fmpq_mpoly_ctx.get(('x', 'y'))
x, y = R.gens()
o = R.constant(1)
z = R.constant(0)
I = (o, z)
O = (z, o)
U = (o, o)
X = (x, o)
Y = (y, o)


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def cross(a, b, c, d):
    return (det(a, c) * det(b, d), det(a, d) * det(b, c))


def four(W):
    return [cross(*W[:i] + W[i + 1:]) for i in range(5)]


def orbit(v):
    a, b = v
    return [(a, b, 1), (b, a, -1), (b - a, b, -1), (b, b - a, 1), (a, a - b, -1), (a - b, a, 1)]


def factors(p):
    if not p:
        return
    q, L = p.factor()
    a = R.constant(q)
    for f, m in L:
        a *= f ** m
        yield str(f / f.leading_coefficient())
    assert a == p


def comparisons(L):
    bad = {q for a, b in L for k in (a, b, a - b) for q in factors(k)}
    base = []
    special = defaultdict(list)
    for i, (a, b) in enumerate(L):
        for j in range(i, len(L)):
            for u, v, h in orbit(L[j]):
                d = a * v - b * u
                if not d:
                    base.append((i, j, h))
                else:
                    for q in factors(d):
                        if q not in bad:
                            special[q].append((i, j, h))
    return (base, special)


def make(n, edges):
    adj = [[] for i in range(n)]
    for i, j, h in edges:
        adj[i].append((j, h))
        adj[j].append((i, h))
    left = set(range(n))
    out = []
    while left:
        a = min(left)
        seen = {a: 1}
        todo = [a]
        odd = False
        while todo:
            i = todo.pop()
            for j, h in adj[i]:
                t = seen[i] * h
                if j in seen:
                    odd |= t != seen[j]
                else:
                    seen[j] = t
                    todo.append(j)
        left.difference_update(seen)
        if not odd:
            row = [0] * (n // 5)
            for i, t in seen.items():
                row[i // 5] += (-1) ** (i % 5) * t
            if any(row):
                out.append(row)
    return Matrix(out) if out else Matrix.zeros(0, n // 5)
