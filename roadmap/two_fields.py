"""BS105–106. Run python3 -IB roadmap/two_fields.py [--engine /path/to/RE2].
Check the rectangle span over Q and the five-colour family on the
elliptic curve y^2=x^3+17 at (2,5). Also test an incompatible gluing.
"""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

sf = runpy.run_path(str(Path(__file__).with_name("split_fillings.py")))


def rectangle(a, b, re2=None):
    rows = [(i, j) for i in range(a) for j in range(b)]
    sums = [{(i, j): 1 for j in range(b)} for i in range(a)]
    sums += [{(i, j): 1 for i in range(a)} for j in range(b)]
    moves = [{(0, 0): 1, (i, j): 1, (i, 0): -1, (0, j): -1}
             for i in range(1, a) for j in range(1, b)]
    result = []
    for cols in (sums, sums + moves):
        deficit = len(rows)-len(cols)+len(list(sf["cycles"](range(len(cols)), cols)))
        if re2:
            stats = re2["coverage"](rows, cols, {r: {} for r in rows})
            assert stats["missing"] == deficit
            y = re2["_solve"](cols, {(0, 0): 1})
            if deficit:
                assert y is None
            else:
                assert sf["combine"](cols, y) == {(0, 0): 1}
        result.append(deficit)
    assert result == [(a-1)*(b-1), 0]
    return tuple(result)


def gluing(rank):
    assert rank >= 10 and rank % 10 == 0
    x, y = 2, 5
    assert y*y == x**3+17
    left, right = [x]+[1]*(rank-1), [y]+[1]*(rank-1)
    # E_{l,l+1} entries are the only nontrivial conditions on a diagonal glue.
    total = 0
    for missing in range(5):
        h = [Q(1)]*rank
        for offset in range(1, rank):
            l = (missing+offset) % rank
            m = (l+1) % rank
            if l % 5 != missing:
                h[m] = h[l]*right[l]/left[l]
        for l in range(rank):
            m = (l+1) % rank
            if l % 5 != missing:
                assert left[l]*h[m] == h[l]*right[l]
                total += 1
        assert all(h)
        # Reinstating every missing edge would force prod(left) = prod(right).
        assert any(left[l]*h[(l+1) % rank] != h[l]*right[l]
                   for l in range(missing, rank, 5))
    return total


def loop(weights):
    """Trace a closed alternating path, multiplying sparse row vectors."""
    r = len(weights)
    tr = 0
    for start in range(r):
        row = {start: 1}
        for j in range(r):
            new = row.copy()
            for u, c in row.items():
                if u % 5 == j % 5:
                    sf["axpy"](new, {(u+1) % r: weights[u]}, (-1)**j*c)
            row = new
        tr += row.get(start, 0)
    return tr


def check(re2=None):
    spans = [rectangle(a, b, re2) for a, b in ((3, 2), (5, 7), (9, 8))]
    incidence = []
    for r in (10, 20, 50):
        assert gluing(r) == 4*r
        for t in (2, 5):
            assert loop([t]+[1]*(r-1)) == r+(r//5)*(-1)**(r//2)*t
        incidence.append(4*r)
    return spans, incidence


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine")
    args = parser.parse_args()
    print(json.dumps(check(sf["engine"](args.engine) if args.engine else None)))
