"""A common degree-six determinant and seven columns, with every overlap.

    python3 -IB roadmap/column_pool.py --engine ../Riemann-Encabulator-2

Verify all seven incoming identities over Q. Use RE2's unit incidence
minors on the A tests, and an exact rank/kernel certificate on the whole
system. See COLUMN-POOL.md for the interpolation and sign argument.
"""
import argparse
import importlib.util
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import terminal_differential as td
from matrix_loops import apply, load_engine, rank

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


EXTRA = (590, 409, 902, 668, 600, 326)
POOL = tuple(range(7))
PACKETS = list(combinations(POOL, 5))
COORDS = [(t, i) for t in PACKETS for i in t]


def omit(t, i):
    return tuple(x for x in t if x != i)


def label(basis, index):
    j, i, k, l = index
    t, b = omit(basis, basis[j]), basis[i]
    if k == -1:
        return "A", t, tuple(sorted((b, basis[l])))
    face = omit(t, basis[k])
    if l == -1:
        return "B", face, (b,)
    return "C", face, tuple(sorted((b, basis[l])))


def geometry():
    data = [row+(e,) for row, e in zip(td.pd.C, EXTRA)]
    middle, low, count = {}, {}, 0
    for basis in combinations(POOL, 6):
        matrix = tuple(tuple(row[j] for j in basis) for row in data)
        lifts, groups = td.block(matrix, None)
        for (j, i), f in lifts.items():
            key = omit(basis, basis[j]), basis[i]
            assert middle.setdefault(key, td.normalize(f)) == td.normalize(f)
        for f, terms in groups.items():
            for index, _, _ in terms:
                key = label(basis, index)
                assert low.setdefault(key, f) == f
                count += 1
    assert count == 4200 and len(middle) == len(set(middle.values())) == 105
    assert all(key in middle for key in COORDS)
    assert len(low) == len(set(low.values())) == 560
    assert tuple(sum(key[0] == k for key in low) for k in "ABC") == (210, 140, 210)
    return low


def matrices(low):
    # Orient by packet, absorbing the inner deletion sign at the column.
    tests = {key: {} for key in COORDS}
    for key in low:
        kind, face, bits = key
        if kind == "A":
            a, b = bits
            tests[face, a][key] = 1
            tests[face, b][key] = -1
        if kind == "B":
            i, = bits
            for j in POOL:
                if j not in face:
                    t = tuple(sorted(face+(j,)))
                    tests[t, i][key] = (-1)**t.index(j)
    incoming = []
    for subset in combinations(POOL, 6):
        c = {(omit(subset, j), i): (-1)**subset.index(j)
             for j in subset for i in subset if j != i}
        assert len(c) == 30 and not apply(tests, c)
        incoming.append(c)
    return tests, incoming


def cone(tests, x):
    # The apex is the first column. Use only incoming matrices containing it.
    assert not apply(tests, x)
    return {j: x.get((subset[1:], subset[1]), 0)
            for j, subset in enumerate(combinations(POOL, 6)) if 0 in subset}


def rank_certificate(linear, tests, incoming):
    labels = sorted({key for col in tests.values() for key in col})
    rows = {key: i for i, key in enumerate(labels)}
    entries = sorted([rows[key], j, value] for j, v in enumerate(COORDS)
                     for key, value in tests[v].items())
    mat = linear.Matrix({"rows": len(labels), "columns": len(COORDS), "entries": entries})
    assert mat.rows == 350 and mat.columns == 105
    # In each packet keep a star on its five coordinates, omitting
    # the centre column. All these blocks are disjoint.
    tree_rows, tree_columns = [], []
    for t in PACKETS:
        for i in t[1:]:
            tree_rows.append(rows["A", t, (t[0], i)])
            tree_columns.append(COORDS.index((t, i)))
    assert len(tree_rows) == len(tree_columns) == 84
    assert linear._unit_incidence_minor(mat, tree_rows, tree_columns)
    # Keep one representative in every packet through the apex. A B
    # equation at its opposite face isolates that remaining coordinate
    # after eliminating the 84 differences and omitting the free columns.
    more_rows, more_columns, free = [], [], []
    for t in PACKETS:
        if t[0] == 0:
            more_rows.append(rows["B", t[1:], (t[1],)])
            more_columns.append(COORDS.index((t, 0)))
        else:
            free.append(COORDS.index((t, t[0])))
    assert len(more_rows) == 15 and len(free) == 6
    kernel = [[[i, c[v]] for i, v in enumerate(COORDS) if v in c] for c in incoming[:6]]
    cert = {"rank": 99, "prime": 101,
            "minor": {"rows": tree_rows+more_rows, "columns": tree_columns+more_columns},
            "kernel": {"free_columns": free, "vectors": kernel}}
    assert linear.check_rank(mat, cert)[0] == 99
    kernel[0][0][1] *= -1
    try:
        linear.check_rank(mat, cert)
    except linear.Rejected:
        pass
    else:
        raise AssertionError("corrupt kernel accepted")


def check(root=None):
    tests, incoming = matrices(geometry())
    assert rank(list(tests.values())) == 99 and rank(incoming) == 6
    assert len(incoming) == 7 and all(len(set(c) & set(d)) == 5
                                     for c, d in combinations(incoming, 2))
    basis = dict(enumerate(incoming))
    for x in incoming:
        assert apply(basis, cone(tests, x)) == x
    assert len([a for a in cone(tests, incoming[-1]).values() if a]) == 6
    if root:
        engine = load_engine(root)
        for cols in (incoming, incoming[:6], incoming[:5]):
            result = engine.coverage(COORDS, cols, tests)
            assert result["wanted"] == 6 and result["covered"] == min(len(cols), 6)
        spec = importlib.util.spec_from_file_location("pool_replay", root/"verification"/"check_linear.py")
        linear = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(linear)
        rank_certificate(linear, tests, incoming)
    return len(COORDS), rank(list(tests.values())), rank(incoming)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    print("terms, outgoing test rank, incoming rank", check(parser.parse_args().engine))
