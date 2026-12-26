"""One-row triangles generate the odd kernel of the switch map.

    .venv/bin/python -B roadmap/elliptic_marked.py
    .venv/bin/python -B roadmap/elliptic_marked.py --engine
    .venv/bin/python -B roadmap/elliptic_marked.py --generate /tmp/marked-pairs

Use the formal six-generator orbit. Check the switch signs, the third
edge of every one-row triangle, and all marked-pair rows before any
translation quotient. Select actual columns for an exact gap certificate.
See MARKED-PAIRS.md for the specialization and scope.
"""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat

from elliptic_moments import reflect, replace
from elliptic_sums import certify
from elliptic_switch import Label, canonical, independent

ZERO = Label([0]*6)


def orbit():
    """Rebuild the orbit directly by the simultaneous replacements."""
    e = [Label(int(i == j) for i in range(6)) for j in range(6)]
    start = tuple((a, b, -a-b) for a, b in zip(e[::2], e[1::2], strict=True))
    (initial, _), _ = canonical(start, e[::2])
    seen, queue, flags = {initial}, [initial], set()
    for q in queue:
        for x in product(*q):
            flags.add((q, x))
            (v, _), _ = replace(q, x)
            if v not in seen:
                queue.append(v)
                seen.add(v)
                assert len(seen) <= 80
    assert len(seen) == 80
    return flags


def coordinates(flags):
    index = {}
    count = 0
    for end in sorted(flags):
        if end in index:
            continue
        other, s = replace(*end)
        assert replace(*other) == (end, s)
        for e, value in ((end, 1), (other, -s)):
            rev, t = reflect(*e)
            assert e != rev and e not in index and rev not in index
            index[e] = count, value
            index[rev] = count, -value*t
        count += 1
    assert index.keys() == flags and count == 540
    basis = sorted({q for q, x in flags if q < reflect(q, x)[0][0]})
    assert len(basis) == 40
    D = []
    for q in basis:
        row = [0]*count
        for x in product(*q):
            j, s = index[q, x]
            row[j] += s
        D.append(row)
    return basis, index, D


def advance(q, x):
    """Retain the row order and all absolute point labels."""
    delta = sum(q[0], ZERO)-sum(x, ZERO)
    rows = tuple(tuple(sorted(a+delta if a == b else a for a in row))
                 for row, b in zip(q, x, strict=True))
    return rows, tuple(b+delta for b in x)


def residual(row, point):
    pair = list(row)
    pair.remove(point)
    return tuple(pair)


def star(out, U, points, c, weight):
    p = sum(U, ZERO)
    for a, b in zip(points, points[1:]+points[:1], strict=True):
        out[U, tuple(sorted((b, c))), p-a] += weight
        out[U, tuple(sorted((a, c))), p-b] -= weight


def triangle(q, x, b, index):
    """Take the changing row last. The fourth label is the new point d."""
    U, V, W = (residual(row, point) for row, point in zip(q, x, strict=True))
    a = x[2]
    c, = set(W)-{b}
    q1, end1 = advance(q, x)
    d = end1[2]
    y = end1[:2]+(b,)
    q2, end2 = advance(q1, y)
    z = end2[:2]+(d,)
    assert advance(q2, z) == (q, x[:2]+(b,))
    col, rows = Counter(), Counter()
    for data, marks in ((q, x), (q1, y), (q2, z)):
        start, s = canonical(data, marks)
        j, parity = index[start]
        col[j] += s*parity
        pairs = tuple(residual(row, r) for row, r in zip(data, marks, strict=True))
        _, new = advance(data, marks)
        for i in range(3):
            A, B = pairs[:i]+pairs[i+1:]
            rows[A, B, new[i]] += (-1)**i
            rows[A, B, marks[i]] -= (-1)**i
    # In the original pencil the two choices are a and b. In the next
    # they are b and d, and finally d and a. The first deleted row leaves V.
    star(rows, V, (a, b, d), c, -1)
    star(rows, U, (a, b, d), c, 1)
    assert not any(rows.values())
    assert len(col) == 3 and all(abs(v) == 1 for v in col.values())
    return tuple(sorted((i, v*col[min(col)]) for i, v in col.items()))


def matrices():
    basis, index, D = coordinates(orbit())
    cols = set()
    for q in basis:
        for i in range(3):
            rows = q[i:]+q[:i]
            for x in product(*rows):
                for b in rows[2]:
                    if x[2] < b:
                        cols.add(triangle(rows, x, b, index))
    assert len(cols) == 1080
    H = fmpz_mat(len(index)//4, len(cols))
    for j, col in enumerate(sorted(cols)):
        for i, value in col:
            H[i, j] = value
    assert (fmpz_mat(D)*H).is_zero()
    candidates = H.transpose().tolist()
    chosen = [candidates[i] for i in independent(candidates)]
    S = fmpz_mat(chosen).transpose()
    assert S.ncols() == 501
    return D, S.tolist()


def run(folder=None, engine=False):
    if folder is not None and folder.exists():
        raise FileExistsError(folder)
    D, S = matrices()
    # The selected columns are independent over a prime field. Their
    # rational rank equals their count. The engine verifies both ranks again.
    d, s = fmpz_mat(D).rank(), len(S[0])
    ranks = d, s, len(S)-d-s
    assert ranks == (39, 501, 0)
    if engine or folder is not None:
        certify(D, S, ranks, folder)
    print("one-row triangles: 1080 columns, 540 switches, ranks", d, s, "gap", ranks[2])
    return ranks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    parser.add_argument("--generate", type=Path)
    args = parser.parse_args()
    run(args.generate, args.engine)
