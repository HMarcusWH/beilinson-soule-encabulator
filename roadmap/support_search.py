"""BS112–114. From the root run python3 -IB roadmap/support_search.py
[--full] [--engine /path/to/RE2]. Exact group-independent elimination of
a distinguished four-word with distinct partial products. The default
checks support through four. Full mode checks support through five.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

SF = runpy.run_path(str(Path(__file__).with_name("split_fillings.py")))


@lru_cache(None)
def tables(n):
    """Labels for all oriented differences of each word's five vertices."""
    def seg(i, a, b):
        return 0 if a == b else 20*i + 4*a + b - int(b > a) + 1

    def slots(i, points):
        return tuple(seg(i, a, b) for a, b in zip(points, points[1:]))

    words = [slots(i, range(5)) for i in range(n)]
    faces = [[slots(i, [a for a in range(5) if a != j]) for j in range(5)]
             for i in range(n)]
    laws = [(seg(i, a, b), seg(i, b, c), seg(i, a, c)) for i in range(n)
            for a, b, c in permutations(range(5), 3)]
    inverse = [0] + [seg(i, b, a) for i in range(n)
                     for a, b in permutations(range(5), 2)]
    assert all(inverse[inverse[j]] == j for j in range(20*n+1))
    return words, faces, laws, inverse


def close(values, n, joins):
    """Use only necessary equalities. There is no group word problem oracle."""
    words, _, laws, inverse = tables(n)
    v = list(values)

    def join(a, b):
        x, y = v[a], v[b]
        if x == y:
            return False
        while y != v[y]:
            y = v[y]
        while x != v[x]:
            x = v[x]
        if x == y:
            return False
        v[max(x, y)] = min(x, y)
        return True

    for a, b in joins:
        join(a, b)
    while True:
        # Representatives only decrease, so this is a full compression pass.
        for i in range(1, len(v)):
            v[i] = v[v[i]]
        if 0 in v[1:21] or any(not v[j] for w in words for j in w):
            return None
        if len({tuple(v[j] for j in w) for w in words}) < n:
            return None
        more = False
        for i in range(1, len(v)):
            if v[i] != i:
                more |= join(inverse[i], inverse[v[i]])
        t = {}
        for a, b, c in laws:
            x, y, z = v[a], v[b], v[c]
            if x == 0:
                more |= join(b, c)
            elif y == 0:
                more |= join(a, c)
            elif x == v[inverse[b]]:
                more |= join(c, 0)
            elif (x, y) in t:
                more |= join(t[x, y], c)
            else:
                t[x, y] = z
        if not more:
            return tuple(v)


def fill(v, n, checker):
    """Construct a six-vertex boundary whose support eliminates word zero."""
    words, _, laws, inverse = tables(n)
    inside = [tuple(v[j] for j in w) for w in words]
    rest = set(inside[1:])
    table = {}
    for a, b, c in laws:
        assert table.setdefault((v[a], v[b]), v[c]) == v[c]
    for i, x in enumerate(v):
        assert table.setdefault((x, v[inverse[i]]), 0) == 0
    letters = sorted(set(sum(inside, ())))

    def boundary(t):
        out = Counter()
        for i in range(6):
            if i == 0:
                f = t[1:]
            elif i == 5:
                f = t[:-1]
            else:
                a, b = t[i-1:i+1]
                # Unknown products have private negative labels by ordered pair.
                x = table.get((a, b), -(len(v)*a+b))
                f = t[:i-1] + (x,) + t[i+1:]
            if all(f):
                out[f] += (-1)**i
        return {f: c for f, c in out.items() if c}

    def solve(candidates):
        raw = [boundary(t) for t in sorted(candidates)]
        cols = [{f: c for f, c in col.items() if f not in rest} for col in raw]
        target = {inside[0]: 1}
        if checker:
            coeff = checker["_solve"](cols, target)
        else:
            matrix = dict(enumerate(cols))
            matrix[-1] = target
            y = next((z for z in SF["cycles"](matrix, matrix) if -1 in z), None)
            coeff = None if not y else {i: -a/y[-1] for i, a in y.items() if i >= 0}
        if coeff is None:
            return None
        total = SF["combine"](raw, coeff)
        assert total[inside[0]] == 1 and set(total) <= set(inside)
        return len(coeff)

    candidates = set()
    for w in inside:
        for i in range(5):
            for x in letters:
                candidates.add(w[:i] + (x,) + w[i:])
        for i in range(4):
            for (a, b), c in table.items():
                if a and b and c == w[i]:
                    candidates.add(w[:i] + (a, b) + w[i+1:])
    size = solve(candidates)
    if size:
        return "insert", size
    raise AssertionError(("unfilled", inside))


def search(limit, checker=None):
    seen = set()
    stats = Counter()
    costs = Counter()

    def step(v, n, joins):
        stats["calls"] += 1
        v = close(v, n, joins)
        if not v or v in seen:
            return
        seen.add(v)
        _, faces, _, _ = tables(n)
        rows = {}
        for i, fl in enumerate(faces):
            for j, f in enumerate(fl):
                r = tuple(v[a] for a in f)
                if all(r):
                    rows.setdefault(r, []).append((i, j))
        lonely = next((f for f, hits in rows.items()
                       if all(i == hits[0][0] for i, j in hits)), None)

        def extend(p):
            if n < limit:
                ext = v + tuple(range(len(v), len(v)+20))
                for f in tables(n+1)[1][-1]:
                    step(ext, n+1, zip(p, f))

        if lonely is not None:
            i, j = rows[lonely][0]
            assert sum((-1)**k for _, k in rows[lonely])
            if 0 < j < 4 and i:
                step(v, n, [(lonely[j-1], 0)])
            for f, hits in rows.items():
                if any(a != i for a, _ in hits):
                    step(v, n, zip(lonely, f))
            extend(lonely)
            return

        stats["matched"] += 1
        boundary = {i: {} for i in range(n)}
        for f, hits in rows.items():
            for i, j in hits:
                SF["axpy"](boundary[i], {f: (-1)**j})
        if any(0 in z for z in SF["cycles"](boundary, boundary)):
            method, size = fill(v, n, checker)
            costs[size] += 1
            stats[method] += 1
            return
        # The present rows force coefficient zero at the root. Branch on
        # every possible change of the equations in a further realization.
        for f, hits in rows.items():
            if all(0 < j < 4 and i for i, j in hits):
                step(v, n, [(f[hits[0][1]-1], 0)])
        for p, q in combinations(rows, 2):
            step(v, n, zip(p, q))
        for p in rows:
            extend(p)

    step(tuple(range(21)), 1, [])
    stats["states"] = len(seen)
    return dict(stats), dict(sorted(costs.items()))


def partitions(k):
    if not k:
        yield ()
        return
    for p in partitions(k-1):
        for x in range(max(p, default=-1)+2):
            yield p + (x,)


def homotopy():
    """Check all equality patterns of five vertices before group quotient."""
    add = SF["axpy"]

    def put(z, w, c):
        if all(a != b for a, b in zip(w, w[1:])):
            add(z, {w: c})

    @lru_cache(None)
    def alt(w):
        if len(set(w)) < len(w):
            return {}
        out = {}
        for p in permutations(range(len(w))):
            put(out, tuple(w[i] for i in p), Fraction(SF["parity"](p), factorial(len(p))))
        return out

    @lru_cache(None)
    def h(w):
        out = {}
        if len(w) > 1 and all(a != b for a, b in zip(w, w[1:])):
            for z in (alt(w), h(w[1:])):
                for t, c in z.items():
                    put(out, w[:1]+t, -c)
        return out

    count, bound = 0, 0
    for w in partitions(5):
        count += 1
        z = dict(alt(w))
        put(z, w, -1)
        for t, c in h(w).items():
            for j in range(6):
                put(z, t[:j]+t[j+1:], c*(-1)**j)
        for j in range(5):
            add(z, h(w[:j]+w[j+1:]), (-1)**j)
        assert not z
        if len(set(w)) < 5:
            bound = max(bound, len(h(w)))
    assert count == 52 and bound <= 23
    return count, bound


def check(full=False, checker=None):
    stats, costs = search(5 if full else 4, checker)
    assert max(costs) <= 23
    return stats, costs, homotopy()


if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--engine", type=Path)
    args = ap.parse_args()
    print(check(args.full, SF["engine"](args.engine) if args.engine else None))
