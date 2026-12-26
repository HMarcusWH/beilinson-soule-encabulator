"""Recover odd switch outputs from centred one- and two-slot sums.

    .venv/bin/python -B roadmap/elliptic_moments.py
    .venv/bin/python -B roadmap/elliptic_moments.py --engine

Check the integer identities of QUARTIC-SWITCH.md section 7 on the free
three-row orbit. With --engine also certify the rational ranks independently.
"""
import argparse
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat

import encabulator
from elliptic_switch import Label, canonical, graph


def reflect(q, r):
    return canonical(tuple(tuple(-x for x in row) for row in q), tuple(-x for x in r))


def replace(q, r):
    zero = Label([0]*6)
    d = sum(q[0], zero)-sum(r, zero)
    return canonical(tuple(tuple(x+d if x == y else x for x in row)
                           for row, y in zip(q, r, strict=True)), tuple(x+d for x in r))


def matrices(triple):
    # A coefficient is read positively on the starting flag, negatively
    # at the opposite end of the switch. Include both row permutation signs.
    index = {}
    count = 0
    for e in sorted(triple):
        if e in index:
            continue
        other, s = replace(*e)
        assert replace(*other) == (e, s)
        for end, sign in ((e, 1), (other, -s)):
            rev, t = reflect(*end)
            assert end not in index and rev not in index and end != rev
            index[end] = count, sign
            index[rev] = count, -sign*t
        count += 1
    assert index.keys() == triple.keys() and count == 540
    basis = sorted({q for q, x in triple if q < reflect(q, x)[0][0]})
    assert len(basis) == 40
    T = fmpz_mat(40, 40)
    identity = fmpz_mat(40, 40)
    D, L, C = [], [], []
    for i, q in enumerate(basis):
        identity[i, i] = 1
        flags = list(product(*q))
        for x in flags:
            (v, y), sign = replace(q, x)
            if v not in basis:
                (v, _), t = reflect(v, y)
                sign *= -t
            T[basis.index(v), i] += sign

        def row(choices):
            values = [0]*count
            for x in flags:
                j, weight = index[q, x]
                for k, point in choices:
                    weight *= 3*int(x[k] == point)-1
                values[j] += weight
            return values

        D.append(row([]))
        L.extend(row([(k, a)]) for k in range(3) for a in q[k])
        C.extend(row([(k, a), (l, b)]) for k, l in combinations(range(3), 2)
                 for a, b in product(q[k], q[l]))
    return T, identity, fmpz_mat(D), fmpz_mat(L), fmpz_mat(C)


def run(engine=False):
    T, identity, D, L, C = matrices(graph()[0])
    plus, minus = (T+3*identity)*D, (T-3*identity)*D
    assert ((T-3*identity)*plus).is_zero()
    assert (plus*L.transpose())*L == 54*plus
    assert (minus*C.transpose())*C == 162*minus
    assert (minus*L.transpose()).is_zero() and (plus*C.transpose()).is_zero()
    both = fmpz_mat(L.tolist()+C.tolist())
    maps = D, plus, minus, L, C, both
    ranks = tuple(A.rank() for A in maps)
    assert ranks == (39, 15, 24, 220, 400, 496)
    if engine:
        for A, expected in zip(maps, ranks, strict=True):
            assert encabulator.rank(A.tolist(), A.ncols())["rank"] == expected
    print("odd marking sums: ranks D, plus, minus, L, C, stacked", *ranks)
    return ranks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    run(parser.parse_args().engine)
