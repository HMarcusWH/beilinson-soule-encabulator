"""Check colour projection and inversion in FLAG-OVERLAPS.md.

    python3 -IB roadmap/terminal_colours.py --engine ../Riemann-Encabulator-2

Count prefix choices before collecting determinant rows. Check every Boolean
coefficient, the empty-support case and the primitive multipliers.
"""
import argparse
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_loops import apply, load_engine, rank
from short_apex import prefixes

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def supports(m):
    return [frozenset(s) for k in range(m+1) for s in combinations(range(m), k)]


def incidence(m):
    sets = supports(m)
    sums = [{i: 1 for i, t in enumerate(sets) if t >= s} for s in sets]
    inv = [{i: (-1)**(len(t)-len(s)) for i, t in enumerate(sets) if t >= s} for s in sets]
    return sets, sums, inv


def check(m, r, engine=None):
    assert r >= m >= 3
    sets, sums, inv = incidence(m)
    span = engine.rank if engine else rank
    assert span(sums) == len(sets)
    for i, col in enumerate(inv):
        assert apply(sums, col) == {i: 1}
        assert sum(col.values()) == int(i == len(sets)-1)
    # Lossless recovery from projection differences: all but full support.
    differences = [{j: -1 for j in sums[0] if j not in s} for s in sums[1:]]
    assert span(differences) == len(sets)-1
    assert span(differences+[{len(sets)-1: 1}]) == len(sets)
    counts = Counter()
    for p in prefixes(r+1, m):
        mask = frozenset(i for i, k in enumerate(p) if k)
        counts[mask] += 1
        if max(p) == r+1:
            assert len(mask) == 1
    for i, s in enumerate(sets):
        assert counts[s] == (comb(r, len(s)-1) if s else 0)
        # Subtract one prescribed column at each colour of s.
        projected = {tuple(t-int(j in s) for j, t in enumerate(p))
                     for p in prefixes(r+1, m) if all(p[j] > 0 for j in s)}
        assert projected == set(prefixes(r+1-len(s), m))
        assert sum(counts[sets[j]] for j in sums[i]) == len(projected) == comb(r+m-len(s), m-1)
    positive = counts[sets[-1]]
    short = sum(counts.values())-m
    return short, short-positive, positive


def weights(q, n):
    m = n+1
    assert n >= 2*q >= 4
    a = m-2**(q-1)
    b = comb(m, 2)-m*2**(q-1)+3**(q-1)
    if a == 0:
        assert m % 4 == 0 and b == 3**(q-1)-m*(m+1)//2 and b % 2 == 1
    return a, b


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    path = parser.parse_args().engine
    engine = load_engine(path) if path else None
    for m, r in [(5, 5), (5, 10), (6, 6), (7, 7)]:
        print((m, r), "short, missing, positive", check(m, r, engine))
    assert weights(5, 15) == (0, -55)
    for q in range(5, 81):
        weights(q, 2**(q-1)-1)
