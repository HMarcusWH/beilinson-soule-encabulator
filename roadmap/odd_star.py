"""Stable flag duality and the two sign projections in STAR-DUALITY.md.

    python3 -IB roadmap/odd_star.py --full --engine ../Riemann-Encabulator-2

Use actual signed prefix determinants over a prime field. In the elliptic
example retain entire functions up to constants, both outgoing maps and
all exterior rows. Use RE2 to recover the finite difference and the repair.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rank_two as rt
import star_kernel as sk
from matrix_loops import apply, combine, load_engine, rank
from shared_faces import omit, parity, sign

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


P = rt.P
S = 5
NODES = (1, 3, 5, 8, 13)
PAIRS = tuple(combinations(range(4), 2))


def finite_differences(engine):
    for n in range(4, 13):
        r = range(1, n+1)
        coeff = {j: (-1)**(n-j)*comb(n+1, n-j) for j in r}
        moments = {j: {a: j**a for a in r} for j in r}
        expected = {a: (-1)**(n+a) for a in r}
        assert apply(moments, coeff) == expected
        # The complete-block multiplicity at each of the residual ranks.
        mult = {j: {h: comb(n+j-h, n) for h in r if j >= h} for j in r}
        assert apply(mult, coeff) == {n: 1}
        if engine:
            assert engine.rank(moments.values()) == n
            y = engine._solve(list(moments.values()), expected)
            assert {j+1: c for j, c in y.items()} == coeff
    return n-3


def det(cols):
    # Input by columns. Row reduction on the transpose.
    a = [list(c) for c in cols]
    out = 1
    for j in range(len(a)):
        i = next((k for k in range(j, len(a)) if a[k][j] % P), None)
        if i is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            out = -out
        out = out*a[j][j] % P
        inv = pow(a[j][j], -1, P)
        for k in range(j+1, len(a)):
            q = a[k][j]*inv % P
            if q:
                for l in range(j+1, len(a)):
                    a[k][l] = (a[k][l]-q*a[j][l]) % P
    return out


def frames():
    state = 283

    def draw():
        nonlocal state
        state = 48271*state % P
        return state % 257

    return tuple(tuple(tuple(draw() for _ in range(S)) for _ in range(S)) for _ in NODES)


def reverse_dual(g):
    inv = pow(det(g), -1, P)
    dual = tuple(tuple(((-1)**(i+j)*inv*det(
        [c[:j]+c[j+1:] for l, c in enumerate(g) if i != l])) % P
        for j in range(S)) for i in reversed(range(S)))
    for i, x in enumerate(g):
        for j, y in enumerate(dual):
            assert sum(a*b for a, b in zip(x, y)) % P == int(i+j == S-1)
    return dual


G = frames()
DG = tuple(map(reverse_dual, G))


@lru_cache(None)
def jets(r, i, j):
    # Hasse derivatives of the rational normal curve, tensored with G_i.
    w = tuple(comb(h, j)*pow(NODES[i], h-j, P) % P if h >= j else 0
              for h in range(r))
    return tuple(tuple(u*v % P for u in w for v in x) for x in G[i])


@lru_cache(None)
def prefix(r, a):
    return det([jets(r, i, h//S)[h % S] for i, b in enumerate(a) for h in range(b)])


def compositions(total, size):
    if size == 1:
        yield (total,)
    else:
        for i in range(total+1):
            for t in compositions(total-i, size-1):
                yield (i,)+t


def factor(r, a):
    c = tuple(x//S for x in a)
    b = tuple(x % S for x in a)
    t = r-sum(c)
    assert sum(b) == S*t
    val = prefix(t, b)
    for i, x in enumerate(NODES):
        val = val*pow(det(G[i]), c[i], P) % P
        for j, y in enumerate(NODES):
            if i < j:
                val = val*(-1)**(S*b[i]*c[j])*pow(y-x, S*c[i]*c[j], P) % P
            if i != j:
                val = val*pow(x-y, b[i]*c[j], P) % P
    return val


def dual_ratio(a):
    # Compare complementary minors of the 20 by 25 matrix with the
    # five-dimensional kernel obtained directly from the dual frames.
    used = sum(i*S+j for i, h in enumerate(a) for j in range(h))
    reverse = sum(comb(S-h, 2) for h in a)
    cols = []
    for i, x in enumerate(NODES):
        scale = pow(prod(x-y for y in NODES if x != y), -1, P)
        cols.extend(tuple(scale*t % P for t in col) for col in DG[i][:S-a[i]])
    return (-1)**(used+reverse)*prefix(4, a)*pow(det(cols), -1, P) % P


def check_jets(full):
    assert all(P % a for a in range(2, 46341))
    counts, ratios = [], set()
    for r in range(1, 5):
        count = 0
        for j, a in enumerate(compositions(S*r, len(NODES))):
            dual = r == 4 and max(a) <= S
            if not full and not dual and j % 79:
                continue
            assert prefix(r, a) == factor(r, a) != 0
            if dual:
                ratios.add(dual_ratio(a))
            count += 1
        counts.append(count)
    assert len(ratios) == 1 and 0 not in ratios
    if full:
        assert counts == [comb(S*r+4, 4) for r in range(1, 5)]
    return tuple(counts)


@lru_cache(None)
def function(s, inverse):
    a, b = sk.label(s)
    return rt.td.normalize((a, tuple(-t for t in b))) if inverse else (a, b)


def row(base, r, dual, inverse):
    # Six complete minor labels. The Gale operation uses the opposite pair.
    assert len(base) == 3 and len(r) == 4
    edges = {}
    for i, j in PAIRS:
        chosen = tuple(t for l, t in enumerate(r) if ((l in (i, j)) == dual))
        edges[i, j] = function(tuple(sorted(base+chosen)), inverse)
    assert len(set(edges.values())) == 6
    at = [tuple(sorted(x for ij, x in edges.items() if i in ij)) for i in range(4)]
    order = sorted(range(4), key=at.__getitem__)
    word = tuple(edges[tuple(sorted((order[i], order[j])))] for i, j in PAIRS)
    return word, parity(order)


def project(x, complementary_sign=-1):
    out = Counter()
    for (b, r), c in x.items():
        for dual in (False, True):
            for inverse in (False, True):
                key, s = row(b, r, dual, inverse)
                out[key] += c*s*(-1)**inverse*complementary_sign**dual
    return {k: c for k, c in out.items() if c}


def mixed_column(t):
    # Project in rank three, then delete, for the configuration and its
    # Gale dual. Check the two orders even before taking the odd part.
    b, r = t
    out = Counter()
    for i in r:
        for j in omit(r, i):
            c = sign(r, i)*sign(omit(r, i), j)
            rest = omit(omit(r, i), j)
            for inverse in (False, True):
                for dual in (False, True):
                    # Dualizing the six slots interchanges which of the
                    # two omitted slots is retained in every determinant.
                    k, s = row(b+((i if dual else j),), rest, dual, inverse)
                    out[k] += c*s*(-1)**inverse
    return {k: c for k, c in out.items() if c}


def next_maps(key):
    out = {}
    for op in (0, 1):
        col = Counter()
        for i in range(4):
            words = tuple(f for pair, f in zip(PAIRS, key) if (i in pair) == bool(op))
            # For a triangle the determinant omitting slot j occurs in
            # reverse edge order. The three entries give one minus sign.
            rt.add_to(col, words, (-1)**(i+1-op))
        out.update({(op, k): c for k, c in col.items()})
    return out


def opposite_pairs():
    # Projective edge labels on (1,0), (0,1), (f,g), (g+shift,u).
    f, g, u = ((1, 1), (1,)), ((5, 2), (3,)), ((7, 3), (5,))
    sizes = []
    for shift in (0, 1):
        h = ((5+shift, 2), (3,))
        last = rt.td.pl.combine(rt.times(f, u), rt.times(g, h))
        word = [rt.td.normalize(z) for z in (rt.ONE, g, u, f, h, last)]
        assert all(rt.norm(z) for z in word)
        assert all(rt.disjoint(word[i], word[j]) for i, j in combinations(range(6), 2)
                   if i+j != 5)
        ans = Counter()
        for dual in (False, True):
            for inverse in (False, True):
                w = list(reversed(word)) if dual else word
                if inverse:
                    w = [rt.td.normalize((a, tuple(-t for t in b))) for a, b in w]
                edges = dict(zip(PAIRS, w))
                images = {}
                for p in permutations(range(4)):
                    key = tuple(edges[tuple(sorted((p[i], p[j])))] for i, j in PAIRS)
                    assert images.setdefault(key, parity(p)) == parity(p)
                ans[min(images)] += images[min(images)]*(-1)**(dual+inverse)
        sizes.append(sum(bool(x) for x in ans.values()))
    assert sizes == [0, 4]
    return tuple(sizes)


def elliptic(engine):
    pool = rt.POOL
    x = {omit(pool, i): sign(pool, i) for i in pool}
    v = sk.d(sk.marks(x, 2, 6))
    t = sk.marks({pool: 1}, 2, 6)
    assert sk.d(sk.D(t)) == v
    sk.admissible(t)
    cols = {k: mixed_column(k) for k in t}
    for k in t:
        assert cols[k] == project(sk.d(sk.D({k: 1})))
    y = project(v)
    assert y and apply(cols, t) == y
    assert project(v, 1) != y
    rows = set().union(*cols.values())
    # Test the retained rows in PAIRED-STARS §7. Independent leading
    # coefficients at orders 15 through 12 give functions of orders
    # 15 and 14, and exclude a constant vector in the generic row plane.
    for word in rows:
        assert all(rt.degree(z) == 15 for z in word)
        assert rank([{j: x for j, x in enumerate((b[6], a[7], b[5], a[6]))}
                     for a, b in word]) == 4
    nxt = {k: next_maps(k) for k in rows}
    assert all(not apply(nxt, col) for col in cols.values())
    exterior = rows-set(y)
    if engine:
        result = engine.coverage(sorted(y), list(cols.values()), nxt)
        assert result["covered"] == 1 and result["rank_A"] == len(cols)
        sol = engine._solve(list(cols.values()), y)
        assert sol and {list(t)[j]: z for j, z in sol.items()} == t
        assert engine._solve(list(cols.values()), project(v, 1)) is None
        assert engine._solve(list(cols.values())[1:], y) is None
    else:
        assert rank(cols.values()) == len(t)
        assert rank([{k: c for k, c in col.items() if k in exterior}
                     for col in cols.values()]) == len(t)-1
    return len(y), len(exterior), len(cols)


def check(root=None, full=False):
    engine = load_engine(root) if root else None
    return finite_differences(engine), check_jets(full), opposite_pairs(), elliptic(engine)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    print('degrees, prefixes, opposite pairs, elliptic target/exterior/columns',
          check(args.engine, args.full))
