"""Two marked vertices, a cone and two rank-two fillings over Q.

    python3 -IB roadmap/rank_two.py --engine ../Riemann-Encabulator-2

See RANK-TWO.md. Check all signed tuples and Plücker identities in
the elliptic example. Use modular tests only for nonvanishings.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import terminal_differential as td
from matrix_loops import apply, combine, load_engine, rank
from plucker_reduction import degree, plus, prod, times, trim
from shared_faces import omit, parity, sign

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


P = 2147483647
POOL = tuple(range(6))
APEX = -1
ZERO = ((), ())
ONE = ((1,), ())


def vectors():
    # A fixed integral list. Six vertices, their first marks, their
    # second marks. Each lift has an extra constant coordinate.
    state = 17

    def draw():
        nonlocal state
        state = 48271*state % P
        return state % 37-18

    cols = {APEX: (ZERO,)*5+(ONE,)}
    for j in range(18):
        cols[j] = tuple((trim((draw(), draw())), trim((draw(),))) for _ in range(5))
        cols[j] += ((trim((draw(),)), ()),)
    return cols


COLUMNS = vectors()


@lru_cache(None)
def minor(ordered):
    if not ordered:
        return ONE
    ans = ZERO
    for j, t in enumerate(ordered):
        a = COLUMNS[t][len(ordered)-1]
        if a != ZERO:
            term = times(a, minor(omit(ordered, t)))
            ans = td.pl.combine(ans, term, (-1)**(len(ordered)-1+j))
    return ans


def full(t):
    assert len(set(t)) == len(t) == 6
    return td.scale(minor(tuple(sorted(t))), parity(t))


def det(t):
    # For five original columns use the extra coordinate vector last.
    return td.normalize(full(t+(APEX,) if len(t) == 5 else t))


def remainder(a, b):
    a = list(a)
    inv = pow(b[-1], -1, P)
    while len(a) >= len(b):
        mult = a[-1]*inv % P
        offset = len(a)-len(b)
        for i, t in enumerate(b):
            a[offset+i] = (a[offset+i]-mult*t) % P
        a.pop()
        while a and not a[-1]:
            a.pop()
    return tuple(a)


def coprime(a, b):
    a, b = trim(x % P for x in a), trim(x % P for x in b)
    while b:
        a, b = b, remainder(a, b)
    return len(a) == 1


@lru_cache(None)
def norm(pair):
    a, b = pair
    f = plus(prod(a, a), prod(td.pd.CURVE, prod(b, b)), -1)
    assert len(f) == degree(pair)+1 and f[-1] % P
    assert coprime(f, b) and coprime(f, tuple(i*x for i, x in enumerate(f) if i))
    return f


@lru_cache(None)
def disjoint(a, b):
    return coprime(norm(a), norm(b))


def add_to(c, word, coefficient):
    key = tuple(sorted(word))
    assert all(disjoint(a, b) for a, b in combinations(key, 2))
    c[key] += coefficient*parity(word)
    if not c[key]:
        del c[key]


def boundary(x):
    out = Counter()
    for word, c in x.items():
        for j in word:
            add_to(out, omit(word, j), c*sign(word, j))
    return dict(out)


def star(t, i):
    return (det(t),)+tuple(det(omit(t, j)+(i+6,)) for j in t if i != j)


def gamma(base, cols):
    # Project by base. Signed complementary minors form a two-row
    # Plücker array up to a single overall unit.
    idx = tuple(range(len(cols)))
    assert len(base) == 2 and len(idx) in (5, 6)
    p = {}
    for i, j in combinations(idx, 2):
        t = base+tuple(cols[l] for l in idx if l not in (i, j))
        p[i, j] = td.scale(full(t+(APEX,) if len(t) == 5 else t), (-1)**(i+j))
    for i, j, k, l in combinations(idx, 4):
        assert td.pl.combine(times(p[i, j], p[k, l]), times(p[i, k], p[j, l])) == td.scale(
            times(p[i, l], p[j, k]), -1)
    out = Counter()
    for i in idx:
        word = tuple(td.normalize(p[min(i, j), max(i, j)]) for j in omit(idx, i))
        add_to(out, word, sign(idx, i))
    assert len(out) == len(idx)
    return dict(out)


def marks(chain):
    y, columns, weights = Counter(), {}, {}
    for t, c in chain.items():
        ordinary = omit(t, APEX)
        for i in ordinary:
            a = c*sign(t, i)
            add_to(y, star(t, i), a)
            key = t, i, i
            columns[key] = gamma((i, i+6), (i+12,)+omit(t, i))
            weights[key] = a
        for i, j in combinations(ordinary, 2):
            key = t, i, j
            columns[key] = gamma((i, j), (j+6, i+6)+omit(omit(t, i), j))
            weights[key] = -c*sign(t, i)*sign(omit(t, i), j)
    return dict(y), columns, weights


def verify_columns(target, cols, coeffs, engine):
    assert apply(cols, coeffs) == target
    assert not boundary(target)
    rows = sorted(set().union(*cols.values()))
    nxt = {k: boundary({k: 1}) for k in rows}
    assert all(not apply(nxt, c) for c in cols.values())
    inside = sorted(target)
    outside = set(rows)-set(inside)
    r = rank(cols.values())
    s = rank([{i: a for i, a in col.items() if i in outside} for col in cols.values()])
    assert r == len(cols) and r-s == 1 and all(coeffs.values())
    if engine:
        result = engine.coverage(inside, list(cols.values()), nxt)
        assert result['covered'] == r-s and result['outside'] == len(outside)
        broken = dict(next(iter(cols.values())))
        broken[next(iter(broken))] *= -1
        try:
            engine.coverage(inside, [broken], nxt)
        except engine.Rejected:
            pass
        else:
            raise AssertionError('Reversed sign accepted')
    return len(cols), len(rows), r, s, r-s, len(inside)-rank([nxt[k] for k in inside])


def incidence(x, y, target, short_cols):
    # Compute the actual support of every mark, not just its indices.
    groups = {(t, i): frozenset(star(t, i)) for t in x for i in t}
    assert len(set(groups.values())) == 30
    assert {frozenset(t) for t in y} == set(groups.values())
    assert {frozenset(t) for t in target} == {
        a-{v} for a in groups.values() for v in a}
    for (t, i), (u, j) in combinations(groups, 2):
        meet = groups[t, i] & groups[u, j]
        if t == u:
            assert meet == {det(t)}
        elif i == j:
            face = tuple(k for k in t if k in u)
            assert meet == {det(face+(i+6,))}
        else:
            assert not meet
    for t in x:
        f = det(t)
        words = [frozenset(key) for key in target if f in key]
        assert len(words) == 20
        # Words sharing f and a second label must have the same center
        # if each label comes from just one edge of a common pool.
        sizes = []
        while words:
            component = [words.pop()]
            for a in component:
                for b in words[:]:
                    if len(a & b) > 1:
                        words.remove(b)
                        component.append(b)
            sizes.append(len(component))
        assert sizes == [4]*5
        assert all(sum(subset) != 10 for l in range(6) for subset in combinations(sizes, l))
    for j, c in short_cols.items():
        assert len(c) == 30 and len(set(c) & set(target)) == 25
        assert set(c) - set(target) == {
            tuple(sorted(det(omit(POOL, b)) for b in omit(omit(POOL, j), a)))
            for a in omit(POOL, j)}


def check(root=None):
    assert all(P % a for a in range(2, 46341))
    engine = load_engine(root) if root else None
    x = {omit(POOL, j): sign(POOL, j) for j in POOL}
    y, w, weights = marks(x)
    target = boundary(y)
    assert target == apply(w, weights)
    # First filling, using the given five-dimensional simplex before
    # adjoining an apex. Verify the discarded boundary explicitly.
    short = {i: gamma((i, APEX), (i+6,)+omit(POOL, i)) for i in POOL}
    coeffs = {i: sign(POOL, i) for i in POOL}
    all_minors = Counter()
    add_to(all_minors, tuple(det(omit(POOL, j)) for j in POOL), 1)
    assert apply(short, coeffs) == combine(y, boundary(all_minors), 1)
    short_cols = {i: boundary(c) for i, c in short.items()}
    incidence(x, y, target, short_cols)
    a = verify_columns(target, short_cols, coeffs, engine)
    # Second filling, using the stabilized simplex and the ordinary
    # marks of its closed union with the cone on its boundary.
    closed = {(APEX,)+t: c for t, c in x.items()}
    closed[POOL] = -1
    big, z, signs = marks(closed)
    assert boundary(big) == combine(y, apply(z, signs), 1)
    long_cols = {i: boundary(c) for i, c in z.items()}
    b = verify_columns(target, long_cols, {i: -v for i, v in signs.items()}, engine)
    assert len(y) == 30 and len(target) == 150 and len(w) == 90
    assert a == (6, 165, 6, 5, 1, 30) and b == (111, 1740, 111, 110, 1, 30)
    return len(y), len(target), a, b


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print('words, target, two fillings', check(parser.parse_args().engine))
