"""Replay the anti-invariant nerve and compare with full box chains over Q.

    python3 -IB roadmap/translated_boxes.py --engine ../Riemann-Encabulator-2

The four-direction defect uses an abstract subgroup of translations.
No realization by a curve or nonvanishing in K-theory is assumed.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_loops import apply, boundary, cells, combine, load_engine, rank, signed_orbit, spread

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def canonical(simplex):
    """Sort first. Translation then puts the first vertex at the origin."""
    simplex = sorted(simplex)
    f = tuple(tuple(a-b for a, b in zip(v, simplex[0])) for v in simplex)
    g = tuple(tuple(a-b for a, b in zip(f[-1], v)) for v in reversed(f))
    s = -(-1)**(len(f)*(len(f)-1)//2)
    if f == g and s == -1:
        return None, 0
    return (f, 1) if f <= g else (g, s)


def nerve_matrices(steps, widths=None):
    zero = (0,)*len(next(iter(steps)))
    if widths is None:
        widths = (2,)*len(zero)
    assert len(widths) == len(zero)
    rays = sorted(v for v in steps if v > zero)

    def labels(j):
        for face in combinations(rays, j):
            f = (zero,)+face
            if any(max(x)-min(x) > d for x, d in zip(zip(*f), widths)):
                continue
            if canonical(f) == (f, 1):
                yield f

    def diff(f):
        out = Counter()
        for i in range(len(f)):
            t, s = canonical(f[:i]+f[i+1:])
            if s:
                out[t] += (-1)**i*s
        return {t: c for t, c in out.items() if c}

    edges = set(labels(1))
    d2 = {f: diff(f) for f in labels(2)}
    d3 = {f: diff(f) for f in labels(3)}
    assert all(set(c) <= edges for c in d2.values())
    assert all(not apply(d2, c) for c in d3.values())
    return edges, d2, d3


def nerve(steps, engine):
    edges, d2, d3 = nerve_matrices(steps)
    wanted = len(d2)-rank(d2.values())
    got = rank(d3.values())
    if engine and d2 and d3:
        r = engine.coverage(sorted(d2), list(d3.values()), d2)
        assert [r[k] for k in ("wanted", "covered", "missing")] == [wanted, got, wanted-got]
    return len(edges), len(d2), len(d3), wanted, got


def steps(width, modulus):
    return {v for v in product(range(-2, 3), repeat=width)
            if all((x-v[-1]) % modulus == 0 for x in v)}


def independent_cycles(columns, edges, following):
    # Return actual edge cycles spanning a complement to the square boundaries.
    span = list(columns)
    height = rank(span)
    pivots, missing = {}, []
    for edge in edges:
        c, witness = dict(following[edge]), {edge: Fraction(1)}
        while c:
            i = min(c)
            coeff = Fraction(c[i])
            if i not in pivots:
                pivots[i] = ({k: x/coeff for k, x in c.items()},
                             {k: x/coeff for k, x in witness.items()})
                break
            u, v = pivots[i]
            c = combine(c, u, -coeff)
            witness = combine(witness, v, -coeff)
        else:
            assert not apply(following, witness)
            if rank(span+[witness]) > height:
                missing.append(witness)
                span.append(witness)
                height += 1
    assert height == len(edges)-rank(following.values())
    return missing


def box4(modulus, engine):
    group = frozenset(v for v in product(range(-4, 5), repeat=3)
                      if spread(v) <= 4 and all(x % modulus == 0 for x in v))
    edges = cells(1, 4)
    following = {e: {("v", t): a for t, a in boundary(e).items()} for e in edges}
    for e in edges:
        following[e].update({("o", t): a for t, a in signed_orbit(e, group).items()})
    first, generators = {}, []
    for f in cells(2, 4):
        image = signed_orbit(f, group)
        if not image:
            generators.append(boundary(f))
            continue
        (tag, a), = image.items()
        if tag in first:
            b, other = first[tag]
            generators.append(combine(boundary(f), other, -a*b))
        else:
            first[tag] = a, boundary(f)
    assert all(not apply(following, c) for c in generators)
    target = len(edges)-rank(following.values())
    got = rank(generators)
    if engine:
        result = engine.coverage(edges, generators, following)
        assert [result[k] for k in ("wanted", "covered", "missing")] == [target, got, target-got]
    sizes = ()
    if modulus == 3:
        missing = independent_cycles(generators, edges, following)
        assert len(missing) == 2
        sizes = tuple(len(c) for c in missing)
        assert rank(generators+missing) == got+2
    return target, got, sizes


def partitions(m):
    # Allow empty blocks. A given partition is represented by its
    # sorted triple of bitmasks, including repeated empty blocks.
    columns = {}
    for assignment in product(range(3), repeat=m):
        masks = tuple(sorted(sum(1 << i for i, t in enumerate(assignment) if t == b)
                             for b in range(3)))
        columns[masks] = dict(Counter(masks))
    assert len(columns) == (3**m+3)//6
    assert rank(columns.values()) == 2**m-m
    return len(columns)-2**m+m


def check(engine=None):
    points = set(product(range(3), repeat=2))-{(0, 0)}
    zero_sum = [s for s in combinations(sorted(points), 4)
                if all(sum(v) % 3 == 0 for v in zip(*s))]
    assert len(zero_sum) == 6
    assert all({(-x % 3, -y % 3) for x, y in s} == set(s) for s in zero_sum)
    rows = []
    for modulus in range(1, 6):
        data = nerve(steps(4, modulus), engine) if modulus >= 3 else None
        a, b, sizes = box4(modulus, engine)
        if data:
            assert data[3]-data[4] == a-b
        assert a-b == (2 if modulus == 3 else 0)
        rows.append((modulus, data, a, b, sizes))
    return rows, tuple(partitions(m) for m in range(1, 8))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    data, defects = check(tool)
    for row in data:
        print(row)
    print('partition defects', defects)
