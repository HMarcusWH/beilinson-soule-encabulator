"""Classify all signed short-vector nerves used in QUARTIC-LATTICES.

    python3 -IB roadmap/short_nerve.py --engine ../Riemann-Encabulator-2

Generate subgroups by adding one lattice vector at a time. Use exact
integer membership, then rational ranks with the signed inversion action.
The RE2 B9 checker independently checks every boundary image.
"""
import argparse
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from translated_boxes import apply, load_engine, nerve_matrices, rank

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def echelon(generators):
    """Integer row operations preserving the subgroup, with positive pivots."""
    rows = list(generators)
    result = []
    for i in range(len(rows[0])):
        while any(r[i] for r in rows):
            v = min((r for r in rows if r[i]), key=lambda r: abs(r[i]))
            rows.remove(v)
            if v[i] < 0:
                v = tuple(-x for x in v)
            rows = [tuple(a-(r[i]//v[i])*b for a, b in zip(r, v)) if r[i] else r
                    for r in rows]
            if not any(r[i] for r in rows):
                result.append((i, v))
                break
            rows.append(v)
    return result


def inside(basis, x):
    for i, r in basis:
        if x[i]:
            a, b = divmod(x[i], r[i])
            if b:
                return False
            x = tuple(p-a*q for p, q in zip(x, r))
    return not any(x)


def symmetries(widths, rays):
    out = set()
    for perm in permutations(range(len(widths))):
        if tuple(widths[i] for i in perm) != widths:
            continue
        for sign in product((-1, 1), repeat=len(widths)-1):
            t = sign+(1,)

            def ref(v):
                w = tuple(v[j]*a for j, a in zip(perm, t))
                return max(w, tuple(-x for x in w))

            order = tuple(rays.index(ref(v)) for v in rays)
            assert sorted(order) == list(range(len(rays)))
            out.add(order)
    return sorted(out)


def patterns(widths):
    rays = [v for v in product(*(range(-n, n+1) for n in widths))
            if v > (0,)*len(widths)]
    sym = symmetries(widths, rays)
    found, pending = {()}, [()]
    while pending:
        f = pending.pop()
        gens = [rays[i] for i in f]
        orbit = {tuple(sorted(r[j] for j in f)) for r in sym}
        assert min(orbit) == f
        yield gens, len(orbit)
        for i, v in enumerate(rays):
            if i in f:
                continue
            basis = echelon(gens+[v])
            g = tuple(j for j, w in enumerate(rays) if inside(basis, w))
            assert i in g and set(f) <= set(g)
            if g in found:
                continue
            rep = min(tuple(sorted(r[j] for j in g)) for r in sym)
            if rep not in found:
                found.add(rep)
                pending.append(rep)


def classify(widths, engine):
    total = reps = wanted = got = tested = 0
    for steps, size in patterns(widths):
        total += size
        reps += 1
        if not steps:
            continue
        _, d2, d3 = nerve_matrices(steps, widths)
        assert all(not apply(d2, d) for d in d3.values())
        w = len(d2)-rank(d2.values())
        c = rank(d3.values())
        assert w == c
        wanted += w
        got += c
        if d2:
            tested += 1
            if engine:
                result = engine.coverage(sorted(d2), list(d3.values()), d2)
                assert [result[k] for k in ("wanted", "covered", "missing")] == [w, c, 0]
    return total, reps, tested, wanted, got


def prism():
    """A positive-dimensional simplex whose translate leaves the first nerve."""
    def shift(v):
        return tuple(x+y for x, y in zip(v, (1, -1, 0, 0)))

    def diff(f):
        return {f[:i]+f[i+1:]: (-1)**i for i in range(len(f))} if len(f) > 1 else {}

    def cylinder(f):
        return {f[:i+1]+tuple(map(shift, f[i:])): (-1)**i for i in range(len(f))}

    def widths(t):
        return tuple(max(a)-min(a) for a in zip(*t))

    face = ((0, 0, 0, 0), (0, 1, 0, 0), (1, 1, 1, 0))
    assert max(widths(face)) == 1
    terms = cylinder(face)
    assert max(max(widths(t)) for t in terms) == 2
    z = Counter(apply({f: diff(f) for f in terms}, terms))
    z.update(apply({f: cylinder(f) for f in diff(face)}, diff(face)))
    assert {f: a for f, a in z.items() if a} == {tuple(map(shift, face)): 1, face: -1}


def check(engine=None):
    prism()
    return tuple(classify(w, engine) for w in ((1, 1, 1, 1), (1, 1, 2), (1, 1, 1)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"patterns_reps_tested_wanted_covered={check(tool)} B9={bool(tool)}")
