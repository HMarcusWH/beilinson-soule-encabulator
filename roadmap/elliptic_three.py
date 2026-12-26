"""Formal generation test on translates of E[3]. No concurrence assumption.

    .venv/bin/python -B roadmap/elliptic_three.py
    .venv/bin/python -B roadmap/elliptic_three.py --engine

Use the full disjoint-row superset, with all possible sums, since one
cannot divide by three inside E[3]. On quadruple columns, T^2-9 detects
the whole image of deletion. See QUARTIC-FOUR.md.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

import encabulator
from elliptic_quartic import disjoint, matrix, omit, ordered, sign

POINTS = range(9)


def add(x, y):
    return 3*((x//3+y//3) % 3) + (x+y) % 3


def neg(x):
    return 3*((-(x//3)) % 3) + (-x) % 3


def total(row):
    x, y, z = row
    return add(x, add(y, z))


@lru_cache(None)
def canonical(rows):
    choices = set()
    for t, e in product(POINTS, (1, -1)):
        q = tuple(ordered(add(t, x if e == 1 else neg(x)) for x in row) for row in rows)
        choices.add((ordered(q), e*sign(q)))
    key, s = min(choices)
    return key, 0 if (key, -s) in choices else s


def representatives(n):
    rows = list(combinations_with_replacement(POINTS, 3))
    out = set()
    for m in POINTS:
        same = [row for row in rows if total(row) == m]
        for q in combinations(same, n):
            if disjoint(q):
                key, s = canonical(q)
                if s:
                    out.add(key)
    return ordered(out)


def replacements(q):
    for slots in product(range(3), repeat=3):
        points = tuple(f[i] for f, i in zip(q, slots, strict=True))
        delta = add(total(q[0]), neg(total(points)))
        r = tuple(ordered(omit(f, i)+(add(f[i], delta),)) for f, i in zip(q, slots, strict=True))
        assert disjoint(r) and len(set(map(total, r))) == 1
        yield r


def run(engine=False):
    triples = representatives(3)
    quads = representatives(4)
    T, D = [], []
    for q in triples:
        col = Counter()
        for r in replacements(q):
            key, s = canonical(r)
            col[key] += s
        T.append(col)
    for q in quads:
        col = Counter()
        for i in range(4):
            key, s = canonical(omit(q, i))
            col[key] += s*(-1)**i
        D.append(col)
    op = matrix(T, triples)
    d = matrix(D, triples)
    J = (op**2)*d-9*d
    assert (op*J-27*J).is_zero()
    assert (len(triples), len(quads), d.rank(), J.rank()) == (68, 24, 20, 20)
    if engine:
        for a in (d, J):
            assert encabulator.rank(a.tolist(), a.ncols())["rank"] == 20
    print("E[3] formal", len(triples), len(quads), d.rank(), J.rank())
    return d.rank(), J.rank()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    run(parser.parse_args().engine)
