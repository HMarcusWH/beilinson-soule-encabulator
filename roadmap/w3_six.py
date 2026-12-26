"""Check the signs in SIX §§4–5 and the one-pair moment, using free labels.

    python3 -IB roadmap/w3_six.py

The formal labels are independent generators of a free abelian group. The
calculation checks integral identities before any identification of labels.
It does not check the geometric argument or vanishing in configuration homology.
"""
from collections import Counter
from typing import NamedTuple


class Label(NamedTuple):
    coords: tuple

    def __add__(self, other):
        return Label(tuple(x+y for x, y in zip(self.coords, other.coords, strict=True)))

    def __neg__(self):
        return Label(tuple(-x for x in self.coords))

    def __sub__(self, other):
        return self + (-other)


a, b, c, d, e = (Label(tuple(int(i == j) for j in range(5))) for i in range(5))
zero = a-a


def odd_sum(terms):
    out = Counter()
    for sign, value in terms:
        if value > zero:
            out[value] += sign
        if value < zero:
            out[-value] -= sign
    return {k: v for k, v in out.items() if v}


def cyclic(xs):
    return zip(xs, xs[1:]+xs[:1])


def moment(parts, pair_sums):
    terms = []
    for left, right in cyclic(parts):
        terms.extend((1, y-x) for x in left for y in right)
        if pair_sums:
            terms.append((1, sum(left, zero)-sum(right, zero)))
    return odd_sum(terms)


def check_moment():
    # The five faces after normalization. Each W expands to three terms.
    faces = [(a, c), (b, d), (b-a, e-a), (b+c-a-d, e-a-d), (c-d, e-d)]
    terms = []
    for i, (x, y) in enumerate(faces):
        terms.extend(((-1)**i, value) for value in (x, -y, y-x))
    pairs = ((a, d), (b, c), (zero, e))
    triples = ((a, d, b+c), (b, c, a+d), (e,))
    assert odd_sum(terms) == moment(pairs, True) == moment(triples, False)
    assert odd_sum(terms)
    # Opposite involution on two equal-sum pairs cancels the lower symbols.
    assert not moment(((a, c-a), (b, c-b)), False)


def check_exchange():
    # Each primitive operation on a coordinate is reflection in a pair sum
    # from the opposite triple. Constant h has opposite signs on the two sides.
    row = [a, b, c, d]
    def reflect(i, *sources):
        assert len(set(sources)) == len(sources) in (1, 2)
        assert all((i < 2) != (j < 2) for j in sources)
        row[i] = (e if i < 2 else -e) + sum((row[j] for j in sources), zero) - row[i]

    def shear(i, j, sign=1):
        if (i < 2) == (j < 2):
            k = 2 if i < 2 else 0
            shear(k, j, sign)
            shear(i, k)
            shear(k, j, -sign)
            shear(i, k, -1)
        else:
            k = j ^ 1
            if sign == 1:
                reflect(i, k)
                reflect(i, j, k)
            else:
                reflect(i, j, k)
                reflect(i, k)

    def complement(i):
        reflect(i, 2)
        shear(i, 2, -1)

    def shift(i):
        j = i ^ 1
        complement(j)
        shear(i, j)
        complement(j)
        shear(i, j)

    shear(0, 1)
    assert row == [a+b, b, c, d]
    shift(1)
    complement(1)
    assert row == [a+b, -b, c, d]
    shear(1, 0)
    shear(0, 1, -1)
    assert row == [b, a, c, d]


if __name__ == "__main__":
    check_moment()
    check_exchange()
    print("OK: six-term exchange and odd moment")
