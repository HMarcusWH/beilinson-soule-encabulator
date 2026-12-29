"""Run python3 -IB roadmap/cubic_circuits.py [--engine /path/to/RE2].

Build the universal signed switch graph and the triangles from actual
six-point templates. Check their rank exactly. See CUBIC-CIRCUITS.md for
realization, specialization and the distinction from four-face inputs.
"""
import argparse
from itertools import combinations, product
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

SF = runpy.run_path(str(Path(__file__).with_name("split_fillings.py")))
add, neg = SF["add"], SF["neg"]


def sub(a, b):
    return add(a, neg(b))


def total(points):
    x, y, z = points
    return add(x, add(y, z))


def normalize(g):
    options = []
    for op, k in ((lambda x: x, 1), (neg, -1)):
        rows = tuple(tuple(sorted(map(op, r))) for r in g)
        origin = min(rows)[0]
        u = tuple(tuple(sub(p, origin) for p in r) for r in sorted(rows))
        options.append((u, SF["parity"](rows) * k))
    assert options[0][0] != options[1][0]
    return min(options)


def switch(g, slots):
    m = total(g[0])
    marked = tuple(u[i] for u, i in zip(g, slots, strict=True))
    delta = sub(m, total(marked))
    return tuple(tuple(add(t, delta) if j == i else t for j, t in enumerate(u))
                 for u, i in zip(g, slots, strict=True))


def graph():
    a = [tuple(int(i == j) for j in range(6)) for i in range(6)]
    start = normalize(tuple((x, y, neg(add(x, y)))
                            for x, y in zip(a[::2], a[1::2], strict=True)))[0]
    nodes, signs, edges, charts = [start], {start: 1}, set(), []
    for i, g in enumerate(nodes):
        assert len({total(r) for r in g}) == 1
        assert len(set().union(*g)) == 9
        chart = {}
        for slots in product(range(3), repeat=3):
            new = switch(g, slots)
            assert switch(new, slots) == g
            w, s = normalize(new)
            if w not in signs:
                nodes.append(w)
                assert len(nodes) <= 40
                signs[w] = s * signs[g]
            assert signs[w] == s * signs[g]
            j = nodes.index(w)
            assert i != j
            chart[slots] = j
            edges.add(tuple(sorted((i, j))))
        assert len(set(chart.values())) == 27
        charts.append(chart)
    assert (len(nodes), len(edges)) == (40, 540)
    return charts, sorted(edges)


def triangles(charts, edges):
    seen = set()
    for c in charts:
        for i in range(3):
            for u, v in product(range(3), repeat=2):
                paths = [(u, v)[:i] + (x,) + (u, v)[i:] for x in range(3)]
                seen.add(tuple(sorted(c[r] for r in paths)))
    assert len(seen) == 1080
    cols = [{(a, b): 1, (b, c): 1, (a, c): -1} for a, b, c in sorted(seen)]
    assert set().union(*cols) == set(edges)
    return cols


def exact_rank(cols):
    # Reuse the rational kernel routine also used for projective tests.
    return len(cols) - sum(1 for _ in SF["cycles"](range(len(cols)), dict(enumerate(cols))))


def check(mod=None):
    charts, edges = graph()
    cols = triangles(charts, edges)
    d = {(a, b): {a: -1, b: 1} for a, b in edges}
    assert all(not SF["combine"](d, c) for c in cols)
    if mod:
        out = mod["coverage"](edges, cols, d)
        assert out["rank_W"] == 39 and out["covered"] == 501 and not out["missing"]
        bad = dict(cols[0])
        bad[next(iter(bad))] *= -1
        try:
            mod["coverage"](edges, [bad], d)
        except mod["Rejected"] as error:
            assert "outside the kernel" in str(error)
        else:
            raise AssertionError("corrupted triangle accepted")
        print(out)
    else:
        assert exact_rank(list(d.values())) == 39 and exact_rank(cols) == 501
    return len(charts), len(edges), len(cols)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", type=Path)
    args = ap.parse_args()
    print(check(SF["engine"](args.engine) if args.engine else None))
