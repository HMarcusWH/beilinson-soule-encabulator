"""Classify five-torsion concurrency and lift every surviving direction.

    .venv/bin/python -B roadmap/elliptic_torsion.py --classify --engine
    .venv/bin/python -B roadmap/elliptic_torsion.py

By default replay the exceptional nine-row calculation only. --classify
covers all smooth curves by exact determinants. --engine additionally
requests the native Encabulator ranks. See TORSION-REDUCTION.md.
"""

import argparse
from collections import Counter, defaultdict
from functools import reduce
from itertools import combinations, combinations_with_replacement, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

import encabulator
from elliptic_marked import ZERO, coordinates, orbit
from elliptic_quartic import disjoint, keys, matrix, omit, ordered, sign
from flint import fmpq_poly as P
from flint import fmpz_mat

U = P([0, 1])


class C(tuple):
    """Polynomials in u with coefficients in Q[z]/(1+z+z^2+z^3+z^4)."""

    def __new__(cls, x):
        if isinstance(x, C):
            return x
        if isinstance(x, tuple):
            return tuple.__new__(cls, x)
        return tuple.__new__(cls, (P(x), P(), P(), P()))

    def __add__(a, b):
        b = C(b)
        return C((a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3]))

    __radd__ = __add__

    def __neg__(a):
        return C((-a[0], -a[1], -a[2], -a[3]))

    def __sub__(a, b):
        return a + -C(b)

    def __rsub__(a, b):
        return -a + b

    def __mul__(self, other):
        a, b, c, d = self
        e, f, g, h = C(other)
        t = b * h + c * g + d * f
        return C(
            (
                a * e + c * h + d * g - t,
                a * f + b * e + d * h - t,
                a * g + b * f + c * e - t,
                a * h + b * g + c * f + d * e - t,
            )
        )

    __rmul__ = __mul__

    def __pow__(self, n):
        r = C(1)
        for _ in range(n):
            r = r * self
        return r

    def sigma(self, i):
        a, b, c, d = self
        if i == 2:
            return C((a - c, d - c, b - c, -c))
        if i == 4:
            return C((a - b, -b, d - b, c - b))
        raise ValueError

    def rat(self):
        assert not any(self[1:])
        return self[0]

    def norm(self):
        a = self * self.sigma(4)
        return (a * a.sigma(2)).rat()

    def __truediv__(a, b):
        b = C(b)
        s = b.sigma(4)
        x = s * (b * s).sigma(2)
        d = (b * x).rat()
        q = C(tuple(y // d for y in a * x))
        assert q * b == a
        return q

    def degree(self):
        return max(p.degree() for p in self)

    def __bool__(self):
        return any(self)


def add(x, y):
    return 5 * ((x // 5 + y // 5) % 5) + (x + y) % 5


def neg(x):
    return 5 * ((-(x // 5)) % 5) + (-x) % 5


def total(q):
    r = 0
    for x in q:
        r = add(r, x)
    return r


def shift(x):
    return add(x, x)


def translate(row, t):
    return ordered(add(x, t) for x in row)


def center(q):
    m = total(q[0])
    assert all(total(row) == m for row in q)
    return tuple(translate(row, neg(shift(m))) for row in q)


def canonical(q, extra=None):
    m = total(q[0])
    q = center(q)
    rev = tuple(ordered(neg(x) for x in row) for row in q)
    a, b = ordered(q), ordered(rev)
    if extra is not None:
        z = add(extra, neg(shift(m)))
        a, b = (a, z), (b, neg(z))
    s, t = sign(q), -sign(rev)
    if a == b and s != t:
        return a, 0
    return (a, s) if a <= b else (b, t)


def lines():
    z = C((P(), P([1]), P(), P()))
    assert z**5 == C(1)
    u = C(U)
    e = z + z**4
    F = u**5 + 1
    B = e**5 * u**5 + (-1 - e) ** 5
    assert B * B + 11 * B * F - F * F == -125 * u**5
    a, b, c = B + F, B * F, B * F * F
    L = [u - z**i * (1 + z) ** 2 for i in range(4)]
    R = [u + z**i for i in range(5)]
    X = -(e**4) * L[0] * L[1] * L[2] * L[3] * R[1] ** 2 * R[2] * R[3] * R[4] ** 2
    Y = e**7 * L[0] ** 2 * L[1] ** 2 * L[2] ** 2 * L[3] * R[1] ** 3 * R[2] * R[3] ** 2 * R[4] ** 2

    def check(pt):
        x, y = pt
        assert y * y + a * x * y + c * y == x**3 + b * x * x

    def chord(A, D):
        x, y = A
        v, w = D
        if x == v:
            assert y == w
            return (3 * x * x + 2 * b * x - a * y) / (2 * y + a * x + c)
        return (w - y) / (v - x)

    def inverse(A):
        x, y = A
        return x, -y - a * x - c

    def plus(A, D):
        if not A or not D:
            return D or A
        if A == inverse(D):
            return None
        m = chord(A, D)
        x, y = A
        t = m * m + a * m - b - x - D[0]
        return inverse((t, m * (t - x) + y))

    def cyc(A):
        check(A)
        D = plus(A, A)
        assert plus(D, A) == inverse(D)
        return None, A, D, inverse(D), inverse(A)

    pts = [plus(x, y) for x in cyc((C(0), C(0))) for y in cyc((X, Y))]
    assert len(pts) == 25 and all(pts[i] != pts[j] for i, j in combinations(range(25), 2))
    for pt in pts[1:]:
        check(pt)
    out = {}
    for q in combinations_with_replacement(range(25), 3):
        if total(q):
            continue
        x, y, _ = q
        if not x:
            row = (C(0), C(0), C(1)) if not y else (C(1), C(0), -pts[y][0])
        else:
            r, s = pts[x]
            m = chord(pts[x], pts[y])
            row = (m, C(-1), s - r * m)
        out[q] = row
    assert len(out) == 117
    return out


def determinant(a, b, c):
    return sum(a[i] * (b[i - 1] * c[i - 2] - b[i - 2] * c[i - 1]) for i in range(3))


def inverse(q):
    return ordered(ordered(neg(y) for y in row) for row in q)


def templates():
    # 40 representatives of the universal switch orbit, ignoring signs.
    basis, _, _ = coordinates(orbit())
    rows = []
    for q in basis:
        m = sum(q[0], ZERO)
        rows.extend([list(a - m - m) for row in q for a in row])
    assert len(rows) == 360
    return fmpz_mat(rows)


def family(q, forms):
    points = fmpz_mat([list(divmod(y, 5)) for row in q for y in row[:2]])
    images = [5 * (int(a) % 5) + int(b) % 5 for a, b in (forms * points).tolist()]
    triples = set()
    for i in range(0, len(images), 9):
        r = ordered(ordered(images[j : j + 3]) for j in range(i, i + 9, 3))
        triples.add(min(r, inverse(r)))
    assert q in triples
    return triples


def blocks():
    L = lines()
    all_q = {q for q in combinations(L, 3) if disjoint(q) and q <= inverse(q)}
    assert len(all_q) == 45852
    forms = templates()
    while all_q:
        q = next(iter(all_q))
        group = family(q, forms)
        assert group <= all_q
        all_q -= group
        yield determinant(*(L[row] for row in q)), group


def tags(d, bound, cut, pows, z):
    """Separate all roots over Q(z) by an exact change of coordinate."""
    assert d and d.degree() < len(pows)
    f = sum((C(tuple(P([p[i]]) for p in d)) * pows[i] for i in range(d.degree() + 1)), C(0))
    a = f.sigma(4)
    adj = a * (f * a).sigma(2)
    h = (f * adj).rat()
    assert h
    # At every norm root exactly one conjugate vanishes. Check this even
    # for roots on the excluded divisor, before throwing away any factors.
    assert reduce(P.gcd, adj, h).degree() == 0
    common = cut.gcd(h)
    if common.degree() > 0:
        assert all(not x % common for x in adj * bound)
        while common.degree() > 0:
            h = h // common
            common = common.gcd(h)
    for p, _ in h.factor()[1]:
        i = next(i for i in range(4) if adj[i] % p)
        g, inv, _ = adj[i].xgcd(p)
        assert g == 1
        root = ((z * adj)[i] * inv) % p
        assert not (root**4 + root**3 + root**2 + root + 1) % p
        assert not sum(c * root**j for j, c in enumerate(f)) % p
        yield tuple(p.coeffs()), tuple(root.coeffs())


def plans(triples):
    groups = defaultdict(set)
    for q in triples:
        for i in range(3):
            groups[omit(q, i)].update(q)
    pencils = {ordered(rows) for rows in groups.values()}
    assert all(disjoint(q) for q in pencils)
    assert triples == {q for p in pencils for q in combinations(p, 3)}
    return pencils


def pairs(q, marks):
    return tuple(omit(row, row.index(x)) for row, x in zip(q, marks, strict=True))


def complete(X, m):
    return tuple(ordered(pair + (add(m, neg(total(pair))),)) for pair in X)


def deletion(q, value, out):
    for i in range(len(q)):
        r, s = canonical(omit(q, i))
        out[r] += s * value * (-1) ** i


T = (
    (0, 0, 0),
    (1, 10, 19),
    (2, 8, 20),
    (3, 5, 22),
    (4, 11, 15),
    (6, 7, 17),
    (9, 12, 14),
    (13, 23, 24),
    (16, 18, 21),
)


def change(q, h):
    return tuple(ordered(h[t] for t in row) for row in q)


def linear_maps():
    for x, y in product(range(1, 25), repeat=2):
        if (x % 5 * (y // 5) - x // 5 * (y % 5)) % 5:
            yield [total([x] * (i // 5) + [y] * (i % 5)) for i in range(25)]


def classify():
    z = C((P(), P([1]), P(), P()))
    v = C(U) + 7 * z
    pows = [C(1)]
    for _ in range(20):
        pows.append(v * pows[-1])
    e = z + z**4
    bound = v * (v**5 + 1) * (e**5 * v**5 + (-1 - e) ** 5)
    cut = bound.norm()
    assert cut.degree() == 44 and cut.gcd(cut.derivative()).degree() == 0
    cases = defaultdict(set)
    count = 0
    for d, group in blocks():
        for key in tags(d, bound, cut, pows, z):
            cases[key].update(group)
        count += 1
    assert (count, len(cases)) == (3536, 3022)
    print("switch orbits", count, "root cases", len(cases))
    sizes = Counter()
    large = set()
    for group in cases.values():
        pencils = plans(group | {inverse(q) for q in group})
        sizes.update(map(len, pencils))
        assert sum(len(q) == 9 for q in pencils) <= 1
        for q in pencils:
            if len(q) == 3:
                continue
            if len(q) == 4:
                vec = Counter()
                deletion(q, 1, vec)
                assert not any(vec.values())
            else:
                assert len(q) == 9
                large.add(q)
    print("pencils by size", sorted(sizes.items()))
    assert sizes[4] == 480 and sizes[9] == 10
    assert len(large) == 10
    assert large == {ordered(change(T, h)) for h in linear_maps()}
    return sizes


# Each tuple gives coefficient, indices of four fibres, and one mark on each.
SEEDS = (
    (
        (1, (1, 2, 5, 6), (1, 2, 17, 14)),
        (-1, (1, 2, 3, 7), (1, 2, 22, 13)),
        (-1, (0, 1, 3, 7), (0, 10, 3, 24)),
    ),
    (
        (1, (1, 2, 6, 7), (1, 8, 9, 24)),
        (-1, (0, 1, 4, 6), (0, 1, 11, 12)),
        (-1, (1, 2, 5, 8), (19, 2, 6, 16)),
        (1, (1, 2, 3, 6), (19, 8, 3, 14)),
        (1, (0, 1, 4, 5), (0, 10, 11, 7)),
        (-1, (1, 2, 4, 6), (10, 2, 4, 14)),
    ),
)


def lift(seed, h):
    """Expand a sum of pentads. Keep all auxiliary rows irrespective of support."""
    col, extra = Counter(), Counter()
    for weight, indices, marks in seed:
        q = change([T[i] for i in indices], h)
        v = tuple(h[t] for t in marks)
        assert all(r in row for r, row in zip(v, q, strict=True))
        assert disjoint(q) and set(map(total, q)) == {0}
        X = pairs(q, v)
        M = neg(total(v))
        assert all(neg(r) != M for r in v)
        deletion(q, weight, col)
        for i, r in enumerate(v):
            m = add(M, r)
            tri = complete(omit(X, i), m)
            assert disjoint(tri) and not any(r in f for f in tri)
            row, s = canonical(tri)
            col[row] += s * weight * (-1) ** (i + 3)
            for k in range(3):
                row, s = canonical(omit(tri, k), r)
                extra[row] += s * weight * (-1) ** (i + k)
    assert not any(extra.values()), "uncancelled auxiliary row"
    return col


def switched(q):
    col = Counter()
    for marks in product(*q):
        r, s = canonical(complete(pairs(q, marks), neg(total(marks))))
        col[r] += s
    return col


def quick(engine=False):
    """Replay the nine-fibre proof in the complete signed coordinates."""
    group = [h for h in linear_maps() if ordered(change(T, h)) == T]
    assert len(group) == 48
    try:
        lift(SEEDS[0][1:], group[0])
    except AssertionError as exc:
        assert str(exc) == "uncancelled auxiliary row"
    else:
        raise AssertionError("dropped term accepted")
    D = []
    for q in combinations(T, 4):
        col = Counter()
        deletion(q, 1, col)
        D.append(col)
    S = []
    for seed, n in zip(SEEDS, (8, 12), strict=True):
        for h in group:
            col = lift(seed, h)
            if matrix(S + [col], keys(S + [col])).rank() > len(S):
                S.append(col)
        assert len(S) == n
    basis = keys(D)
    assert set(keys(S)) <= set(basis)
    d, s, ds = (matrix(x, basis) for x in (D, S, D + S))
    first = [switched(q) for q in basis]
    cache = {q: switched(q) for q in keys(first)}
    proj = []
    for q, col in zip(basis, first, strict=True):
        v = Counter({q: -9})
        for row, x in col.items():
            if x:
                for k, y in cache[row].items():
                    v[k] += x * y
        proj.append(v)
    p = matrix(proj, keys(proj))
    assert (p * s).is_zero()
    results = []
    for v in (d, p * d, s, ds):
        rank = v.rank()
        if engine:
            assert encabulator.rank(v.tolist(), v.ncols())["rank"] == rank
        results.append(rank)
    assert results == [28, 16, 12, 28]
    print("five-torsion ranks", results, "lifts", 8 * 3 + 4 * 6)
    return tuple(results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classify", action="store_true")
    parser.add_argument("--engine", action="store_true")
    args = parser.parse_args()
    if args.classify:
        classify()
    quick(args.engine)
