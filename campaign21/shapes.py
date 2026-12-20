"""Incidence shapes of exceptional six-word cycles, several short columns."""
from itertools import permutations, product, combinations
from collections import Counter
import subprocess, tempfile, os, sys, json
from pathlib import Path
N = range(6)


def count(L):
    return tuple((sum((bool(m >> i & 1 and m % (1 << i)) for m in L)) for i in range(1, 6)))


def weight(L, s):
    t = count(L)[:5 - s]
    return (min(t, default=0) >= 2, t, L)


def orbits(s, raw):
    mappings = [[sum((1 << j for j in N if v >> p[j] & 1)) for v in range(64)] for p in permutations(N) if all(((p[j] < 6 - s) == (j < 6 - s) for j in N))]
    K = {tuple(map(int, l.split())) for l in raw.splitlines()}
    for t in sorted(K):
        if t not in K:
            continue
        C = {tuple(sorted((q[i] for i in t))) for q in mappings}
        assert C <= K
        K -= C
        yield max(C, key=lambda l: weight(l, s))
    assert not K


def masks(L):
    return [[j for j, b in enumerate(L) if b >> i & 1] for i in N]


def parity(L):
    # All odd-support subsets of a 3-column have size 1 or 3.
    a = {0}
    for V in masks(L):
        b = sum((1 << i for i in V))
        B = [b] + ([1 << i for i in V] if len(V) == 3 else [])
        if any((u in a for u in B)):
            return True
        a.update({u ^ v for u in B for v in a})
    return False


def catalog():
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / 'enumerate'
        subprocess.run(['c++', '-O3', '-std=c++17', Path(__file__).with_suffix('.cpp'), '-o', path], check=True)
        for s in range(2, 7):
            r = subprocess.run([path, str(s)], capture_output=True, check=True)
            L = sorted(orbits(s, r.stdout))
            yield (s, list(map(int, r.stderr.split())), L)
