"""Exact test of the map from five points to cubic, quadratic and linear symbols.

    .venv/bin/python -B roadmap/w3_elliptic.py
    .venv/bin/python -B roadmap/w3_elliptic.py --full

Compute over Q(y)[theta]/(theta^2-y^3-17), without numerical specializations.
A known six-point boundary tests the map. This does not evaluate a motivic
residue. The negative control omits one face before attempting closure.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from flint import fmpz_poly as Poly
from w3_cube import clean, correct, load_cube

D = Poly([17, 0, 0, 1])


def coords(x):
    return Poly(list(x.r)), Poly(list(x.s))


@dataclass(frozen=True, order=True)
class Direction:
    """The class of r + s theta. Its homogeneous linear form is r U + s T."""
    r: tuple
    s: tuple

    @lru_cache(None)
    def __add__(self, other):
        a, b = coords(self)
        c, d = coords(other)
        return direction(a*c+b*d*D, a*d+b*c)

    @lru_cache(None)
    def __neg__(self):
        a, b = coords(self)
        return direction(a, -b)

    def __sub__(self, other):
        return self + (-other)


def direction(a, b):
    assert a or b
    g = a.gcd(b)
    if (b or a).leading_coefficient() < 0:
        g = -g
    return Direction(tuple(map(int, (a//g).coeffs())), tuple(map(int, (b//g).coeffs())))


ZERO = Direction((1,), ())
B = object()


def determinants(points):
    """None is infinity. Finite coordinates are pairs of polynomials."""
    det = {}
    for i, j in combinations(range(len(points)), 2):
        x, y = points[i], points[j]
        if x is None or y is None:
            assert x != y
            label = ZERO
        else:
            label = direction(x[0]-y[0], x[1]-y[1])
        det[i, j] = det[j, i] = label
    return det


def odd(terms):
    out = Counter()
    for t, w in terms:
        out[t] += Q(w, 2)
        out[-t] -= Q(w, 2)
    return clean(out)


def ratio(det, face):
    """Directions of x, 1-x after normalizing the first three to infinity, 0, 1."""
    i, j, k, l = face
    r = det[l, i] + det[k, j]
    return (det[l, j]+det[k, i]-r, det[l, k]+det[j, i]-r)


def boundary_moment(det, face):
    out = Counter()
    for index in range(5):
        a, b = ratio(det, face[:index]+face[index+1:])
        w = (-1)**index
        out.update(odd(((a, w), (b, -w), (b-a, w))))
    return clean(out)


def cubic(det, face):
    if any(ratio(det, q)[0] == ZERO for q in combinations(face, 4)):
        return None
    i, j, k, l, m = face
    a, c = ratio(det, face[:4])
    b, d = ratio(det, (i, j, k, m))
    z = det[l, m]+det[j, i]+det[k, i]-det[l, i]-det[m, i]-det[k, j]
    return (a, d, b+c), (b, c, a+d), z


@lru_cache(None)
def form(fibre):
    out = [Poly([1])]
    for label in fibre:
        r, s = coords(label)
        out = [v*r+w*s for v, w in zip(out+[Poly()], [Poly()]+out)]
    return out


def check_pencil(P, O, z=None):
    """Verify P - lambda O = mu B ell_z (or mu B in degree 2) over Q(y)."""
    assert not set(P) & set(O)
    p, o = form(P), form(O)
    r, s = coords(z or ZERO)
    expected = [-D*r, -D*s, r, s] if z is not None else [-D, Poly(), Poly([1])]
    for i, j in combinations(range(len(p)), 2):
        h = o[i]*expected[j]-o[j]*expected[i]
        if h:
            l = p[i]*expected[j]-p[j]*expected[i]
            m = o[i]*p[j]-o[j]*p[i]
            assert l and m
            assert all(h*u == l*v+m*w for u, v, w in zip(p, o, expected, strict=True))
            return
    raise AssertionError("dependent forms")


def entry(i, j, k):
    if i == j or ZERO in (i, j, k):
        return None, 0
    if i is B or (j is not B and i < j):
        return (i, j, k), 1
    return (j, i, k), -1


def add_J(out, zeros, poles, ones, weight):
    f = Counter(zeros)
    f.subtract(poles)
    other = Counter(ones)
    other.subtract(poles)
    for i, a in f.items():
        for j, b in other.items():
            for k, c in f.items():
                key, s = entry(i, j, k)
                if s*a*b*c:
                    out[key] += s*a*b*c*weight


def linear_correction(tensor):
    """Eliminate all rational rows by actual triples of distinct points."""
    rem = Counter(tensor)
    assert all(B not in key for key in clean(rem))
    lines = Counter()

    def pivot(i, j, k, row):
        assert len({i, j, k}) == 3
        col = Counter()
        add_J(col, (i,), (j,), (k,), 1)
        assert abs(col[row]) == 1
        w = Q(rem[row], col[row])
        if w:
            lines[i, j, k] += w
            for key, n in col.items():
                rem[key] -= n*w

    for a, b, c in {tuple(sorted(row)) for row in clean(rem) if len(set(row)) == 3}:
        pivot(a, c, b, (b, c, a))
        pivot(b, c, a, (a, c, b))
        assert not rem[a, b, c]
    for i, j, k in list(clean(rem)):
        assert k in (i, j)
        pivot(k, ZERO, j if k == i else i, (i, j, k))
    assert not clean(rem)
    return clean(lines)


def lift(det, face, cube):
    arg = cubic(det, face)
    boundary = boundary_moment(det, face)
    if arg is None:
        assert not boundary
        return None, {}, {}, {}
    P, O, z = arg
    check_pencil(P, O, z)
    edges, m = correct(P, O, z, ZERO, cube)
    assert m == boundary
    rem = Counter()
    add_J(rem, (B, z), P, O, 1)
    for (x, y), w in edges.items():
        check_pencil(x, y)
        add_J(rem, (B,), x, y, -w)
    for t, w in m.items():
        rem[B, t, B] -= w/2
    return arg, edges, linear_correction(rem), m


def evaluate(det, six, cube):
    out = Counter()
    contributions = []
    counts = [0]*3
    for i in range(6):
        face = six[:i]+six[i+1:]
        arg, edges, lines, m = lift(det, face, cube)
        if arg is None:
            continue
        P, O, z = arg
        terms = Counter()
        add_J(terms, (B, z), P, O, 1)
        for (X, Y), w in edges.items():
            add_J(terms, (B,), X, Y, -w)
        for (a, b, c), w in lines.items():
            add_J(terms, (a,), (b,), (c,), -w)
        assert clean(terms) == {(B, t, B): w/2 for t, w in m.items()}
        contributions.append(clean(terms))
        for key, n in clean(terms).items():
            out[key] += (-1)**i*n
        counts[0] += 1
        counts[1] += len(edges)
        counts[2] += len(lines)
    assert not clean(out)
    # Dropping any face with a nonzero moment must break closure.
    for term in contributions:
        if term:
            damaged = Counter(out)
            damaged.subtract(term)
            assert clean(damaged)
    return counts, sum(bool(term) for term in contributions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    points = [None] + [(Poly([x]), Poly([y])) for x, y in
                       [(0, 0), (1, 0), (0, 1), (2, 3), (5, -2), (2, 0)]]
    points.append((Poly([1, 1]), Poly([3, -1])))
    points[5], points[7] = points[7], points[5]
    det = determinants(points)
    cube = load_cube()
    count, broken = evaluate(det, tuple(range(6)), cube)
    assert count[0] == broken == 6, (count, broken)
    print("OK: elliptic boundary", count, "detected omissions", broken)
    if args.full:
        total = 0
        for six in combinations(range(len(points)), 6):
            _, n = evaluate(det, six, cube)
            total += n
        print("OK: all six-subsets, detected omissions", total)
