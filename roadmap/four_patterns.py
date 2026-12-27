"""Classify four-direction nerves from FOUR-PATTERNS.md.

    python3 -IB roadmap/four_patterns.py --full --engine ../Riemann-Encabulator-2

The full run builds the included C++17 Hermite enumeration in a temporary
directory. The quick mode rechecks the nine nonzero patterns and their signs.
"""
import argparse
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from translated_boxes import apply, canonical, combine, load_engine, nerve_matrices, rank

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


# Nonzero representatives. Last coordinate zero, one representative per sign.
SPECIAL = {
    23: "003 03-1 032 3-1-1 3-12 321 324",
    25: "003 03-1 032 3-11 320 323",
    26: "003 03-1 032 30-1 302 331 334",
    27: "003 03-1 032 300 303 33-1 332",
    35: "003 030 033 3-11 321 324",
    36: "003 030 033 300 303 330 333",
    412: "01-3 022 03-1 044 3-10 312 32-1 334 341",
    413: "01-3 022 03-1 044 3-11 313 320 342",
    414: "01-3 022 03-1 044 301 323 330",
}


def decode(line):
    out = []
    for token in line.split():
        v = []
        sign = 1
        for a in token:
            if a == "-":
                sign = -1
            else:
                v.append(sign*int(a))
                sign = 1
        assert len(v) == 3
        out.append(tuple(v)+(0,))
    return tuple(out)


def enumerate_patterns():
    cpp = Path(__file__).with_suffix(".cpp")
    with tempfile.TemporaryDirectory() as dest:
        exe = Path(dest)/"patterns"
        subprocess.run(["g++", "-std=c++17", "-O3", str(cpp), "-o", str(exe)], check=True)
        rows = subprocess.check_output([str(exe)], text=True).splitlines()
    total, passed, distinct = map(int, rows[0].split())
    assert total == sum(a*a*c*(160//(a*c)) for a in range(1, 161)
                        for c in range(1, 160//a+1))
    assert (total, passed, distinct, len(rows)-1) == (2727626, 2383074, 43789, 2088)
    prev, orbit_count = None, 0
    for row in rows[1:]:
        n, *v = map(int, row.split())
        assert len(v) == 3*n
        pattern = tuple(tuple(v[i:i+3])+(0,) for i in range(0, 3*n, 3))
        assert prev is None or pattern > prev
        prev = pattern
        orbit = set()
        for perm in permutations(range(4)):
            def image(t):
                x = tuple(t[j]-t[perm[3]] for j in perm)
                return max(x, tuple(-a for a in x))
            orbit.add(tuple(sorted(image(x) for x in pattern)))
        assert min(orbit) == pattern
        orbit_count += len(orbit)
        yield pattern
    assert orbit_count == distinct


def translations(pattern):
    steps = {(i,)*4 for i in range(-2, 3)}
    for v in pattern:
        a, b, c, d = sorted(v)
        assert v[-1] == 0 and d-a <= 4 and d+c-b-a > 2
        for t in range(-2-a, 3-d):
            for sign in (-1, 1):
                steps.add(tuple(sign*(x+t) for x in v))
    return steps


def involution(f):
    v = [x[::-1] for x in f]
    inversions = sum(x > y for i, x in enumerate(v) for y in v[i+1:])
    label, sign = canonical(v)
    assert sign
    return {label: sign*(-1)**inversions}


def gap(d2, d3, engine):
    wanted = len(d2)-rank(d2.values())
    got = rank(d3.values())
    assert all(not apply(d2, c) for c in d3.values())
    if engine and d2:
        # A zero column also covers the case with no tetrahedra.
        result = engine.coverage(sorted(d2), list(d3.values()) or [{}], d2)
        assert [result[k] for k in ("wanted", "covered", "missing")] == [wanted, got, wanted-got]
    return wanted-got


def odd_gap(d2, d3, engine):
    swap = {f: involution(f) for f in d2}
    for f, column in swap.items():
        assert apply(swap, column) == {f: 1}
        assert apply(d2, column) == apply({e: involution(e) for e in d2[f]}, d2[f])
    for f, column in d3.items():
        assert apply(swap, column) == apply(d3, involution(f))
    rows = {f: combine(c, combine({f: 1}, swap[f], 1), 1) for f, c in d2.items()}
    cols = {f: combine(c, apply(swap, c), -1) for f, c in d3.items()}
    return gap(rows, cols, engine)


def repeated(engine=None):
    """Three distinct marks of multiplicities 2,1,1. See §7."""
    widths = (4, 2, 2)
    box = list(product(*(range(-d, d+1) for d in widths)))
    patterns = {frozenset((2*t, t, t) for t in range(-2, 3))}
    for a in range(1, 41):
        for c in range(1, 40//a+1):
            for b in range(a):
                # Project (x,y,z) to (x-2z,y-z) and test HNF membership.
                steps = frozenset((x, y, z) for x, y, z in box
                                  if (y-z) % c == 0 and
                                  (x-2*z-b*((y-z)//c)) % a == 0)
                if not any(sum(map(abs, v)) == 1 for v in steps):
                    patterns.add(steps)
    assert len(patterns) == 387
    for steps in patterns:
        _, d2, d3 = nerve_matrices(steps, widths)
        assert not gap(d2, d3, engine)
    return len(patterns)


def check(full=False, engine=None):
    marked = {i: decode(s) for i, s in SPECIAL.items()}
    patterns = enumerate(enumerate_patterns()) if full else marked.items()
    counts = Counter({0: 0})
    seen, symmetric, two_flexes, linked = set(), [], [], []
    for i, pattern in patterns:
        steps = translations(pattern)
        _, d2, d3 = nerve_matrices(steps)
        n = gap(d2, d3, engine)
        counts[n] += 1
        if not n:
            continue
        assert pattern == marked[i]
        seen.add(i)
        if (0, 0, 3, 0) in pattern:
            if any(v in pattern for v in [(3, 0, 0, 0), (0, 3, 0, 0), (3, 3, 3, 0)]):
                two_flexes.append(i)
            else:
                assert (0, 3, -1, 0) in pattern
                linked.append(i)
            continue
        assert (0, 2, 2, 0) in pattern
        if {v[::-1] for v in steps} == steps:
            symmetric.append(i)
            assert odd_gap(d2, d3, engine) == 0
    assert two_flexes == [27, 35, 36] and linked == [23, 25, 26]
    assert seen == set(marked) and symmetric == [412, 414]
    assert counts == {0: 2079 if full else 0, 1: 7, 2: 2}
    return counts[0], counts[1], counts[2], symmetric


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(check(args.full, tool))
    if args.full:
        print(repeated(tool))
