"""A bounded correction for oriented cubic symbols, in the notation of CUBE.md.

    .venv/bin/python -B roadmap/w3_cube.py
    .venv/bin/python -B roadmap/w3_cube.py --generate /tmp/w3-cube

The first command rebuilds both inputs and replays the identity in the free
tensor. The second runs the Encabulator solver and checks the new result.
Labels passed to correct() must be hashable and support +, unary - and binary -.
The identity label is supplied explicitly. Repeated occurrences are retained.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
import json
from pathlib import Path

import encabulator

STORED = Path(__file__).resolve().parent / "evidence" / "w3-cube"
BITS = list(product((0, 1), repeat=3))


def columns():
    sums = defaultdict(list)
    for i, j in combinations_with_replacement(range(8), 2):
        sums[tuple(x+y for x, y in zip(BITS[i], BITS[j]))].append((i, j))
    return [(x, y) for group in sums.values() for x in group for y in group if x != y]


def tensor(x, y):
    out = Counter()
    for a in x:
        for i in y:
            out[i, a] += 1
        for i in x:
            out[i, a] -= 1
    return out


def inputs():
    cols = [tensor(x, y) for x, y in columns()]
    rows = [[col[i, j] for col in cols] for i, j in product(range(8), repeat=2)]
    rhs = [0]*64
    for base, sign in ((4, 1), (0, -1)):
        for mask, w in enumerate((1, -1, -1, 1)):
            rhs[8*(base+mask)+base] += sign*w
    return rows, rhs


def load_cube(folder=STORED, generate=False):
    folder = Path(folder)
    rows, rhs = inputs()
    matrix = encabulator.sparse(rows, len(columns()))[0] + b"\n"
    vec = dict(format="encabulator/sparse-vector-v1", length=len(rhs),
               entries=[[i, str(v)] for i, v in enumerate(rhs) if v])
    target = (json.dumps(vec, separators=(",", ":")) + "\n").encode()
    A, b, sol = (folder / f for f in ("matrix.json", "target.json", "solve.json"))
    if generate:
        folder.mkdir(parents=True, exist_ok=True)
        A.write_bytes(matrix)
        b.write_bytes(target)
        print(encabulator.run("solve", A, b, "--out", sol))
        print(encabulator.check(sol, A, b))
    assert A.read_bytes() == matrix and b.read_bytes() == target
    data = json.loads(sol.read_text())
    weights = [(i, Q(v)) for i, v in data["certificate"]["solution"]]
    assert all(0 <= i < len(columns()) for i, _ in weights)
    assert [sum(row[i]*v for i, v in weights) for row in rows] == rhs
    return [(columns()[i], w) for i, w in weights]


def clean(rows):
    return {i: x for i, x in rows.items() if x}


def correct(P, O, z, zero, cube):
    """Return quadratic columns to subtract and the surviving odd moment.

    Each key (X,Y) means the quadratic with pole pair X and one pair Y.
    The second output m represents the local remainder m tensor e_zero.
    """
    assert len(P) == len(O) == 3 and sum(P, zero) == sum(O, zero)
    edges, m, expected = Counter(), Counter(), Counter()

    def emit(X, Y, weight):
        assert X[0] + X[1] == Y[0] + Y[1]
        if X != Y and X != Y[::-1]:
            edges[X, Y] += weight

    def defect(a, b, c, weight):
        labels = (zero, c, b, b+c, a, a+c, a+b, a+b+c)
        for ((i, j), (k, l)), w in cube:
            emit((labels[i], labels[j]), (labels[k], labels[l]), weight*w)

    # Sum f_a(t_i) by merging triples in each of the two fibres.
    for a, sign in [(u, 1) for u in P] + [(z, -1)]:
        for fibre, weight in ((O, sign), (P, -sign)):
            b, c, d = (u-a for u in fibre)
            defect(a, b, c, -weight)
            defect(a, b+c, d, -weight)
            for u in fibre:
                expected[u, a] += weight
                t = u-a
                emit((zero, zero), (t, -t), Q(weight, 4))
                m[t] += Q(weight, 2)
                m[-t] -= Q(weight, 2)
    # Independent multiplication in the actual group, after collisions.
    for (X, Y), weight in clean(edges).items():
        for key, n in tensor(X, Y).items():
            expected[key] -= n*weight
    for i, n in m.items():
        expected[i, zero] -= n
    assert not clean(expected)
    return clean(edges), clean(m)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", type=Path)
    folder = parser.parse_args().generate
    cube = load_cube(folder or STORED, bool(folder))
    assert len(cube) == 12
    # Includes multiplicities and zero labels.
    for a, b, c, d, e, z in product((-1, 0, 1), repeat=6):
        correct((a, b, c), (d, e, a+b+c-d-e), z, 0, cube)
    print("OK: 64 tensor rows, 24 columns, 12-term correction and collisions")
