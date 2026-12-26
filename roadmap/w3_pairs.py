"""Finite tests of the two-pair calculation in TWO-PAIRS.md.

    .venv/bin/python -B roadmap/w3_pairs.py

Use free vector spaces on triples of poles, retaining the quadratics as
complementary pairs in the target. Check the cocycle modulo the actual
four-label relations and compare with the kernel of the formal boundary.
"""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from flint import fmpz_mat

from w3_unit import Basis, Group, axpy


def combine(*terms):
    out = {}
    for c, term in terms:
        axpy(out, term, c)
    return out


def column(*entries):
    return combine(*((c, {a: 1}) for a, c in entries))


def verify(group, D):
    A, zero = group.elements(), group.zero()
    add, sub = group.add, group.sub

    def sigma(a):
        return sub(D, a)

    def z(a, b, c):
        return sub(add(a, b, c), D)

    def triple(a, b, c):
        return tuple(sorted((a, b, c)))

    def F(a, b, c):
        if z(a, b, c) in (a, b, c):
            return {}
        return {triple(a, b, c): 1}

    rels = Basis()
    for p, q, r, n in product(A, repeat=4):
        rels.insert((p, q, r, n), combine(
            (1, F(p, q, r)), (-1, F(n, q, r)), (1, F(n, sigma(p), z(p, q, r)))))

    @lru_cache(None)
    def beta(a, b):
        return F(a, b, sigma(add(a, b)))

    for a, b in product(A, repeat=2):
        assert beta(a, b) == beta(b, a)
        assert not beta(a, zero) and not beta(a, sigma(a))
    for a, b, c in product(A, repeat=3):
        difference = combine((1, beta(a, b)), (1, beta(add(a, b), c)),
                             (-1, beta(b, c)), (-1, beta(a, add(b, c))))
        assert rels.solve(difference) is not None
        costs = combine((1, beta(a, b)), (1, beta(add(a, b), c)),
                        (-1, beta(z(a, b, c), D)), (-1, F(a, b, c)))
        assert rels.solve(costs) is not None

    # Compare directly with the boundary. The last coordinate of J records
    # the total coefficient, which is also the sum of this boundary.
    quadratics = [column((a, 1), (sigma(a), 1), (D, -1)) for a in A if a <= sigma(a)]
    triples = [t for t in combinations_with_replacement(A, 3) if F(*t)]
    cubics = [column((a, 1), (b, 1), (c, 1), (z(a, b, c), -1), (D, -1))
              for a, b, c in triples]

    def rank(cols):
        return fmpz_mat([[v.get(a, 0) for v in cols] for a in A]).rank()

    for rel, _ in rels.pivots.values():
        image = combine(*((v, cubics[triples.index(t)]) for t, v in rel.items()))
        # Test in a separate basis on the label space.
        target = Basis()
        for i, d in enumerate(quadratics):
            target.insert(i, d)
        assert target.solve(image) is not None
    assert len(triples) - len(rels.pivots) == rank(quadratics+cubics) - rank(quadratics)


if __name__ == "__main__":
    for mods in ([2], [3], [4], [2, 2], [5], [6], [7], [2, 2, 2]):
        group = Group(mods)
        for D in group.elements():
            verify(group, D)
    print("OK: two-pair relations, symmetric cocycle and boundary kernel")
