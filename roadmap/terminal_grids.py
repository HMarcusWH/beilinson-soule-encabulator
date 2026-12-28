"""Compare D6 and the order-six mixed kernel on actual elliptic data.

    python3 -IB roadmap/terminal_grids.py --engine ../Riemann-Encabulator-2

Use the six-point pairing from strict_grids. Keep rational orientation
and all projected rows, before inversion and complementary signs.
"""
import argparse
from collections import Counter
from itertools import combinations, permutations
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grid_blocks as gb
from grid_blocks import N, PIVOT, apply, dl, load_engine, norm, parity, pl, rt, scale, sg


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def leading(x):
    assert pl.degree(x) <= 5
    return x[1][1] if len(x[1]) == 2 else 0


def erase(q, pivot):
    # Work in the ordered slots throughout. Restore the opposite label too.
    u = dict(q)
    for i in pivot:
        for j in range(4):
            if j in pivot:
                continue
            idx, sign = gb.exchange(pivot, i, j)
            c, d = leading(u[pivot]), sign*leading(u[idx])
            if not d:
                continue
            common = gcd(c, d)
            c, d = c//common, d//common
            for k in q:
                if j not in k:
                    continue
                u[k] = scale(u[k], c)
                if i not in k:
                    other, s = gb.exchange(k, j, i)
                    u[k] = pl.combine(u[k], u[other], -s*d)
    return {k: norm(x) for k, x in u.items()}


def rectangle(g, x):
    # A unique pivot and the single replacements determine the opposite
    # label by evaluating at one pivot zero and applying the Pluecker rule.
    assert len({z for r in x for z in r}) == 4
    return min(((norm(g), tuple(x[i][j] for i in rows for j in cols)),
                parity(rows)*parity(cols))
               for rows in permutations(range(2)) for cols in permutations(range(2)))


def projected(m, lookup):
    out = Counter()
    for a, b in permutations(N, 2):
        rem = [i for i in N if i not in (a, b)]
        q = {}
        for i, j in dl.EDGES:
            idx = (a, rem[i], rem[j])
            q[i, j] = scale(m[tuple(sorted(idx))], parity(idx))
        if max(map(pl.degree, q.values())) != 5:
            continue
        for piv, g in q.items():
            if pl.degree(g) != 5:
                continue
            u = erase(q, piv)
            other = tuple(k for k in range(4) if k not in piv)
            x = [[u[gb.exchange(piv, r, c)[0]] for c in other] for r in piv]
            key, s = rectangle(g, x)
            assert lookup.setdefault(key, u[other]) == u[other]
            out[key] += s*parity(piv+other)*(-1)**(a+b-int(a < b))
    return dl.clean(out)


def secondary(t):
    # Direct construction from the 30 five-column children of D6.
    blocks = []
    signs = {}
    for i, j in permutations(N, 2):
        g = t[i, j]
        order = (-1,)+tuple(k for k in N if k not in (i, j))
        y = {}
        for p, q in permutations(order, 2):
            if p == -1 or q == -1:
                h = t[i, q] if p == -1 else t[p, j]
                z = pl.combine(scale(h, leading(g)), g, -leading(h))
            else:
                z = sg.divide(pl.combine(rt.times(g, t[p, q]), rt.times(t[p, j], t[i, q])))
            assert pl.degree(z) == 4
            y[p, q] = norm(z)
        block = Counter()
        for r in combinations(order, 3):
            cols = tuple(k for k in order if k not in r)
            for k in range(3):
                rows = r[:k]+r[k+1:]
                key, s = rectangle(g, [[y[a, b] for b in cols] for a in rows])
                block[key] += s*parity(r+cols)*(-1)**k
        assert len(block) == 30 and all(abs(x) == 1 for x in block.values())
        signs[len(blocks)] = (-1)**(i+j-int(j > i))
        blocks.append(dict(block))
    return blocks, signs


def check(root=None):
    a, b = sg.inverse_data()
    t = {(i, j): sg.entry(a[i], b[j]) for i, j in permutations(N, 2)}
    blocks, signs = secondary(t)
    rhs = apply(blocks, signs)
    assert len(rhs) == 900
    lookup = {}
    out = Counter()
    for m, s in gb.family(a, b, ()):
        for key, c in projected(m, lookup).items():
            out[key] += s*c
    lhs = dl.clean(out)
    assert lhs == {k: -v for k, v in rhs.items()}
    if root:
        engine = load_engine(root)
        assert engine._solve(blocks, lhs) == {k: -v for k, v in signs.items()}
        assert engine.rank([lhs, *blocks]) == 30
        # The same projection on smaller generators can be nonzero.
        profiles = []
        for core in (gb.four, gb.triangle, ((1,),), ((1, 2),), ((1, 0), (0, 1)), ((1, 2), (3, 5))):
            seeds = core(a, b) if callable(core) else gb.family(a, b, core)
            y = Counter()
            for m, s in seeds:
                for u, t, _ in gb.corrected(m, s):
                    for key, c in projected(u, lookup).items():
                        y[key] += t*c
            y = dl.clean(y)
            groups = Counter(g for g, _ in y)
            assert all(c == 9 for c in groups.values())
            assert all(abs(c) == 1 for c in y.values())
            profiles.append(len(groups))
        assert profiles == [12, 12, 8, 4, 0, 0]
        return len(lhs), len(blocks), profiles
    return len(lhs), len(blocks)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print("order-six to order-five comparison", check(parser.parse_args().engine))
