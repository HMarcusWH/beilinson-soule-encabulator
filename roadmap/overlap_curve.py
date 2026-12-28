"""Full elliptic replay of the rank-ten flag prism in FLAG-OVERLAPS.md.

    .venv/bin/python -IB roadmap/overlap_curve.py --engine ../Riemann-Encabulator-2

Use integral affine functions on y^2=x^3+17. Norm degrees, coprimalities
and nonzero minors are certified by good reduction. All signs are integral.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys
from flint import nmod_poly, nmod_mat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flag_overlaps import (axpy, cell, load_engine, prefixes, prism,
                           six_facets, skip, transport)

from source_torus import Q, last as tail_boundary, left, parity

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


P = 2305843009213693951


def poly(*c):
    return nmod_poly(list(c), P)


CUBIC = poly(17, 0, 0, 1)
ZERO = poly(), poly()
ONE = poly(1), poly()


def add(a, b, t):
    return a[0]+t*b[0], a[1]+t*b[1]


def times(a, b):
    return a[0]*b[0]+CUBIC*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def draw(active, moving):
    seed = 449
    def coefficient():
        nonlocal seed
        seed = 48271*seed % 2147483647
        return seed % 97 + 1
    columns = {}
    for colour in range(6):
        for long in (0, 1):
            for j in range(1, 5+long):
                v = []
                for i in range(10):
                    scale = colour+2 if i < active else 1
                    a = scale*coefficient()
                    if i < 4 and not long:
                        v.append((poly(a), poly()))
                    else:
                        v.append((poly(a, scale*coefficient()), poly(scale*coefficient())))
                columns[2*colour+long, j] = v
    if moving:
        # Use the same ordinary endpoint throughout. Multiply the auxiliary
        # constant top frame by S [[I,y I],[0,I]] in the exterior-square block.
        assert active == 4
        for flag in range(0, 12, 2):
            left = [[coefficient() for j in range(4)] for i in range(4)]
            for j in range(1, 5):
                v = columns[flag, j]
                base = [int(x[0][0]) for x in v[:4]]
                for i, row in enumerate(left):
                    v[i] = (poly(sum(u*w for u, w in zip(row, base))),
                            poly(row[0]*base[2]+row[1]*base[3]))
    return columns


COL = {}
MOVING = False


@lru_cache(None)
def top(cols):
    if not cols:
        return ONE
    out = ZERO
    r = len(cols)-1
    for i, col in enumerate(cols):
        out = add(out, times(COL[col][r], top(skip(cols, i))), (-1)**(r+i))
    return out


@lru_cache(None)
def functional(flags):
    q = poly(1)
    for i in flags:
        q *= poly(-i-1, 1)
    assert q.degree() == 5
    return tuple(map(int, q.coeffs()))


@lru_cache(None)
def last(flags, col):
    out = ZERO
    for i, c in enumerate(functional(flags)):
        out = add(out, COL[col][4+i], c)
    return out


@lru_cache(None)
def determinant(layers):
    # Eliminate the first columns d_i=(0;1,t,...,t^5), t=i+1.
    flags = tuple(i for i, _ in layers)
    extras = tuple((i, j) for i, n in layers for j in range(1, n))
    assert len(extras)+len(flags) == 10 and len(set(flags)) == len(flags)
    def height(entries):
        counts = Counter(i for i, j in entries)
        return sum(n if i % 2 else min(n, 4-n) if MOVING else 0
                   for i, n in counts.items())
    if len(flags) == 6:
        f = top(extras)
        degree = 3*height(extras)
    else:
        assert len(flags) == 5
        f = ZERO
        for j, col in enumerate(extras):
            f = add(f, times(last(flags, col), top(skip(extras, j))), (-1)**j)
        degree = 3*(1+max(height(skip(extras, j)) for j in range(5)))
    c, d = f
    n = c*c-CUBIC*d*d
    assert n.degree() == degree, (layers, n.degree(), degree)
    assert n.gcd(n.derivative()).is_one() and n.gcd(d).is_one()
    return c, d, n


def normalized(v):
    assert not v.is_zero()
    return tuple(map(int, (v*pow(int(v.leading_coefficient()), -1, P)).coeffs()))


def residue_test(f, other, marked, terminal):
    c, d, n = f
    residue = [(u*d-v*c) % n for u, v, _ in other]
    width = n.degree()
    assert width > 0 and all(not v.is_zero() for v in residue)
    if terminal:
        # Exact proportionality follows from the constant 4-by-5 matrix.
        # Its every four-column minor must be nonzero.
        active = [normalized(r) for r, k in zip(residue, marked) if k]
        assert len(active) >= 2 and len(set(active)) == 1
    else:
        assert nmod_mat([[int(p[i]) for i in range(width)] for p in residue], P).rank() == 5
        # No two ordered ratios of distinct columns are projectively equal.
        products = {normalized((u*v) % n) for u, v in combinations_with_replacement(residue, 2)}
        assert len(products) == 15


def remove(flags, p, i):
    return tuple((f, 1+n-int(i == j)) for j, (f, n) in enumerate(zip(flags, p))
                 if i != j or n)


class FunctionLift:
    """Build d = -boundary of the cofactor lists, on formal determinant labels.

    Each nonunit square has its own label even if other functions coincide.
    Sending labels to actual functions is a chain map on the used sublists.
    All units have the same label. Record projections independently of d.
    """
    def __init__(self):
        self.ids = {}
        self.d = {}
        self.pointed = {}
        self.x = {}
        self.projected = {}
        self.evals = 0

    def add(self, keys, det, p, flags, c):
        ids = tuple(self.ids.setdefault(v if f[2].degree() else (), len(self.ids))
                    for v, f in zip(keys, det))
        # Keep formal zero rows too, to check cancellation before simplifying.
        for i, v in enumerate(keys):
            if det[i][2].degree() == 0:
                continue
            weight = c*(-1)**i
            # At the omitted determinant the other minors are the marked
            # kernel entries. On a positive face the i-th slot was projected.
            # Its deletion signs here are positions in the five retained slots.
            for j, b in enumerate(skip(flags, i)):
                removed = tuple(sorted((flags[i], b))) if p[i] else (b,)
                axpy(self.projected, {(v, removed): 1}, weight*(-1)**j)

        if len(set(ids)) < 6:
            # At least two constant entries. Every nonconstant projected
            # face is zero by repeated columns. Other faces are units.
            assert sum(f[2].degree() == 0 for f in det) >= 2
            return
        self.evals += 1
        for i, v in enumerate(keys):
            weight = c*(-1)**i
            tail = skip(ids, i)
            word = Q(ids[i], tail)
            axpy(self.pointed, word, weight)
            axpy(self.d, {tuple(sorted(tail)): parity(tail)}, -weight)
            if det[i][2].degree() == 0:
                continue
            if not p[i] and all(t % 2 for t, _ in v):
                axpy(self.x, word, weight)

    def verify(self, expected, moving):
        boundary, iota = {}, {}
        for t, c in self.d.items():
            for i, b in enumerate(t):
                axpy(boundary, {skip(t, i): 1}, c*(-1)**i)
                axpy(iota, {(b, skip(t, i)): 1}, c*(-1)**i)
        assert not boundary and iota == self.pointed and not left(iota)
        assert not tail_boundary(iota) and not tail_boundary(self.x)
        correction = axpy(dict(iota), self.x, -1)
        assert not tail_boundary(correction)
        assert left(correction) == {k: -v for k, v in left(self.x).items()}
        # The two lists have residues from the same six coefficients.
        # All positive faces cancel already on pairs of omitted slots.
        assert all(len(removed) == 1 for v, removed in self.projected)
        target = {}
        for (v, marker), c in expected.items():
            assert marker == -1
            if not moving and v[0][0] % 2 == 0:
                # Verified proportionality of two marked entries in verify().
                continue
            for j, (b, _) in enumerate(v):
                axpy(target, {(v, (b,)): 1}, c*(-1)**j)
        projection = {k: a for k, a in self.projected.items()
                      if moving or any(i % 2 for i, _ in k[0])}
        assert projection == target
        assert len(target) == 5*(756+726*moving)
        return (self.evals, len(self.d), len(iota), len(correction), len(left(self.x)))


def verify(engine=None, active=4, moving=False):
    global MOVING
    MOVING = moving
    COL.clear()
    COL.update(draw(active, moving))
    for fn in (top, last, determinant):
        fn.cache_clear()
    source = six_facets()
    assert transport(source, engine) == (6, 30, 84, 12)
    cells = [(tuple(2*i+long for (i, long), _ in eta), sign*c)
             for word, c in source.items() for eta, sign in prism(word)]
    assert len(set(flags for flags, _ in cells)) == len(cells)
    raw, expected, seen, exposed = {}, {}, set(), {}
    counts = Counter()
    survivors = set()
    lift = FunctionLift()
    for flags, c in cells:
        short = sum(i % 2 == 0 for i in flags)
        assert tuple(i % 2 for i in flags) == (0,)*short+(1,)*(6-short)
        ev, de, pairs, _ = cell(5, 5, short, engine)
        counts["evaluations"] += ev
        counts["deletions"] += de
        counts["paired"] += pairs
        for p in prefixes(5, 6):
            if max(p[:short]) >= 5:
                continue
            keys = tuple(remove(flags, p, i) for i in range(6))
            det = tuple(map(determinant, keys))
            assert all(a[2].gcd(b[2]).is_one() for a, b in combinations(det, 2))
            counts["checked lists"] += 1
            lift.add(keys, det, p, flags, c)
            for i, v in enumerate(keys):
                # Before any row identification keep the full prefix and the
                # projected slot (if one was removed after a positive prefix).
                axpy(raw, {(v, flags[i] if p[i] else -1): 1}, c*(-1)**i)
                if p[i] or len({j % 2 for j, _ in v}) != 1:
                    continue
                terminal = v[0][0] % 2 == 0
                if terminal and moving:
                    if all(skip(p, i)):
                        residue_test(det[i], skip(det, i), skip(p, i), False)
                        survivors.add(normalized(det[i][2]))
                    continue
                residue_test(det[i], skip(det, i), skip(p, i), terminal)
                if terminal:
                    cols = tuple((b, j) for b, l in v for j in range(1, l))
                    assert all(top(skip(cols, j))[0].degree() == 0 for j in range(5))
                else:
                    line = normalized(det[i][2])
                    assert line not in seen
                    seen.add(line)
                    exposed[v, -1] = c*(-1)**i
        for p in prefixes(4, 6):
            v = tuple(zip(flags, (j+1 for j in p)))
            f = determinant(v)
            for i in range(6):
                if i < short and p[i] == 4:
                    assert f[2].degree() == 0
                    counts["unit"] += 1
                else:
                    axpy(raw, {(v, flags[i]): 1}, -c*(-1)**i)
    # Construct the endpoints again without using the interior incidence.
    for word, c in source.items():
        for long in (0, 1):
            for p in prefixes(5, 5):
                if not long and max(p) == 5:
                    continue
                v = tuple((2*i+long, j+1) for (i, _), j in zip(word, p))
                expected[v, -1] = c*(2*long-1)
    assert raw == expected
    assert exposed == {k: v for k, v in expected.items() if k[0][0][0] % 2}
    assert counts["checked lists"] == counts["evaluations"]
    assert len(exposed) == len(seen) == 756 and len(raw)-len(exposed) == 726
    if moving:
        labels = Counter(normalized(determinant(v)[2]) for v, _ in raw)
        assert len(survivors) == 6 and all(labels[f] == 1 for f in survivors)
    print("lists, d, iota, correction, L", lift.verify(expected, moving), flush=True)
    return (len(exposed), len(raw)-len(exposed), counts["evaluations"], counts["deletions"],
            counts["paired"], counts["unit"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    engine = load_engine(args.engine) if args.engine else None
    tests = [(4, False)]
    if args.full:
        tests += [(1, False), (2, False), (4, True)]
    for active, moving in tests:
        result = verify(engine, active, moving)
        assert result == (756, 726, 7470, 3780, 22590, 90)
        print("active", active, "moving", moving,
              "ordinary, terminal, evaluations, deletions, paired, units", result, flush=True)
