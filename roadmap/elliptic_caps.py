"""Replay the formal slot action and all oriented triangles of CAP-RELATIONS.

    python3 -IB roadmap/elliptic_caps.py

The bundle, flag and specialization arguments are in the proof.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")


def add(*rows):
    return tuple(map(sum, zip(*rows, strict=True)))


def sub(row, *others):
    return tuple(x-y for x, y in zip(row, add(*others), strict=True))


def change(state, op):
    a, b, c, d, det, l, n = state
    if op == "s":
        a, b = b, a
    elif op == "t":
        a = sub(det, a, b, l, n)
    elif op == "u":
        l = sub(det, a, b, c, d, l)
    else:
        assert op == "v"
        n = sub(det, a, b, n)
    return a, b, c, d, det, l, n


def orbit(start, words):
    seen = {start}
    todo = [start]
    while todo:
        current = todo.pop()
        for word in words:
            nxt = current
            for op in word:
                nxt = change(nxt, op)
            if nxt not in seen:
                assert len(seen) < 192
                seen.add(nxt)
                todo.append(nxt)
    return seen


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i, x in enumerate(v):
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [y/x for y in v]
                break
            for j, y in enumerate(pivots[i]):
                v[j] -= x*y
    return len(pivots)


def run():
    # Free integral coordinates a,b,c,d,S,l,n, without dividing by two.
    start = tuple(tuple(int(i == j) for j in range(7)) for i in range(7))
    states = orbit(start, "stuv")
    assert len(states) == 192
    assert orbit(start, ("u", "v", "sts")) == {w for w in states if w[0] == start[0]}
    assert orbit(start, "uv") == {w for w in states if w[:2] == start[:2]}
    pts = sorted({w[0] for w in states})
    assert len(pts) == 8
    center = add(start[2], start[3])
    edges = [e for e in combinations(pts, 2) if add(*e) != center]
    assert len(edges) == 24
    inc = [[int(x == i) - int(x == j) for x in pts] for i, j in edges]
    counts = Counter()
    rows = set()
    for w in states:
        # Delete the three common marks from the list A,B,c,d,X.
        marks = w[:4] + (change(w, "t")[0],)
        row = [0]*len(edges)
        for i in (0, 1, 4):
            a, b = [marks[j] for j in (0, 1, 4) if j != i]
            row[edges.index(tuple(sorted((a, b))))] += (-1)**i * (1 if a < b else -1)
        counts[tuple(sorted((marks[0], marks[1], marks[4])))] += 1
        rows.add(tuple(row))
    assert len(counts) == 32 and set(counts.values()) == {6}
    assert len(rows) == 64 and all(tuple(-x for x in row) in rows for row in rows)

    def closed(row):
        return all(sum(x*y for x, y in zip(row, col, strict=True)) == 0 for col in zip(*inc))

    assert all(map(closed, rows))
    broken = list(next(iter(rows)))
    broken[broken.index(1)] = -1
    assert not closed(broken)
    assert rank(rows) == 17 and rank(inc) == 7
    print("192 states, 8 slots, 24 edges, 32 triangles. Triangle rank 17, incidence rank 7.")


if __name__ == "__main__":
    run()
