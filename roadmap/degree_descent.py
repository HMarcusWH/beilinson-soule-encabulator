"""BS107–111. From the root run python3 -IB roadmap/degree_descent.py
[--full] [--engine /path/to/RE2]. Check the height inequalities and the
top deletion image in finite boxes of balanced four-point models.
The boxes record independent contact units, including a ramified case.
No sampling of heights proves the existence of the auxiliary lines.
"""
from argparse import ArgumentParser
from collections import Counter, deque
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

SF = runpy.run_path(str(Path(__file__).with_name("split_fillings.py")))


def move(h, i, j):
    """Twice the heights. Modify towards a contacting pair."""
    assert i != j and h[i] + h[j] >= 2
    return tuple(x + (-1 if k in (i, j) else 1) for k, x in enumerate(h))


def trial(h, d):
    """Check that the best guaranteed new height beats the fifth point."""
    assert min(h) >= 2 and sum(h) - min(h) <= 2*d
    assert len({x % 2 for x in h}) == 1
    assert sum(sorted(h)[-3:]) + h[0] % 2 < 2*d


def split(h, d):
    """Verify each cone, including the exceptional return at degree four."""
    a, b, c, e, f = h
    assert a == b and sum(h[1:]) == 2*d and d >= 4
    if a >= 2:
        trial(h, d)
        return "direct"
    if e >= 4-a:
        for _ in range(2-a):
            h = move(h, 3, 4)
        trial(h, d)
        return "two largest"
    if e == 2:
        if c == 0:
            return "impossible degree one"
        assert h == (0, 0, 2, 2, 2*d-4)
        v = move(h, 3, 4)
        for i in range(5):
            w = tuple(sorted(v[:i] + v[i+1:] + (1,)))
            if v[i] > 1:
                assert sum(w[1:]) < 2*d
            else:
                assert split(w, d) == "two largest"
        return "two zero"
    assert h == (a, a, a, a, 2*d-3*a)
    v = h
    for i in range(4):
        v = move(v, i, 4)
    assert v == (a+2,)*4 + (2*d-3*a-4,)
    # Back up one step after omitting a low. The added line rises by at
    # most one half. Back up all four steps after omitting the high.
    w = (a+1,)*4 + (v[4]+1,)
    if a == 0:
        assert 4+3*a < 2*d and split(w, d) == "four half"
        return "four zero"
    trial(w, d)
    if 4+4*a >= 2*d:
        assert a == 1 and d == 4
        # Impose incidence at an old pair contact. Reverse the resulting
        # triple if the new high reaches the upper bound.
        assert split((0, 0, 2, 2, 4), d) == "two zero"
    return "four half"


def heights(stop):
    counts = Counter()
    for parity in (0, 1):
        for b, c, e in combinations_with_replacement(range(parity, 2*stop+1, 2), 3):
            for d in range(4, stop+1):
                f = 2*d-b-c-e
                if f < e:
                    continue
                counts[split((b, b, c, e, f), d)] += 1
                if b:
                    # Worst strict extension and the adjacent low section.
                    if b == 1 and e == 1:
                        continue  # three half-heights disjoint from a negative
                    v = (b, c, e, f)
                    if parity:
                        v = move(v, 2, 3)
                    assert min(v) >= 2 and b-2+parity < b+c
                    assert sum(v) == 2*d
    return dict(counts)


def model(s, d):
    """Counts for 01,02,03. Recover the four doubled heights."""
    a, b, c = map(sum, s)
    t = a+b+c-d
    return (t, 2*a-t, 2*b-t, 2*c-t)


def box(lengths, checker=None):
    """Complete finite graph. Use two units of distance, in any axes."""
    d = sum(lengths)
    width = len(lengths)
    def parts(v):
        return tuple(v[i:i+width] for i in range(0, len(v), width))

    def eligible(v):
        h = model(parts(v), d)
        return min(h) >= 2 and not h[0] % 2

    limits = tuple(lengths)*3
    rows = [v for v in product(*(range(1+x) for x in limits)) if eligible(v)]
    lookup = set(rows)
    assert rows
    cols, frozen = [], []
    adj = {v: [] for v in rows}
    for v in rows:
        for i, j in combinations_with_replacement(range(len(v)), 2):
            for sign in (-1, 1):
                w = list(v)
                w[i] += 1
                w[j] += sign
                w = tuple(w)
                if w <= v or w not in lookup:
                    continue
                assert sum(abs(a-b) for a,b in zip(v,w)) == 2
                col = {v: 1, w: -1}
                cols.append(col)
                if v[0] == w[0]:
                    frozen.append(col)
                adj[v].append(w)
                adj[w].append(v)
    # Construct independently a tree of actual moves for every row.
    dist = {rows[0]: 0}
    queue = deque(dist)
    while queue:
        v = queue.popleft()
        for w in adj[v]:
            if w not in dist:
                dist[w] = dist[v]+1
                queue.append(w)
    assert len(dist) == len(rows) and max(dist.values()) <= 8*d
    out = (len(rows), len(cols), len(frozen), len({v[0] for v in rows}))
    if checker:
        nxt = {v: {"top": 1} for v in rows}
        before = checker["coverage"](rows, frozen, nxt)
        after = checker["coverage"](rows, cols, nxt)
        assert before["missing"] >= out[-1]-1
        assert after["covered"] == after["wanted"] == len(rows)-1
        if len(rows) > 1:
            corrupt = [dict(cols[0])]
            corrupt[0][next(iter(corrupt[0]))] *= -1
            try:
                checker["coverage"](rows, corrupt, nxt)
            except checker["Rejected"] as error:
                assert "outside the kernel" in str(error)
            else:
                raise AssertionError("incorrect deletion sign accepted")
        out += (before["missing"], after["covered"])
    return out


def check(full=False, checker=None):
    cases = [(1,)*4, (4,), (2, 1, 1)]
    if full:
        cases += [(1,)*5, (2, 2, 2), (3, 2, 2), (8,), (12,)]
    return heights(36 if full else 8), {t: box(t, checker) for t in cases}


if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--engine", type=Path)
    args = ap.parse_args()
    print(check(args.full, SF["engine"](args.engine) if args.engine else None))
