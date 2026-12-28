"""Check the differential ranks in ITERATED-GRIDS.md by good reduction.

    python3 -IB roadmap/grid_tangents.py

All minors and derivatives on y^2=x^3+17 use integers. Full ranks
modulo a prime give lower bounds in characteristic zero.
"""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rank_two as rt
from determinant_links import norm, pl, rank, scale

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def basis(order):
    for j in range(order+1):
        if j != 1:
            k = j % 2
            t = (0,)*((j-3*k)//2)+(1,)
            yield ((), t) if k else (t, ())


def mod_rank(columns):
    pivots = {}
    for column in columns:
        v = [x % rt.P for x in column]
        for j in sorted(pivots):
            if v[j]:
                v = [(x-v[j]*a) % rt.P for x, a in zip(v, pivots[j])]
        if any(v):
            j = next(i for i, t in enumerate(v) if t)
            inv = pow(v[j], -1, rt.P)
            pivots[j] = [t*inv % rt.P for t in v]
    return len(pivots)


def sample(orders):
    state = 17
    def draw(order):
        nonlocal state
        x = rt.ZERO
        for t in basis(order):
            state = (state*48271) % rt.P
            x = pl.combine(x, scale(t, state % 37-18), 1)
        return x
    cols = [[draw(order) for _ in range(5)] for order in orders]

    @lru_cache(None)
    def det(indices, rows):
        if not rows:
            return rt.ONE
        x = rt.ZERO
        for j, i in enumerate(indices):
            child = det(indices[:j]+indices[j+1:], rows[1:])
            x = pl.combine(x, rt.times(cols[i][rows[0]], child), (-1)**j)
        return x

    rows = tuple(range(5))

    def test(prefix, keep):
        slots = [prefix+s for s in combinations(keep, 5-len(prefix))]
        labels = [det(s, rows) for s in slots]
        b = max(map(pl.degree, labels))
        for i, j in combinations(range(len(slots)), 2):
            if len(set(slots[i]) & set(slots[j])) == 4:
                assert rt.disjoint(norm(labels[i]), norm(labels[j]))

        def coefficients(f):
            a, c = f
            assert pl.degree(f) <= b
            for j in range(b+1):
                if j == 1:
                    continue
                v, offset = (a, 0) if not j % 2 else (c, 3)
                i = (j-offset)//2
                yield v[i] if i < len(v) else 0

        def derivative(s, i, r, t):
            if i not in s:
                return rt.ZERO
            j = s.index(i)
            f = det(s[:j]+s[j+1:], rows[:r]+rows[r+1:])
            return scale(rt.times(f, t), (-1)**(j+r))

        # Fixing a projective plane is measured by subtracting the
        # rank on all leading coefficients. This removes scaling too.
        jac = []
        for i in prefix+keep:
            for r in rows:
                for t in basis(orders[i]):
                    jac.append([x for s in slots for x in coefficients(derivative(s, i, r, t))])
        leading = [v[b-1::b] for v in jac]
        top = rank([dict(enumerate(x)) for x in leading])
        assert mod_rank(leading) == top
        relative = mod_rank(jac)-top
        p = 5-len(prefix)
        assert relative == b*len(keep)-p*(len(keep)-p)-1
        return b, top, relative
    return test


def check():
    group = sample((4,)*7)((0, 1, 2), (3, 4, 5, 6))
    face = sample((4,)*5+(3,)*3)
    all_slots = tuple(range(2, 8))
    grid = face((0, 1), all_slots)
    children = [face((0, 1, i), tuple(z for z in all_slots if z not in (i, j)))
                for i, j in ((2, 5), (5, 2), (2, 3), (5, 6))]
    return group, grid, tuple(children)


if __name__ == '__main__':
    print("height, leading rank, relative rank", check())
