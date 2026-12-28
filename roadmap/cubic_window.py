"""BS111. From the root run .venv/bin/python -B roadmap/cubic_window.py
[--full] [--engine /path/to/RE2]. Exact rational functions on y^2=x^3-x+1.
Check the top cubic differential before translation and odd projection.
"""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path
import runpy

import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")

SF = runpy.run_path(str(Path(__file__).with_name("split_fillings.py")))
x = sp.Symbol("x")


def poly(a):
    return sp.Poly(a, x, domain=sp.QQ)


E = poly(x**3-x+1)


def line(a, b=0):
    return poly(a), poly(b)


def mul(t, u):
    a, b = t
    c, d = u
    return a*c+E*b*d, a*d+b*c


def sub(t, u):
    return t[0]-u[0], t[1]-u[1]


def norm(t):
    return t[0]**2-E*t[1]**2


def degree(u, v):
    """Degree in x of Norm(u-Tv) after removing its content in Q[x]."""
    a, b, c = norm(u), norm(v), norm(sub(u, v))
    return max(a.degree(), b.degree(), c.degree()) - a.gcd(b).gcd(c).degree()


def key(t, q):
    """Canonical coefficients of (A+By)/C with monic C."""
    a, b = mul(t, (q[0], -q[1]))
    c = norm(q)
    assert c and any(t) and t != q
    g = a.gcd(b).gcd(c)
    A, B, C = [j.exquo(g) for j in (a, b, c)]
    return tuple(tuple(i/C.LC() for i in j.all_coeffs()) for j in (A, B, C))


def point(k):
    a, b, c = [sp.Poly.from_list(list(map(sp.Rational, t)), gens=x, domain=sp.QQ) for t in k]
    return (a, b), (c, poly(0))


BASE = [(line(1), line(0)), (line(0), line(1)), (line(1), line(1)), (line(x), line(1))]


def grid(n, extend):
    slots = range(-n, n+1)
    pairs = [(a, b) for a in slots for b in slots if b and a+b]
    if extend:
        pairs += [(a, b) for a in slots for b in slots if a and not b*(a+b)]
    return BASE + [(line((a+b)*x-1, 1), line(a*x+b)) for a, b in pairs]


def faces(t):
    return [(t[:i]+t[i+1:], (-1)**i) for i in range(len(t))]


def labels(pool):
    """Recover all 24 orderings from the six anharmonic values."""
    @lru_cache(None)
    def det(i, j):
        a, b = pool[i]
        c, d = pool[j]
        return sub(mul(a, d), mul(b, c))

    def ratio(a, b, c, d):
        return mul(det(a, c), det(b, d)), mul(det(a, d), det(b, c))

    cubic, coords = {}, {}
    actions = None
    for row in combinations(range(len(pool)), 4):
        u, v = ratio(*row)
        h = degree(u, v)
        if h > 3:
            continue
        z = sub(v, u)
        variants = [key(t, q) for t, q in
                    ((u, v), (v, u), (z, v), (v, z), (u, sub(u, v)), (sub(u, v), u))]
        if actions is None and h:
            assert len(set(variants)) == 6
            actions = {}
            for p in permutations(range(4)):
                j = variants.index(key(*ratio(*(row[i] for i in p))))
                assert SF["parity"](p) == (1, -1, -1, 1, -1, 1)[j]
                actions[p] = j
        if actions is None:
            for t in permutations(row):
                coords[t] = key(*ratio(*t))
        else:
            for p, j in actions.items():
                coords[tuple(row[i] for i in p)] = variants[j]
        if h == 3:
            cubic[row] = min((coords[t], SF["parity"](t)) for t in permutations(row))
        else:
            assert h in (0, 2)
            cubic[row] = None
    return cubic, coords


def orbit(coords, t):
    # The first three points fix a frame. Keep signs on both remaining entries.
    return min(((coords[u[:4]], coords[u[:3]+u[4:]]), SF["parity"](u))
               for u in permutations(t))


def next_row(cubic, t):
    out = {}
    for q, sign in faces(t):
        if cubic[q]:
            lab, h = cubic[q]
            SF["axpy"](out, {lab: sign*h})
    return out


# Each slot is a cross-ratio of four grid indices or a literal (A,B,C).
# Coefficients in a literal are in descending powers. These are witnesses,
# independently evaluated below, not assumptions about a rank or incidence.
A = ((1, 0), (1,), (1, -1))
B = (("-1/2", -1, -1, -2), ("3/2", 3), (1, -10, 14, -5))
C = ((1, 0, 2), (-3,), (1, -9, 5))
D = ((-4, -3), (3,), (1, -3, 0))
F = (("-1/2", -2, "1/2"), (2,), (1, -2, -3))
EXTRA = [
    ((7, 0, 2, 3), (19, 13, 16, 0), (16, 0, 2, 13)),
    ((9, 3, 2, 0), (13, 3, 2, 0), (19, 3, 2, 17)),
    ((4, 3, 0, 2), (19, 13, 0, 2), (8, 3, 0, 2)),
    ((14, 8, 3, 2), (8, 0, 2, 3), (16, 9, 3, 2)),
    ((14, 8, 7, 9), (19, 13, 9, 16), (19, 0, 9, 2)),
    ((16, 8, 2, 3), (16, 0, 2, 3), (19, 17, 2, 3)),
    ((16, 8, 7, 9), (19, 0, 2, 16), (19, 13, 9, 16)),
    ((19, 3, 0, 2), (13, 11, 0, 2), (13, 3, 0, 2)),
    ((18, 8, 0, 2), (18, 3, 0, 2), (18, 8, 5, 2)),
    ((18, 5, 3, 6), (18, 5, 8, 2), (18, 0, 3, 2)),
    ((17, 8, 12, 2), (12, 2, 1, 8), (18, 12, 3, 17)),
    ((14, 3, 2, 0), (10, 3, 2, 0), (14, 1, 2, 0)),
    ((16, 0, 2, 3), (16, 7, 9, 3), (19, 3, 16, 18)),
    ((14, 10, 11, 3), A, (3, 1, 2, 0)),
    ((14, 10, 11, 3), A, (14, 7, 9, 3)),
    ((19, 16, 18, 3), B, C),
    ((19, 16, 18, 3), C, (16, 0, 3, 1)),
    ((14, 3, 8, 0), (14, 11, 1, 0), (19, 0, 9, 13)),
    ((16, 0, 8, 3), (13, 1, 0, 3), (16, 13, 9, 3)),
    ((18, 3, 8, 0), D, (19, 8, 3, 18)),
    ((18, 8, 3, 2), F, (18, 8, 7, 11)),
]


def extra_column(data, coords, images, rows):
    six = BASE[:3]+[point(coords[s] if len(s) == 4 else s) for s in data]
    cubic, local = labels(six)
    assert len(cubic) == 15
    column = {}
    for t, i in faces(tuple(range(6))):
        if not any(cubic[q] for q, _ in faces(t)):
            continue
        k, s = orbit(local, t)
        if k not in images:
            q = (len(images),)  # singleton labels for exterior coordinates
            images[k] = (q, s)
            rows[q] = next_row(cubic, t)
        q, sign = images[k]
        SF["axpy"](column, {q: sign*s*i})
    return column


# Six-term family in the 20-point grid at t = -2. Lists stay in this
# order for all t. In particular at t = 2 one must reorient the lists.
Z = [
    (1, (2, 3, 5, 6, 8)),
    (-1, (0, 4, 6, 8, 15)),
    (-1, (0, 3, 4, 6, 8)),
    (1, (0, 2, 6, 8, 15)),
    (-1, (0, 2, 3, 6, 8)),
    (1, (0, 2, 3, 6, 12)),
]


def specialize(t):
    return {4: (t, t), 5: (t, -1), 6: (t, 1)}


def endpoint(t):
    pairs = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if b and a+b]
    rename = {i: 4+pairs.index(v) for i, v in specialize(t).items()}
    z = {}
    for c, w in Z:
        u = tuple(rename.get(i, i) for i in w)
        SF["axpy"](z, {tuple(sorted(u)): c*SF["parity"](u)})
    return z


def family():
    """Generic verification over Q(t), with no choice of a numerical t."""
    t = sp.Symbol("t")
    ring = sp.QQ.frac_field(t)

    def form(a, b=0):
        return sp.Poly(a, x, domain=ring), sp.Poly(b, x, domain=ring)

    pool = dict(enumerate(grid(2, False)))
    for i, (a, b) in specialize(t).items():
        pool[i] = (form((a+b)*x-1, 1), form(a*x+b))

    @lru_cache(None)
    def det(i, j):
        a, b = pool[i]
        c, d = pool[j]
        v = sub(mul(a, d), mul(b, c))
        assert any(v)
        return v

    # Equality after an anharmonic transformation is a polynomial identity.
    representatives = []
    remaining = {}
    counts = {0: 0, 2: 0, 3: 0}
    for coeff, w in Z:
        for (a, b, c, d), sign in faces(w):
            u = mul(det(a, c), det(b, d))
            v = mul(det(a, d), det(b, c))
            h = degree(u, v)
            counts[h] += 1
            if h < 3:
                continue
            for j, (s, q) in enumerate(representatives):
                z = sub(q, s)
                variants = [(s, q, 1), (q, s, -1), (z, q, -1), (q, z, 1),
                            (s, sub(s, q), -1), (sub(s, q), s, 1)]
                hit = [e for p, r, e in variants if not any(sub(mul(u, r), mul(v, p)))]
                if hit:
                    assert len(hit) == 1
                    SF["axpy"](remaining, {j: coeff*sign*hit[0]})
                    break
            else:
                SF["axpy"](remaining, {len(representatives): coeff*sign})
                representatives.append((u, v))
    assert not remaining
    return counts, len(representatives)



def check(n=1, extend=False, checker=None):
    pool = grid(n, extend)
    ids = range(len(pool))
    cubic, coords = labels(pool)
    rows, lower = {}, set()
    for t in combinations(ids, 5):
        d = faces(t)
        if not all(q in cubic for q, _ in d):
            continue
        if any(cubic[q] for q, _ in d):
            rows[t] = next_row(cubic, t)
        else:
            lower.add(t)
    inside = list(rows)
    columns = []
    for t in combinations(ids, 6):
        d = faces(t)
        if all(q in rows or q in lower for q, _ in d):
            col = {q: a for q, a in d if q in rows}
            if col:
                columns.append(col)
    stages = [len(columns)]
    images = {}
    for t in inside:
        k, h = orbit(coords, t)
        if k not in images:
            images[k] = (t, h)
        else:
            u, q = images[k]
            columns.append({t: 1, u: -q*h})
    stages.append(len(columns))
    if n == 2 and not extend:
        columns += [extra_column(data, coords, images, rows) for data in EXTRA]
        stages.append(len(columns))
        assert family() == ({0: 1, 2: 13, 3: 16}, 8)
        left, right = endpoint(-2), endpoint(2)
        assert not SF["combine"](rows, left) and not SF["combine"](rows, right)
        if checker:
            assert checker["_solve"](columns, left) is None
            y = checker["_solve"](columns, right)
            assert y and SF["combine"](columns, y) == right
        SF["axpy"](left, right, -1)
        columns.append(left)
        stages.append(len(columns))
    assert all(not SF["combine"](rows, col) for col in columns)
    if checker:
        return [checker["coverage"](inside, columns[:j], rows) for j in stages]
    assert n == 1 and not extend

    def rank(cols):
        matrix = dict(enumerate(cols))
        return len(cols) - sum(1 for _ in SF["cycles"](matrix, matrix))

    return len(inside)-rank(list(rows.values())), tuple(rank(columns[:j]) for j in stages)


if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--engine", type=Path)
    args = ap.parse_args()
    if args.full and not args.engine:
        ap.error("--full requires --engine")
    checker = SF["engine"](args.engine) if args.engine else None
    print(check(checker=checker))
    if args.full:
        print(check(1, True, checker))
        result = check(2, False, checker)
        assert [row["missing"] for row in result] == [73, 9, 1, 0]
        assert result[-1] == dict(inside=667, outside=23, columns=232, rank_W=459,
                                  rank_A=221, rank_out=13, wanted=208, covered=208, missing=0)
        print(result)
