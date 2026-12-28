"""One-order elliptic descent, including a change between tied pivots.

    python3 -IB roadmap/strict_grids.py --engine ../Riemann-Encabulator-2

Use exact arithmetic on y^2=x^3+17. Reduction checks simple and disjoint
zeros only. See STRICT-GRIDS.md for the open conditions and scope.
"""
import argparse
from collections import Counter
from itertools import combinations, permutations
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import determinant_links as dl
from determinant_links import norm, parity, pl, rt, scale
from matrix_loops import apply, load_engine, rank

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


ROOTS = ((-2, 3), (2, 5), (4, 9))
PIVOT = (pl.prod((-4, 0, 1), (-4, 1)), ())
N = tuple(range(6))


def inverse_data():
    # The row and column factors, including the weights of the pairing.
    state = 17

    def draw():
        nonlocal state
        state = (state*48271) % rt.P
        return state % 37+1
    a = [[draw() for _ in N] for _ in N]

    def cofactor(i, j):
        r = tuple(t for t in N if t != i)
        s = tuple(t for t in N if t != j)
        return (-1)**(i+j)*sum(parity(p)*prod(a[u][v] for u, v in zip(r, p))
                               for p in permutations(s))
    b = [[cofactor(i, j) for j in N] for i in N]
    d = sum(t*u for t, u in zip(a[0], b[0]))
    assert d and all(all(row) for row in b)
    for i in N:
        for j in N:
            assert sum(t*u for t, u in zip(a[i], b[j])) == d*(i == j)
    return a, b


def entry(u, v):
    # For the two points (x,+/- y), interpolate 2*(+/- y)*f'(x)*u*v.
    # After division by f'(x) the three Lagrange summands are integral.
    z = rt.ZERO
    for i, (x, y) in enumerate(ROOTS):
        assert y*y == x**3+17
        q = (1,)
        for t, _ in ROOTS:
            if x != t:
                q = pl.prod(q, (-t, 1))
        a = u[2*i]*v[2*i]
        b = u[2*i+1]*v[2*i+1]
        z = pl.combine(z, (pl.trim(y*(a-b)*j for j in q),
                           pl.trim((a+b)*j for j in q)), 1)
    assert pl.degree(z) == 5
    return z


def divide(t):
    def div(x):
        a = list(x)
        q = [0]*max(0, len(x)-3)
        for i in reversed(range(len(q))):
            q[i] = a[i+3]
            for j, c in enumerate(PIVOT[0]):
                a[i+j] -= c*q[i]
        assert not any(a)
        return pl.trim(q)
    result = tuple(div(x) for x in t)
    assert rt.times(PIVOT, result) == t
    return result


def minors(x, pivot=PIVOT):
    # Work with the rational frame [pivot*I | x], dividing each
    # determinant by pivot^2 to recover its integral label.
    cols = [tuple(pivot if i == j else rt.ZERO for i in range(3)) for j in range(3)]
    cols += list(zip(*x))
    out = {}
    for idx in combinations(N, 3):
        value = rt.ZERO
        for p in permutations(idx):
            term = rt.times(rt.times(cols[p[0]][0], cols[p[1]][1]), cols[p[2]][2])
            value = pl.combine(value, term, parity(p))
        out[idx] = value
    return out


def checked_labels(x):
    labels = {idx: norm(divide(divide(z))) for idx, z in minors(x).items()}
    assert len(set(labels.values())) == 20
    for f in labels.values():
        if f != norm(PIVOT):
            assert rt.coprime(rt.norm(f), PIVOT[0])
    for a, b in combinations(labels, 2):
        if len(set(a) & set(b)) == 2 and norm(PIVOT) not in (labels[a], labels[b]):
            assert rt.disjoint(labels[a], labels[b])
    return labels


def signed_column(labels):
    col = Counter()
    for a, b in permutations(N, 2):
        r = [j for j in N if j not in (a, b)]
        w = tuple(labels[tuple(sorted((a, r[j], r[k])))] for j, k in dl.EDGES)
        c = (-1)**(a+b-int(a < b))
        dl.signed_word(col, w, c)
        dl.signed_word(col, w[::-1], -c)
    return dl.clean(col)


def grid(t, i, tied):
    rows = [j for j in range(4) if j != i]
    x = [[t[r, c] for c in (4, 5, i)] for r in rows]
    if tied and i != 0:
        assert rows[0] == 0
        x[0][0] = pl.combine(x[0][0], PIVOT, 1)
    labels = checked_labels(x)
    if tied and i != 0:
        # Exchange the first pivot slot with the first outside slot.
        g = x[0][0]
        assert pl.degree(g) == 6
        y = [[PIVOT]+x[0][1:]]
        for a in range(1, 3):
            y.append([scale(x[a][0], -1)] + [
                divide(pl.combine(rt.times(g, x[a][b]), rt.times(x[a][0], x[0][b])))
                for b in (1, 2)])
        assert all(pl.degree(v) < 6 for j, r in enumerate(y) for k, v in enumerate(r) if j or k)
        sigma = (3, 1, 2, 0, 4, 5)
        for idx, z in minors(y, g).items():
            old = tuple(sorted(sigma[j] for j in idx))
            # Compare before division by the changed denominator.
            assert norm(z) == norm(rt.times(rt.times(labels[old], g), g))
    return labels


def run(engine, t, tied):
    cols = {}
    degree_counts = Counter()
    for i in range(4):
        labels = grid(t, i, tied)
        degree_counts.update(map(pl.degree, labels.values()))
        cols[i] = signed_column(labels)

    def height(r):
        return max(map(pl.degree, r))

    def high(col):
        return {r: v for r, v in col.items() if height(r) == 6}
    rows = set().union(*cols.values())
    coeff = {i: (-1)**i for i in cols}
    total = apply(cols, coeff)
    target = high(total)
    ext = {r for r in rows if height(r) == 6} - set(target)
    inside = [high(c) for c in cols.values()]
    assert all(dl.span(r) >= 4 and any(pl.degree(f) == 5 for f in r)
               for r in rows if height(r) == 6)
    if engine:
        assert engine._solve(inside, target) == coeff
        assert engine._solve(list(cols.values()), total) == coeff
        assert engine._solve(list(cols.values()), target) is None
    assert set(map(height, rows)) <= {5, 6}
    r_ext = rank([{r: v for r, v in c.items() if r in ext} for c in inside])
    return (dict(degree_counts), len(target), len(ext), rank(inside), r_ext,
            dict(Counter(height(r) for r in total)))


def six_relation(t, engine):
    cols = {}
    for idx in combinations(N, 3):
        other = tuple(j for j in N if j not in idx)
        x = [[t[i, j] for j in other] for i in idx]
        cols[idx+other] = signed_column(checked_labels(x))
    coeff = {i: parity(i) for i in cols}
    target = apply(cols, coeff)
    rows = set().union(*cols.values())
    top = {r for r in rows if any(pl.degree(f) == 6 for f in r)}
    assert rows-top == set(target)
    assert all(abs(c) == 1 for c in target.values())
    assert all(dl.span(r) == 5 for r in target)
    assert all(dl.span(r) >= 4 for r in top)
    profiles = Counter(tuple(sorted(map(pl.degree, r))) for r in rows)
    assert profiles == {(4, 5, 5, 5, 5, 6): 360,
                        (4, 4, 4, 5, 5, 5): 960, (3, 4, 4, 4, 4, 5): 720}
    high = [{r: c for r, c in col.items() if r in top} for col in cols.values()]
    if engine:
        full = list(cols.values())
        assert engine._solve(full, target) == dict(enumerate(coeff.values()))
        assert all(engine._solve(full[:i]+full[i+1:], target) is None for i in range(len(full)))
    return len(cols), len(top), len(target), rank(high), rank(cols.values())


def check(root=None):
    engine = load_engine(root) if root else None
    a, b = inverse_data()
    t = {(i, j): entry(a[i], b[j]) for i in N for j in N if i != j}
    result = tuple(run(engine, t, tied) for tied in (False, True))
    assert result == (({6: 4, 5: 36, 4: 36, 3: 4}, 96, 24, 4, 3, {5: 336, 6: 96}),
                      ({6: 7, 5: 45, 4: 27, 3: 1}, 156, 24, 4, 3, {5: 276, 6: 156}))
    relation = six_relation(t, engine)
    assert relation == (20, 360, 1680, 19, 20)
    return (*result, relation)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print("order six, strict, tied and the signed relation", check(parser.parse_args().engine))
