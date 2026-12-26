"""Replay the comparison loop of FINITE-LIFT.md over formal linear forms.

    .venv/bin/python -B roadmap/elliptic_lift.py
    .venv/bin/python -B roadmap/elliptic_lift.py --engine

Check both orders, each marked choice, and every sigma factor modulo sign.
The engine option additionally certifies the two rational matrix ranks.
"""
import argparse
from collections import Counter

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat

import encabulator
from elliptic_switch import Label

T, U, V, A, B = (Label(int(i == j) for j in range(5)) for i in range(5))
ZERO = T-T


def residual(left, right):
    """Unordered pair of divisors up to translation and odd inversion."""
    def orbit(x, y):
        return min(tuple(sorted(tuple(sorted(p-q for p in row)) for row in (x, y)))
                   for q in (*x, *y))

    forward = orbit(left, right)
    reverse = orbit(tuple(-x for x in left), tuple(-x for x in right))
    return min(forward, reverse), (forward < reverse)-(forward > reverse)


def tensor(out, weight, vector, argument):
    assert argument != ZERO
    for i, c in enumerate(vector):
        if c:
            out[i, min(argument, -argument)] += weight*c


def omega(out, weight, poles, pair, mark):
    """Sigma expansion of each difference, normalized at the first pole."""
    p, q = poles
    for z in pair:
        assert z != mark
        for sign, args in [(1, (q-p, z-mark, z+mark-p-q)),
                           (-1, (z-p, z-q, mark-p, mark-q))]:
            for arg in args:
                tensor(out, weight*sign, z-mark, arg)


def rectangle(t, a, b, c, d):
    assert a+b+c+d == t+t+t
    n, om = Counter(), Counter()
    for x, i, r in [(a, c, 1), (c, a, -1)]:
        for y, j, s in [(b, d, 1), (d, b, -1)]:
            left, right = (ZERO, x), (t, t-y)
            assert len(set((*left, *right, i, t-j))) == 6
            assert sum(left, ZERO) != sum(right, ZERO)
            key, sign = residual(left, right)
            n[key] += r*s*sign
            omega(om, r*s, left, right, t-j)
            omega(om, r*s, right, left, i)
    return n, om


def comparison(t, u):
    for p, q, weight in [(t, u, 1), (u, t, -1)]:
        x, y, z = A, B, p-q
        d = p+p+p-x-y-z
        for _ in range(3):
            yield weight, rectangle(p, x, y, z, d)
            x, y, z = y, z, x


def matrix(columns):
    return [[c[k] for c in columns] for k in sorted(set().union(*columns))
            if any(c[k] for c in columns)]


def run(engine=False):
    loop = [(T, U), (U, V), (V, T)]
    cols = [item for p, q in loop for item in comparison(p, q)]
    coeff = [s for s, _ in cols]
    assert len(coeff) == 18

    def total(j):
        values = Counter()
        for s, pair in cols:
            for k, v in pair[j].items():
                values[k] += s*v
        return values

    assert total(0) == Counter()
    rows = matrix([pair[0] for _, pair in cols])
    assert all(sum(a*b for a, b in zip(row, coeff, strict=True)) == 0 for row in rows)
    # Dropping any one rectangle must spoil residual closure.
    assert all(any(col) for col in zip(*rows, strict=True))
    target, ratio = Counter(), Counter()
    for x, w in [(A, 12), (B, -12)]:
        for p, q in loop:
            for arg, s in [(x, 1), (p+q-x, 1), (p-x, -1), (q-x, -1)]:
                tensor(target, w*s, p-q, arg)
        for arg, s in [(T+U-x, 1), (V-x, 1), (T+V-x, -1), (U-x, -1)]:
            tensor(ratio, w*s, T, arg)
    # Coefficients are twice the triangle weights, and Phi = Omega / 6.
    assert total(1) == target
    assert Counter({k: v for k, v in total(1).items() if k[0] not in (1, 2)}) == ratio
    assert sum(bool(v) for v in ratio.values()) == 8
    extended = rows + matrix([pair[1] for _, pair in cols])
    ranks = tuple(fmpz_mat(m).rank() for m in (rows, extended))
    if engine:
        assert tuple(encabulator.rank(m, len(cols))["rank"]
                     for m in (rows, extended)) == ranks
    print("rectangle columns", len(cols), "ranks before/after sigma rows", ranks)
    return ranks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    run(parser.parse_args().engine)
