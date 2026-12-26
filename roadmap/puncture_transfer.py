"""Replay PUNCTURE-TRANSFER §§1–5, on coordinates, not arbitrary bundles.

    python3 -IB roadmap/puncture_transfer.py --engine ../Riemann-Encabulator-2

Count and orient the staircase simplices. Compare every signed facet to
subdividing the original boundary, including omitted interior vertices.
Use B9 for the relative boundary image and B10 on the glued interior faces.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import product, permutations
from math import factorial, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stable_flags import apply, load_engine, sign
from two_punctures import faces

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def subdivide(shape, length):
    """Vertex labels are integral barycentric coordinates on the original factors."""
    dims = [len(f)-1 for f in shape]
    cuts = [0]
    for d in dims:
        cuts.append(cuts[-1]+d)
    spans = [1] + [length]*(len(dims)-1)
    sizes = [s for s, d in zip(spans, dims) for _ in range(d)]

    @lru_cache(maxsize=None)
    def vertex(z):
        parts = []
        for j, f in enumerate(shape):
            t = (spans[j],) + tuple(z[cuts[j]:cuts[j+1]]) + (0,)
            v = tuple((index, x-y) for index, x, y in zip(f, t, t[1:]) if x != y)
            if any(w < 0 for _, w in v):
                return None
            parts.append(v)
        return tuple(parts)

    out = {}
    for corner in product(*(range(s) for s in sizes)):
        origin = vertex(corner)
        if origin is None:
            continue
        for perm in permutations(range(len(sizes))):
            z, simplex = list(corner), [origin]
            for i in perm:
                z[i] += 1
                v = vertex(tuple(z))
                if v is None:
                    break
                simplex.append(v)
            else:
                key = tuple(simplex)
                assert key not in out
                out[key] = sign(perm)
    expected = factorial(sum(dims)) // prod(map(factorial, dims))
    assert len(out) == expected*length**sum(dims[1:])
    return out


def verify(shape, length, engine=None):
    coeff = subdivide(shape, length)
    cols = {cell: faces(cell) for cell in coeff}
    actual = apply(cols, coeff)
    expected = Counter()
    offset = 0
    for j, factor in enumerate(shape):
        for facet, s in faces(factor).items():
            lower = shape[:j]+(facet,)+shape[j+1:]
            for cell, a in subdivide(lower, length).items():
                expected[cell] += s*a*(-1)**offset
        offset += len(factor)-1
    assert actual == dict(expected) and all(abs(x) == 1 for x in actual.values())
    if engine:
        rows = set().union(*cols.values())
        following = {row: faces(row) for row in rows}
        report = engine.coverage(sorted(actual), list(cols.values()), following)
        assert [report[k] for k in ("wanted", "covered", "missing")] == [1, 1, 0]
        truncated = list(cols.values())[1:]
        assert engine.coverage(sorted(actual), truncated, following)["missing"] == 1
        outside = rows - actual.keys()
        split = {c: {(c, f): a for f, a in col.items() if f in outside}
                 for c, col in cols.items()}
        glue = {key: {key[1]: 1} for col in split.values() for key in col}
        result = engine.joint_cancellation(split, glue, coeff)
        assert result["status"] == "joint_cancellation_only"
        assert len(result["Hx"]) == 2*len(outside) and not result["GHx"]
        bad = dict(coeff)
        bad[next(iter(bad))] *= -1
        assert engine.joint_cancellation(split, glue, bad)["status"] == "failed_cycle"
    return len(cols), len(actual)


def fibre_replay():
    # Coordinates (u, v, w, a, b), quotient (u, v), last core component w.
    # A shear of the first quotient lift may use both other core components.
    k = range(3)
    domain = set(product(k, repeat=5))
    mixed = {x for x in domain if x[0:2] == x[3:5]}
    low = {x for x in domain if x[0] == 0 and x[1] == x[4]}
    high = {x for x in domain if x[0] == x[3] and x[4] == 0}
    for t, s in product(k, repeat=2):
        # The splitting has first lift (1,t,s), and later lift (0,1,0).
        shifted = {x for x in domain if x[0] == x[3] and x[1] == (x[4]+t*x[3]) % 3}
        assert {(u, v, w, a, (b+t*a) % 3) for u, v, w, a, b in shifted} == mixed
        assert {((u-a) % 3, (v-t*a) % 3, (w-s*a) % 3, a, b)
                for u, v, w, a, b in shifted} == low
        assert {(u, v, w, a, (b-v+t*u) % 3) for u, v, w, a, b in shifted} == high
    # Height order allows adding later vectors to an earlier one.
    for h1, h2 in product(range(-4, 5), repeat=2):
        assert (-h1 >= -h2) == (h1 <= h2)
    assert [4 - 2**j for j in (1, 2)] == [2, 0]


def check(engine=None):
    fibre_replay()
    # The first factor is always O. Use partial flags with skipped indices.
    a = verify(((0, 3), (0, 1, 4), (1, 4)), 2, engine)
    b = verify(((1, 2), (0, 2, 3), (0, 3, 4)), 2)
    c = verify(((0,),) + ((0, 2),)*5, 2)
    d = verify(((0, 1, 2), (0, 1, 2, 4)), 4)
    return a, b, c, d


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"simplices_facets={check(tool)} B9_B10={bool(tool)}")
