"""Replay the two-place flag formulas of FLAG-CUT §§2–4.

    python3 -IB roadmap/flag_cut.py --engine ../Riemann-Encabulator-2

Use coloured flags, including all positions forgotten by one of the
endpoint changes of basis. Check lattice diamonds over prime fields.
These are sign and incidence tests, not a search over bundles.
"""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from puncture_transfer import subdivide, fibre_replay
from stable_flags import faces, load_engine

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def compact(chain):
    return {f: a for f, a in chain.items() if a}


def staircase(j, slots, length):
    """Use H-h coordinates padded by zero for unused auxiliary lines."""
    cells = subdivide(((0,), tuple(range(j+1))), length)
    out = {}
    for cell, sign in cells.items():
        p = tuple(tuple(sum(w for i, w in v[1] if i >= l)
                        for l in range(1, slots+1)) for v in cell)
        assert [sum(z)-sum(p[0]) for z in p] == list(range(j+1))
        assert all(max(v)-min(v) <= 1 for v in zip(*p))
        out[p] = sign
    assert len(out) == length**j
    return out


def normalize(o, p, length):
    """Retain a prefix label iff the P face meets its nonzero barycentric locus."""
    if not o or o[0][0] != "G":
        return o, p
    active = set()
    for z in p:
        active.update(i for i, (x, y) in enumerate(zip((length,) + z, z + (0,)))
                      if x > y)
    prefix = tuple(pair for pair in o[0][1] if pair[0] in active)
    assert prefix
    return (("G", prefix),) + o[1:], p


def build(n, slots, j, length, *, u=False, w=False):
    """Opposite colours at each type, and one fixed final vertex for W."""
    out = {}
    stair = staircase(j, slots, length)
    for bits in product(range(2), repeat=n+1):
        f = tuple(enumerate(bits + ((0,) if w else ())))
        start = j if u else j+1
        o = (("G", f[:j+1]),) + tuple(("M", (v,)) for v in f[start:])
        for p, sign in stair.items():
            assert normalize(o, p, length) == (o, p)
            out[o, p] = sign*(-1)**(sum(bits) + (n+1)*w)
    return out


def boundary(chain, length, *, vertical=False):
    out = Counter()
    for (o, p), c in chain.items():
        axis = p if vertical else o
        if len(axis) == 1:
            continue
        for facet, sign in faces(axis).items():
            key = normalize(o, facet, length) if vertical else (facet, p)
            out[key] += sign*c
    return compact(out)


def scale(z, sign):
    return {f: a*sign for f, a in z.items()}


def cut(n, b, slots, length, engine=None):
    def make(j, **kw):
        return build(n, slots, j, length, **kw)

    def horizontal(z):
        return boundary(z, length)

    def vertical(z):
        return boundary(z, length, vertical=True)

    for j in range(1, slots+1):
        u = make(j, u=True)
        assert horizontal(u) == scale(make(j), -1)
        assert vertical(u) == scale(make(j-1), (-1)**j)
        assert vertical(horizontal(u)) == horizontal(vertical(u)) == {}
        assert scale(vertical(u), (-1)**(n-j+1)) == scale(make(j-1), (-1)**(n+1))
    target = make(b)
    t = make(b, w=True)
    assert horizontal(t) == scale(target, (-1)**b)
    assert not vertical(t)
    if slots == 1:
        assert horizontal(scale(t, -1)) == target
        return len(target), len(t)
    witness = scale(make(b+1, u=True, w=True), -1)
    assert vertical(witness) == scale(t, (-1)**b)
    assert horizontal(vertical(witness)) == vertical(horizontal(witness)) == target
    bad = dict(witness)
    bad[next(iter(bad))] *= -1
    assert horizontal(vertical(bad)) != target
    if engine:
        # Keep each outside row distinct until the last identification.
        split, labels = {}, {}
        # Compact the labels bijectively before the engine formats its shared-row report.
        for i, f in enumerate(witness):
            d = horizontal(vertical({f: 1}))
            assert len(d) == (n-b+2)*(b+2)
            split[i] = {(i, labels.setdefault(g, len(labels))): c
                        for g, c in d.items() if g not in target}
        glue = {k: {k[1]: 1} for col in split.values() for k in col}
        report = engine.joint_cancellation(split, glue, dict(enumerate(witness.values())))
        assert report["status"] == "joint_cancellation_only"
        assert report["Hx"] and not report["GHx"]
        failed = engine.joint_cancellation(split, glue, dict(enumerate(bad.values())))
        assert failed["status"] == "failed_cycle"
    return len(target), len(witness)


def diamonds(p, engine=None):
    """Actual interval with D/E = F_p^2. The quotient may identify intermediates."""
    lines = {frozenset(((t*x) % p, (t*y) % p) for t in range(p))
             for x, y in product(range(p), repeat=2) if x or y}
    assert len(lines) == p+1 and all(len(a & b) == 1 for a in lines for b in lines if a != b)
    for count in (1, 2, len(lines)):
        tris = [(0, i, count+1) for i in range(1, count+1)]
        edges = sorted({e for t in tris for e in faces(t) if e != (0, count+1)})
        cols = []
        for t in tris[1:]:
            col = Counter(faces(t))
            col.subtract(faces(tris[0]))
            assert len(compact(col)) == 4 and not col[0, count+1]
            cols.append(compact(col))
        if engine:
            nxt = {e: faces(e) for e in edges}
            rep = engine.coverage(edges, cols, nxt)
            assert [rep[k] for k in ("wanted", "covered", "missing")] == [count-1, count-1, 0]
            if cols:
                assert engine.coverage(edges, cols[1:], nxt)["missing"] == 1
    return len(cols)


def check(engine=None):
    fibre_replay()
    return (cut(4, 1, 1, 4), cut(4, 1, 2, 2, engine), cut(4, 2, 3, 2),
            cut(5, 3, 4, 2), tuple(diamonds(p, engine) for p in (2, 3, 5)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"targets_columns_diamonds={check(tool)} B9_B10={bool(tool)}")
