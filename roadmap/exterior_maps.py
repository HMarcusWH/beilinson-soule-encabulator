"""Primitive and weight projectors, with finite apartment chain checks.

    .venv/bin/python -B roadmap/exterior_maps.py --engine

The coefficient matrices are exact. Lattices are diagonal in one apartment.
No test here proves that the projected global classes bound.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb, factorial, prod

from flint import fmpz_mat

import encabulator

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def coefficients(rank, weight, m):
    return sum((-1)**(j - 1) * comb(rank, m - j) * j**(weight - 1)
               for j in range(1, m + 1))


def system(n, rank):
    return [[coefficients(rank, w, m) for m in range(1, n+2)] for w in range(1, n+2)]


def projectors(n, engine=False):
    """Output integral multiples with all input and output degrees retained."""
    s = n+1
    copies = [(-1)**(l-1) * comb(n, l) * (factorial(n)//l) for l in range(1, n+1)]
    for t in range(1, n+1):
        assert sum(a * l**t for l, a in enumerate(copies, 1)) == factorial(n) * (t == 1)
    vandermonde = prod(j-i for j in range(1, s+1) for i in range(1, j))
    for rank in (s, n*s):
        rows = system(n, rank)
        c = fmpz_mat(rows)
        assert c.det() == (-1)**(s*(s-1)//2)*vandermonde
        inv = c.inv()
        assert c*inv == fmpz_mat([[int(i == j) for j in range(s)] for i in range(s)])
        if engine:
            proof = encabulator.rank(rows, s)
            assert proof["checked"] and proof["rank"] == s
        if rank == s:
            for w in range(2, n+2):
                row = rows[w-1]
                assert row[-1] == 0
                assert all(row[s-m-1] == (-1)**w * row[m-1] for m in range(1, s))
    return copies, inv


# Lattices pi^a with coordinatewise inclusion. Keep actual lattice chains
# until the final projection, including the vertices lost on reduction.
def add(out, cell, a):
    if len(set(cell)) == len(cell):
        out[cell] += a
        if not out[cell]:
            del out[cell]


def boundary(chain):
    out = Counter()
    for cell, a in chain.items():
        for i in range(len(cell)):
            add(out, cell[:i] + cell[i+1:], (-1)**i * a)
    return out


def check_cell(cell):
    assert all(all(x <= y <= z+1 for x, y, z in zip(u, v, cell[0], strict=True))
               for u, v in zip(cell, cell[1:]))
    assert len(set(cell)) == len(cell)


def prism(chain, top, height):
    out = Counter()
    for cell, a in chain.items():
        previous = (top,) * len(cell)
        for t in range(1, height+1):
            current = tuple(tuple(min(v, b+t) for v, b in zip(row, top, strict=True))
                            for row in cell)
            for i in range(len(cell)):
                add(out, previous[:i+1] + current[i:], (-1)**i * a)
            previous = current
        assert previous == cell
    for cell in out:
        check_cell(cell)
    return out


@lru_cache(maxsize=256)
def simplex(images):
    """Extend from the boundary by the lattice interval contraction."""
    if len(images) == 1:
        return Counter({images: 1})
    rhs = Counter()
    for i in range(len(images)):
        for f, a in simplex(images[:i]+images[i+1:]).items():
            add(rhs, f, (-1)**i * a)
    assert not boundary(rhs)
    top = tuple(map(min, zip(*images, strict=True)))
    height = max(v-b for row in images for v, b in zip(row, top, strict=True))
    out = prism(rhs, top, height)
    assert boundary(out) == rhs
    return out


def reduce_lattices(chain):
    out = Counter()
    for cell, a in chain.items():
        # Homothetic endpoints may occur at opposite ends of a chain.
        # Order the surviving vertices by type, carrying the orientation.
        norm = tuple(tuple(v-min(row) for v in row) for row in cell)
        if len(set(norm)) != len(norm):
            continue
        types = tuple(-sum(row) % len(row) for row in norm)
        assert len(set(types)) == len(types)
        sign = (-1)**sum(x > y for i, x in enumerate(types) for y in types[i+1:])
        add(out, tuple(row for _, row in sorted(zip(types, norm, strict=True))), sign*a)
    return out


def raw_exterior(lattice, copies, size, m, target):
    exponents = lattice*copies + (0,)*(size-copies*len(lattice))
    assert len(exponents) == size and target >= comb(size, m)
    return tuple(map(sum, combinations(exponents, m))) + (0,)*(target-comb(size, m))


def check():
    rows = system(4, 5)
    assert [rows[i][:2] for i in (1, 3)] == [[1, 3], [1, -3]]
    assert [3*x[0]+x[1] for x in (rows[1], rows[3])] == [6, 0]
    # The normalized degrees in source order are s-1,...,0.
    counts = []
    for s, size, copies, m, target in [(5, 5, 1, 1, 10), (5, 5, 1, 2, 10),
                                        (4, 8, 2, 2, 30), (4, 8, 1, 3, 56)]:
        src = tuple((-1,)*j + (0,)*(s-j) for j in reversed(range(s)))
        img = tuple(raw_exterior(x, copies, size, m, target) for x in src)
        chain = simplex(img)
        assert chain and len(chain) <= m**(s-1) * factorial(s) * factorial(s-1)
        reduced = reduce_lattices(chain)
        assert boundary(reduced) == reduce_lattices(boundary(chain))
        counts.append(len(reduced))
    # A nonnested tuple for the bounded-width extension.
    skew = ((-1, 1, 1, 1), (2, 0, 0, 1), (0, 0, 2, 0), (1, 0, -1, 1))
    assert simplex(skew)
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    args = parser.parse_args()
    for d in range(4, 13):
        projectors(d, args.engine)
        print(f"degree={d} source={d+1} padded={d*(d+1)} both_ranks={d+1} engine={args.engine}")
    if args.engine:
        result = encabulator.gap([[1, -3]], [[3], [1]], 2)
        assert result["checked"] and result["gap"] == 0
    print("elliptic=[6,0] reduced_supports=", check())
