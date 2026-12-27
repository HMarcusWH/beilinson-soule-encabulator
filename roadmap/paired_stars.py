"""Verify the signed pair coordinates, direct repair and residue prism.

    python3 -IB roadmap/paired_stars.py --engine ../Riemann-Encabulator-2

Use full rational functions on y^2=x^3+17 for the elliptic calculations.
See PAIRED-STARS.md for definitions and scope.
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import odd_star as os
import rank_two as rt
from matrix_loops import apply, combine, load_engine, rank
from shared_faces import parity

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def clean(c):
    return {k: v for k, v in c.items() if v}


def signed(word):
    return tuple(sorted(word)), parity(word) if len(set(word)) == len(word) else 0


def paired(word):
    # The six edges are in lexicographic order 01,02,03,12,13,23.
    pairs = []
    s = 1
    for i in range(3):
        pair, t = signed((word[i], word[5-i]))
        pairs.append(pair)
        s *= t
    key, t = signed(pairs)
    return key, s*t


def expansion(word):
    total = Counter()
    for flips in product(range(2), repeat=3):
        faces = tuple(word[5-i if f else i] for i, f in enumerate(flips))
        key, s = signed(faces)
        total[key] += s*(-1)**sum(flips)
    return clean(total)


def check_word(w):
    # Check all signs, with no restriction that a constant occurs only once.
    edges = dict(zip(os.PAIRS, w))
    key, c = paired(w)
    assert paired(w[::-1]) == (key, -c)
    for p in permutations(range(4)):
        v = tuple(edges[tuple(sorted((p[i], p[j])))] for i, j in os.PAIRS)
        assert paired(v) == (key, c*parity(p))
    out = combine(star(w), star(w[::-1]), -1)
    assert out == expansion(w)
    return out


def star(w):
    col = Counter()
    for i in range(4):
        key, s = signed([x for e, x in zip(os.PAIRS, w) if i in e])
        col[key] += s*(-1)**i
    return clean(col)


def edge(t):
    # Projective function y-t
    return rt.td.normalize(((-t.numerator,), (t.denominator,)))


def affine(w):
    # Produce (1,l_i), l_i affine functions of y, from the six roots.
    a, b, c, f, e, d = w
    assert len(set(w)) == 6
    m, n = (f-a)/(f-b), (e-a)/(e-c)
    lines = ((Q(0), Q(0)), (Q(1), -a), (m, -m*b), (n, -n*c))
    for (i, j), t in zip(os.PAIRS, w):
        u, v = lines[i]
        h, k = lines[j]
        assert u != h and (k-v)/(u-h) == t
    return tuple(map(edge, w))


def oriented(w, size):
    ix = tuple(combinations(range(size), 2))
    labels = dict(zip(ix, w, strict=True))
    images = {}
    for p in permutations(range(size)):
        y = tuple(labels[tuple(sorted((p[i], p[j])))] for i, j in ix)
        assert images.setdefault(y, parity(p)) == parity(p)
    key = min(images)
    return key, images[key]


def cone_boundary(w):
    # Prepend (0,1). Its four incident minors are units.
    ix = tuple(combinations(range(5), 2))
    full = (rt.ONE,)*4+w
    out = Counter()
    for i in range(5):
        face = tuple(x for e, x in zip(ix, full) if i not in e)
        key, s = oriented(face, 4)
        out[0, key] += s*(-1)**i
        key, s = signed([x for e, x in zip(ix, full) if i in e])
        out[1, key] += s*(-1)**i
    return clean(out)


def cycle(engine):
    # Two pencils with a common composite y^2 + 1/y^2.
    cols, coeff, target, cones = {}, {}, Counter(), {}
    for h in range(2):
        groups = []
        for z in map(Q, (2, 3, 5)):
            a, b, c, d = z, -z, 1/z, -1/z
            groups.append(((a, b), (c, d)) if h == 0 else ((a, c), (b, d)))
        for mask in product(range(2), repeat=3):
            pairs = [g[i] for g, i in zip(groups, mask)]
            assert all((a+b == 0 if not h else a*b == 1) for a, b in pairs)
            word = tuple(a for a, _ in pairs)+tuple(b for _, b in reversed(pairs))
            w = affine(word)
            assert all(rt.norm(x) for x in w)
            # Opposite y-values have the same x-norm. Test disjointness
            # directly by the determinant of their affine coefficients.
            assert all(a[0]*d[0] != b[0]*c[0]
                       for (a, b), (c, d) in combinations(w, 2))
            j = len(cols)
            cols[j] = check_word(w)
            coeff[j] = (-1)**(h+sum(mask))
            for dual in (False, True):
                face = affine(word[::-1]) if dual else w
                key, s = oriented(face, 4)
                target[0, key] += s*coeff[j]*(-1)**dual
                cones[key] = cone_boundary(key)
    target = clean(target)
    assert len(target) == len(cones) == 32
    for (_, key), c in target.items():
        w = tuple(rt.td.normalize((a, tuple(-t for t in b))) for a, b in key)
        inv, s = oriented(w, 4)
        assert target[0, inv] == -s*c
    assert not apply(cols, coeff)
    assert apply(cones, {k: c for (_, k), c in target.items()}) == target
    ranks = tuple(rank(list(cols.values())[i:j]) for i, j in ((0, 8), (8, 16), (0, 16)))
    assert ranks == (8, 8, 15)
    exterior = set().union(*cones.values())-set(target)
    if engine:
        assert engine.rank(cols.values()) == 15
        sol = engine._solve(list(cones.values()), target)
        assert sol and {list(cones)[j]: z for j, z in sol.items()} == {
            k: c for (_, k), c in target.items()}
        assert engine._solve(list(cones.values())[1:], target) is None
    return ranks, len(target), len(exterior)


def exceptional_cones():
    # Coordinates are (1, m*y+b), with None for the cone point.
    # Work in actual ordered vector lists modulo constants, so no
    # classification by edge labels is needed on constant faces.
    def wedge(t):
        values = []
        for i, j in combinations(t, 2):
            if i is None or j is None or i[0] == j[0]:
                values.append(rt.ONE)
            else:
                values.append(edge(Q(i[1]-j[1], j[0]-i[0])))
        return values

    def constant(t):
        return all(x == rt.ONE for x in wedge(t))

    def cone(t):
        return () if None in t or constant(t) else (None,)+t

    def add(out, t, s):
        if t and not constant(t):
            order = sorted(range(len(t)), key=lambda i: (t[i] is not None, t[i]))
            out[tuple(t[i] for i in order)] += s*parity(order)

    cases = ((None, (0, 0), (1, -1), (3, -5)),
             ((0, 0), (0, 1), (0, 3), (1, -1)))
    for t in cases:
        for p in permutations(t):
            out = Counter()
            h = cone(p)
            add(out, p, -1)
            for i in range(len(h)):
                add(out, h[:i]+h[i+1:], (-1)**i)
            for i in range(len(p)):
                add(out, cone(p[:i]+p[i+1:]), (-1)**i)
            assert not clean(out)
            check_word(wedge(p))
    return len(cases)*24


def prism():
    # Projective columns on two fibres, using ratios at the second to
    # the first. The remaining common translation divides by the least.
    def place(total, word, c):
        key, s = signed(word)
        total[tuple(a/key[0] for a in key)] += s*c

    def delta(word):
        col = Counter()
        for i in range(len(word)):
            place(col, word[:i]+word[i+1:], (-1)**i)
        return clean(col)

    def verify(u, v):
        one = Q(1)
        # f, with its endpoints in positions 0 and 1, contributes these
        # two translated stars to evaluation of the cone.
        y = Counter()
        place(y, (one,)+v, -1)
        place(y, (one,)+tuple(u*x for x in v), 1)
        faces = Counter()
        for i in range(3):
            word = (one, 1/u)+v[:i]+v[i+1:]
            place(faces, word, (-1)**i)
        assert combine(delta((one, 1/u)+v), faces, -1) == clean(y)
        return len(clean(y))

    return tuple(verify(Q(u), tuple(map(Q, v))) for u, v in (
        (2, (3, 5, 7)), (1, (3, 5, 7)), (2, (1, 3, 5)), (2, (3, 3, 7))))


def fibres(engine):
    # f = x^6-1 on the elliptic curve. Number roots by j mod 6
    # and choose a square root of 17+(-1)^j once per parity.
    roots = tuple(product(range(6), range(2)))
    assert all(17+(-1)**j for j, _ in roots)
    def partition(key):
        return tuple(tuple(r for r in roots if key(r) == z)
                     for z in sorted(set(map(key, roots))))

    x = partition(lambda r: r[0])
    y = partition(lambda r: (r[0] % 2, r[1]))
    h = partition(lambda r: r[0] % 2)

    def average(partition, a):
        return {r: Q(sum(a[s] for s in b), len(b)) for b in partition for r in b}

    for r in roots:
        a = {s: int(r == s) for s in roots}
        assert average(x, average(y, a)) == average(y, average(x, a)) == average(h, a)

    def basis(partition):
        # Three independent prime directions on every block, with
        # the reference point eliminated by subtracting its value.
        return [{(s, a): 1 for s in b}
                for b in partition if roots[0] not in b for a in range(3)]

    def third(partition):
        ans = []
        for triple in combinations(basis(partition), 3):
            col = Counter()
            for terms in product(*triple):
                key, s = signed(terms)
                col[key] += s
            ans.append(clean(col))
        return ans

    a, b, common = map(third, (x, y, h))
    assert len(common) == 1
    sizes = len(a), len(b), len(common), rank(a+b)
    assert sizes == (455, 84, 1, 538)
    assert rank(a+common) == len(a) and rank(b+common) == len(b)
    if engine:
        assert engine.rank(a+b) == 538
        for seq in (a, b):
            sol = engine._solve(seq, common[0])
            assert sol and apply(dict(enumerate(seq)), sol) == common[0]
    return sizes


def check(root=None):
    engine = load_engine(root) if root else None
    for w in ((0, 0, 0, 1, 2, 3), (0, 0, 1, 0, 2, 3), (0, 2, 3, 4, 5, 0)):
        check_word(w)
    return cycle(engine), exceptional_cones(), prism(), fibres(engine)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print('pencil ranks, target, exterior, exceptional cones, prism and fibres', check(parser.parse_args().engine))
