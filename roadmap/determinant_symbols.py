"""Replay the two signed moves and a complete exterior-row test.

    python3 -IB roadmap/determinant_symbols.py --engine ../Riemann-Encabulator-2

Use t_i = x - 2**i on y^2=x^3+17 over Qbar. At each zero the
residue of another t_j is the same on both sheets. No assumption
about the image of stable group homology enters this finite test.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_loops import apply, load_engine, rank

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def budget(n, g):
    m, r = n+1, n+2
    b = max(1, 2*g-1)+2+m*(2*m+1)
    upper = b+r*(2*r+1)
    twist = (r-1)*upper+2*g+2
    return b, upper, twist, r*twist+r-1


def signed(row):
    """Projective normalization and simultaneous orientation on both sheets."""
    root, entries = row
    if len(set(entries)) < len(entries):
        return None, 0
    assert all(entries)
    reps = {}
    for pivot in entries:
        normalized = tuple(Fraction(x, pivot) for x in entries)
        inv = sum(x > y for j, x in enumerate(normalized) for y in normalized[j+1:])
        key = tuple(sorted(normalized))
        sign = (-1)**inv
        if reps.setdefault(key, sign) != sign:
            return None, 0
    least = min(reps)
    return (root, least), reps[least]


def remove(xs, j):
    return xs[:j]+xs[j+1:]


def collect(terms):
    out = Counter()
    for raw, coeff in terms:
        row, sign = signed(raw)
        if sign:
            out[row] += sign*coeff
    return {i: x for i, x in out.items() if x}


def delete(row):
    p, xs = row
    return collect(((p, remove(xs, j)), (-1)**j) for j in range(len(xs)))


def evaluate(roots):
    return collect(((p, tuple(p-a for a in remove(roots, j))), (-1)**j)
                   for j, p in enumerate(roots))


def check_one(m, engine):
    roots = tuple(2**i for i in range(m+2))
    assert all(x**3+17 for x in roots)
    higher = evaluate(roots)
    assert len(higher) == m+2
    columns = {("D", j): {i: a*v for i, v in delete(row).items()}
               for j, (row, a) in enumerate(higher.items())}
    for j in range(len(roots)):
        columns["R", j] = {i: (-1)**j*v for i, v in evaluate(remove(roots, j)).items()}
    assert all(len(c) == m+1 for c in columns.values())
    assert not apply(columns, dict.fromkeys(columns, 1))  # delta R + R boundary
    rows = sorted(set().union(*columns.values()))
    lower = {i: delete(i) for i in rows}
    assert all(not apply(lower, c) for (kind, _), c in columns.items() if kind == "D")
    assert len(rows) == (m+2)*(m+1)
    assert rank(columns.values()) == len(columns)-1
    # Hold one evaluation back. The remaining columns have a unique
    # solution, the negative sum. Further omitting a different evaluation
    # changes no inside row of that sum, but prevents a full solution.
    target = columns.pop(("R", 0))
    assert apply(columns, dict.fromkeys(columns, -1)) == target
    assert rank(columns.values()) == len(columns)
    outside = set(rows)-target.keys()
    assert len(outside) == (m+1)**2
    for positive in (True, False):
        if not positive:
            columns.pop(("R", 1))
            wrong = apply(columns, dict.fromkeys(columns, -1))
            assert {i: x for i, x in wrong.items() if i in target} == target
            assert len(outside & wrong.keys()) == m+1
        cols = list(columns.values())
        exterior = [{i: x for i, x in c.items() if i in outside} for c in cols]
        assert rank(cols+[target])-rank(cols) == int(not positive)
        assert rank(cols)-rank(exterior) == int(positive)
        if engine:
            # There is no following equation imposed on a raw row here.
            # Use relative image rank, not a claim that the whole row
            # space is covered. Target membership was checked separately.
            res = engine.coverage(sorted(target), cols, {i: {} for i in rows})
            assert res["covered"] == int(positive) and res["outside"] == len(outside)
    return len(rows), len(target), len(outside), len(columns)+1


def mixed_wedge():
    # Coordinates are exponents of (2,1),(3,1),(1,2),(1,3).
    # Common scaling is simultaneous translation in these four coordinates.
    def wedge(xs):
        a = [[x-y for x, y in zip(v, xs[0])] for v in xs[1:]]
        if not a:
            return 1
        def determinant(mat):
            if not mat:
                return 1
            return sum((-1)**j*entry*determinant([remove(row, j) for row in mat[1:]])
                       for j, entry in enumerate(mat[0]))
        return determinant(a)

    syndrome = Counter()
    total = 0
    for p in permutations(range(4)):
        sign = (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        seq = tuple(tuple(int(a in p[:j]) for a in range(4)) for j in range(5))
        total += sign*wedge(seq)
        for j in range(5):
            face = remove(seq, j)
            key = tuple(tuple(x-y for x, y in zip(v, face[0])) for v in face)
            syndrome[key] += (-1)**j*sign
        six = seq+((3, -1, 4, 2),)
        assert sum((-1)**j*wedge(remove(six, j)) for j in range(6)) == 0
    assert not any(syndrome.values()) and total == 24


def check(root=None):
    engine = load_engine(root) if root else None
    assert signed((1, (1, -1, 2, -2, 3, -3))) == (None, 0)
    row, sign = signed((1, (2, 3, 5)))
    assert signed((1, (-6, -4, -10))) == (row, -sign)
    mixed_wedge()
    results = [check_one(m, engine) for m in range(5, 10)]
    assert results[-1] == (110, 10, 100, 21)
    return budget(4, 1), results[0]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    print("elliptic_bounds rows_inside_outside_moves", *check(parser.parse_args().engine))
