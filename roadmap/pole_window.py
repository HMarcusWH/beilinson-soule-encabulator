"""Replay a large gap, two maximal-minor Jacobians and an added-line map.

    python3 -IB roadmap/pole_window.py --engine ../Riemann-Encabulator-2

Read POLE-WINDOW sections 2, 3 and 5. The comparison uses integer identities
and good reduction at 1021. The separate differential tests are over F_5
on the same smooth elliptic curve y^2=x^3+17, with no division by the rank.
"""
import argparse
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plucker_reduction as pl
from matrix_loops import load_engine, modular_rank

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


# Write a function as (a(x), b(x)) for a(x)+y b(x), constant term first.
DATA = (
    (((-5, 6, 5), (-8, -1)), ((7, 3, 8, 6), (-10, 7))),
    (((-12, 3, -4, 5), (-5, -6)), ((10, 3, 5, 5), (3, 0, 8))),
    (((-8, -5, 8), (-8,)), ((4, 0, 11), (-12, 9))),
    (((12, -10, -7), (12,)), ((6, -11, -3), (12, -12))),
    (((-4, 3, 7), (11,)), ((0, 10, 1), (0, 11))),
    (((6, 2, -8), (-1,)), ((-9, -11, -8), (3, -6))),
    (((-4, 9, 1), (12,)), ((8, -3, 1), (4,))),
)


def gap(engine):
    t = pl.minor_table(DATA)
    assert pl.P == 1021 and all(pl.P % k for k in range(2, 32))
    assert pl.degree(t[0, 1]) == 12
    assert all(pl.degree(t[0, j]) == 10 and pl.degree(t[1, j]) == 11 for j in range(2, 7))
    assert 12-sum(12-pl.degree(t[0, j]) for j in range(2, 7)) == 2
    return pl.check_table(t, engine, 9, 12)


def basis(d):
    return [((0,)*i+(1,), ()) for i in range(1+d//2)] + [
        ((), (0,)*i+(1,)) for i in range((d-1)//2)]


def coords(pair, d):
    a, b = pair
    na, nb = 1+d//2, (d-1)//2
    assert len(a) <= na and len(b) <= nb
    return list(a)+(na-len(a))*[0]+list(b)+(nb-len(b))*[0]


def sample_matrix(s, seed=1):
    # Reproducible small integer coefficients before reduction.
    def next_coeff():
        nonlocal seed
        seed = (48271*seed) % 2147483647
        return seed % 5

    def entry():
        return tuple(next_coeff() for _ in range(4)), tuple(next_coeff() for _ in range(3))

    return [[entry() for j in range(s+1)] for i in range(s)]


def differential(s, seed):
    data = sample_matrix(s, seed)
    cols = tuple(range(s+1))
    rows = tuple(range(s))
    n = 7*s

    @lru_cache(None)
    def det(rs, cs):
        if not rs:
            return ((1,), ())
        val = ((), ())
        for j, b in enumerate(cs):
            sub = det(rs[1:], cs[:j]+cs[j+1:])
            val = pl.combine(val, pl.times(data[rs[0]][b], sub), (-1)**j)
        return val

    # Omit p_0. Constant signs of individual output blocks do not affect rank.
    blocks = [cols[:j]+cols[j+1:] for j in cols]
    jacobian = []
    for i in rows:
        rest = rows[:i]+rows[i+1:]
        for j in cols:
            for monomial in basis(7):
                column = []
                for cs in blocks[1:]:
                    if j not in cs:
                        column.extend([0]*n)
                        continue
                    u = cs.index(j)
                    c = det(rest, cs[:u]+cs[u+1:])
                    column.extend([(-1)**(i+u)*a for a in coords(pl.times(c, monomial), n)])
                jacobian.append(column)
    assert len(jacobian) == 7*s*(s+1)
    out = modular_rank(jacobian, 5)
    if out < s*n or s != 5:
        return out
    # Extra coordinate of order N+1. The signs in the sum of maximal
    # minors are unit column scalings for this independent rank test.
    extra = [coords(pl.times(det(rows, cs), monomial), n+8)
             for cs in blocks for monomial in basis(8)]
    assert len(extra) == 48
    added = modular_rank(extra, 5)
    assert added == n+8
    return out, added


def check(root=None):
    engine = load_engine(root) if root else None
    assert differential(5, 1) == 172 and differential(6, 1) == 251
    small, large = differential(5, 2), differential(6, 5)
    assert small == (175, 43) and large == 252
    return gap(engine), small, large


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    print("degrees 9-12, rank-five/added, rank-six", check(parser.parse_args().engine))
