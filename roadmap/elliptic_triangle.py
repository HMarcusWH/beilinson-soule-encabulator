"""Check CYCLIC and SINGLETON (1) and (2) over free abelian groups, including overlap.

    .venv/bin/python -B roadmap/elliptic_triangle.py
"""
from collections import Counter
from itertools import permutations, product

from elliptic_fill import add, boundary, column, deletions, differential, f_boundary, ordered, parity

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


class Label(tuple):
    """Integer coefficients of independent point labels. Order is lexicographic."""
    def __add__(self, other):
        return Label(x+y for x, y in zip(self, other, strict=True))

    def __radd__(self, initial):
        assert initial == 0
        return self

    def __neg__(self):
        return Label(-x for x in self)

    def __sub__(self, other):
        return self + (-other)


def wedge(out, s, a, b, c, value):
    pairs = ((a, s-a), (b, s-b), (c, s-c))
    if len({x for pair in pairs for x in pair}) < 6:
        return
    orbits = tuple(map(ordered, pairs))
    for pair in pairs:
        value *= parity(pair)
    add(out, (s, ordered(orbits)), parity(orbits)*value)


def projected(F, G, w):
    """Compute four times the totals from the actual signed five-cubes."""
    c, h, out = Counter(), Counter(), Counter()
    for (kind, roots, marks), v in differential(column(F, G, w)).items():
        if kind == "F":
            h[roots, marks] = v
            continue
        assert kind == "T" and roots[0] < roots[1] and set(roots) <= set(marks)
        a, b = roots
        x, y = ordered(set(marks)-set(roots))
        coeff = v*parity((a, b, x, y))
        c[a, b, x, y] = coeff
        wedge(out, x+y, a, b, x, coeff)
    top, low = boundary(c, lambda t: t)
    assert not top and f_boundary(h) == {k: -v for k, v in low.items()}
    return out


def formula(F, G):
    h = sum(F)
    assert h == sum(G)
    out = Counter()
    for i, j in product(range(3), repeat=2):
        a, b, c = F[i:]+F[:i]
        d, e, f = G[j:]+G[:j]
        wedge(out, a+b, a, d, e, 1)
        wedge(out, d+e, d, a, b, 1)
        wedge(out, a+d, a, h-b-e, h-c-e, -1)
    return out


def restriction(blocks):
    """Expand torus restriction in signed permutation orbits of exponents."""
    out = Counter()
    for (s, pairs), v in blocks.items():
        wedge(out, s-s, *(x-y for x, y in pairs), v)
    return out


def determinants(F, G):
    """Four times (2), expanding both determinants before alternation."""
    out = Counter()
    for i, j in product(permutations(range(3)), repeat=2):
        a, b, c = (F[k] for k in i)
        d, e, f = (G[k] for k in j)
        r, ell, m = a-d, b-c, e-f
        sign = parity(i)*parity(j)
        wedge(out, r-r, r, ell+m, ell-m, sign)  # Phi(R,P,Q)
        wedge(out, r-r, ell, r+m, r-m, sign)  # Phi(P,R,Q)
        wedge(out, r-r, m, ell+r, ell-r, sign)  # Phi(Q,P,R)
    return out


def singleton(S, lam):
    """Reduce SINGLETON (1) by actual simplex boundaries and compare with (2)."""
    def triple(out, a, b, marks, value):
        assert len(set(marks)) == 3
        inside = [u for u in set((a, b)) if u in marks]
        if len(inside) == 2:
            data = ()
        elif inside:
            t, = inside
            other = a+b-t
            data = (t, min(other, sum(marks)-t-other))
        else:
            data = ordered((a, b))
        add(out, (len(inside), data, ordered(marks)), parity(marks)*value)

    def simplex(a, b, marks, value):
        for _, rest, sign in deletions(marks):
            triple(actual, a, b, rest, value*sign)

    mu = sum(S)-lam
    actual, expected = Counter(), Counter()
    for i, (x, U, sx) in enumerate(deletions(S)):
        v, w = lam-x, mu-x
        triple(actual, *U[:2], U, sx)
        triple(actual, v, w, U, sx)
        simplex(v, w, (v,)+U, -sx)
        for j, (y, V, sy) in enumerate(deletions(U)):
            if j >= i:
                simplex(v, lam-y, (v, lam-y)+V, sx*sy)
        for mask in ((0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)):
            marks = tuple(lam-a if flip else a for a, flip in zip(U, mask, strict=True))
            triple(expected, *marks[:2], marks, sx)
    assert actual == expected
    return expected


def check():
    a, b, c, d, e, w = [Label(int(i == j) for i in range(6)) for j in range(6)]
    F, G = (a, b, c), (d, e, a+b+c-d-e)
    blocks = formula(F, G)
    assert blocks and formula(G, F) == blocks
    assert not formula(F, (a, d, b+c-d))
    for i, j in product(permutations(range(3)), repeat=2):
        U, V = tuple(F[k] for k in i), tuple(G[k] for k in j)
        expected = {key: parity(i)*parity(j)*v for key, v in blocks.items()}
        assert formula(U, V) == expected
        assert projected(U, V, w) == {key: 4*v for key, v in expected.items()}
    restricted = restriction(blocks)
    assert restricted and determinants(F, G) == {k: 4*v for k, v in restricted.items()}
    print(f"free labels, {len(blocks)} blocks, all orders, overlap and determinants verified")
    total = Counter()
    for _, S, sign in deletions((a, b, c, d, e)):
        for key, value in singleton(S, w).items():
            add(total, key, sign*value)
    assert not total
    singleton((1, 2, 3, 10), 8)  # double residual root
    singleton((1, 2, 3, 4), 2)   # a mark fixed by the reflection
    print("singleton boundary, five deletions and repeated roots verified")


if __name__ == "__main__":
    check()
