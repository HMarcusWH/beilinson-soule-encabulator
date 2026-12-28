"""Simultaneous first and last panel equations on a rational elliptic example.

    python3 -IB roadmap/flag_transfers.py --engine ../Riemann-Encabulator-2

See FLAG-TRANSFERS.md. Subspace keys and Pluecker identities are over Q.
Good reduction is used only to certify open conditions. RE2 solves the
coupled and separated systems with the same signed transfer columns.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import terminal_differential as td
import rank_two as rt
from matrix_loops import apply, load_engine, modular_rank, rank
from shared_faces import parity
from terminal_differential import pl

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


N = tuple(range(6))
H = td.H
P = rt.P
PAIRS = tuple(combinations(N, 2))


def add(a, b, t=1):
    out = Counter(a)
    for k, v in b.items():
        out[k] += t*v
    return {k: v for k, v in out.items() if v}


def signed(v, sign):
    return {k: sign*c for k, c in v.items()}


def coords(f):
    a, b = f
    assert len(a) <= 4 and len(b) <= 2
    return a+(0,)*(4-len(a))+b+(0,)*(2-len(b))


@lru_cache(None)
def wedge_indices(s):
    return tuple(combinations(N, s))


@lru_cache(None)
def rule(s):
    pos = {k: i for i, k in enumerate(wedge_indices(s-1))}
    return [[(pos[key[:j]+key[j+1:]], k, (-1)**(s-1-j)) for j, k in enumerate(key)]
            for key in wedge_indices(s)]


def extend(v, col, s):
    return tuple(sum(v[i]*col[j]*c for i, j, c in row) for row in rule(s))


@lru_cache(None)
def span(cols):
    # Primitive, sign-normalized exterior coordinates of an actual span in L6.
    w = (1,)
    for i, c in enumerate(cols):
        w = extend(w, coords(c), i+1)
    g = gcd(*w)
    assert g
    if next(x for x in w if x) < 0:
        g = -g
    return tuple(v//g for v in w)


def orbit_flags(f, tail):
    """Oriented apartment on the tail, with f first (before taking orbits)."""
    out = {}
    for p in permutations(tail):
        key = tuple(span(tuple(sorted((f,)+p[:j]))) for j in range(len(p)+1))
        assert key not in out
        out[key] = parity(p)*parity(tail)
    return out


def panel(x, indices=(0, 4)):
    out = Counter()
    for flag, c in x.items():
        for j in indices:
            out[j, flag[:j]+flag[j+1:]] += (-1)**j*c
    return {k: v for k, v in out.items() if v}


def apartment(labels):
    out = {}
    for i, f in enumerate(labels):
        for j, g in enumerate(labels):
            if i == j:
                continue
            cols = tuple(t for t in labels if t not in (f, g))
            # Delete j on the function list, then evaluate the remaining list at i.
            out = add(out, orbit_flags(f, cols), (-1)**(j+i-int(i > j)))
    assert len(out) == 720 and not panel(out, range(5))
    return out


def mds(f, cols):
    """Check all minors on geometric points without a splitting field.

    In a power basis, simultaneous multiplication by x on a sublist acts
    diagonally on its exterior product in point coordinates. If a minor
    vanished, its entire Krylov span would miss that coordinate.
    """
    if f == H:
        vals = [[sum(c*t**i for i, c in enumerate(a))+
                 y*sum(c*t**i for i, c in enumerate(b)) for t, y in td.pd.POINTS]
                for a, b in cols]
        for s in range(1, len(cols)+1):
            for subset in combinations(vals, s):
                for points in combinations(N, s):
                    assert modular_rank([[col[i] for i in points] for col in subset], P) == s
        return
    poly = rt.norm(f)
    assert len(poly) == 7
    a, b = f
    # Multiply every column by b, a unit, to clear y=-a/b.
    orbits = []
    for c, d in cols:
        v = pl.plus(pl.prod(c, b), pl.prod(d, a), -1)
        orbit = []
        for _ in range(20):
            v = rt.remainder(v, poly)
            orbit.append(v+(0,)*(6-len(v)))
            v = (0,)+v
        orbits.append(orbit)
    for s in range(1, len(cols)+1):
        dim = comb(6, s)
        for subset in combinations(orbits, s):
            mat = []
            for t in range(dim):
                w = (1,)
                for j, seq in enumerate(subset):
                    w = tuple(z % P for z in extend(w, seq[t], j+1))
                mat.append(w)
            assert modular_rank(mat, P) == dim


def paired(f, a, b):
    """Exact common scaling on f. Column constants are immaterial."""
    assert len(a) == len(b) == 4
    for i in range(1, 4):
        # Polynomial division in Q[x,y]/(y^2-x^3-17) at a monic sextic.
        t = pl.combine(pl.times(a[i], b[0]), pl.times(b[i], a[0]))
        if f == H:
            td.divide_h(t)
        else:
            c, d = f
            u, v = t
            q = pl.plus(pl.prod(u, d), pl.prod(v, c), -1)
            mod = pl.plus(pl.prod(c, c), pl.prod(td.pd.CURVE, pl.prod(d, d)), -1)
            while len(q) >= len(mod):
                k = len(q)-len(mod)
                q = pl.plus(tuple(z*mod[-1] for z in q), (0,)*k+mod, -q[-1])
            assert not q


def data():
    # Keep the six split points. Alter one entry to avoid a zero two-minor.
    C = [list(row) for row in td.pd.C]
    C[2][3] = 23
    t = td.raw_lifts(C)
    return {(i, j): pl.combine(t[i, j], H, 3+i*6+j) for i in N for j in N if i != j}


def geometry(p):
    # Six actual sextic simplices through H. Omitted-column bases at H
    # have pairwise compatible four-column restrictions up to translation.
    simplices = []
    for i in N:
        row = (H,)+tuple(p[i, j] for j in N if j != i)
        for f in row:
            mds(f, tuple(a for a in row if a != f))
        simplices.append(row)
    assert len(set(p.values())) == 30
    return simplices


def star(p):
    # Complete the transfer for i=0, j=1 by a Pluecker relation.
    q = {(0, 1): H}
    for l in N[2:]:
        q[0, l] = p[0, l]
        q[1, l] = p[1, l]
    for i, j in combinations(N[2:], 2):
        t = pl.combine(pl.times(p[0, i], p[1, j]), pl.times(p[0, j], p[1, i]))
        def div(a):
            b = [0]*max(0, len(a)-3)
            while len(a) >= 4:
                k = len(a)-4
                b[k] = a[-1]
                a = pl.plus(a, (0,)*k+H[0], -a[-1])
            assert not a
            return pl.trim(b)
        q[i, j] = tuple(div(a) for a in t)
        assert pl.times(H, q[i, j]) == t
    for i, j, k, l in combinations(N, 4):
        assert pl.combine(pl.times(q[i, k], q[j, l]), pl.times(q[i, l], q[j, k])) == pl.times(q[i, j], q[k, l])
    q.update({(j, i): td.scale(q[i, j], -1) for i, j in PAIRS})
    return q


def transfers(p, other=False):
    out = []
    for i, j in PAIRS:
        a = tuple(p[i, k] for k in N if k not in (i, j))
        b = tuple(p[j, k] for k in N if k not in (i, j))
        f = p[i, j] if other else H
        if other:
            mds(f, a)
            mds(f, b)
        paired(f, a, b)
        x = add(orbit_flags(f, a), orbit_flags(f, b), -1)
        assert len(x) == 48 and not panel(x, (1, 2, 3))
        out.append(signed(x, (-1)**(i+j-1)))
    return out


def movement(z, spaces, end):
    # Exchange the contribution of one list for the opposite of the
    # other five. The two sides then have the same residue projection.
    old = {flag: c for flag, c in z.items() if flag[-1] in spaces}
    new = add(old, z, -1)
    assert (len(old), len(new)) == (120, 600)
    assert {f[1] for f in old}.isdisjoint(f[1] for f in new)
    for section in (old, new):
        assert {k[0] for k in panel(section, range(5))} == {end}


def check(root=None):
    p = data()
    rows = geometry(p)
    packets = transfers(p)
    pivot = apply(packets, dict.fromkeys(range(15), 1))
    total = apply([apartment(r) for r in rows], {i: (-1)**(i+1) for i in N})
    # The central transfer packets are the entire hidden H part.
    inside = {f: a for f, a in total.items() if f[0] == span((H,))}
    assert inside == pivot
    outer = add(total, pivot, -1)
    assert not panel(outer, (1, 2, 3, 4))
    need = signed(panel(outer), -1)
    assert need == panel(pivot)
    extra = transfers(star(p), True)
    assert extra[0] == packets[0]
    completion = apply(extra, dict.fromkeys(range(15), 1))
    # One five-column basis at H, then one incident five-function list.
    movement(pivot, {span(tuple(sorted((H,)+tail)))
                     for tail in combinations(rows[0][1:], 4)}, 0)
    movement(completion, {span(tuple(sorted((H,)+rows[0][2:])))}, 4)
    defect = panel(completion)
    assert defect and {k[0] for k in defect} == {4}
    cols = list(map(panel, packets+extra[1:]))
    omit = cols[1:]
    left = [{r: c for r, c in col.items() if r[0] == 0} for col in omit]
    full = rank(cols)
    short = rank(omit)
    first = rank(left)
    assert rank(omit+[need]) == short+1
    assert rank(left+[need]) == first
    assert apply(cols, dict.fromkeys(range(15), 1)) == need
    if root:
        solver = load_engine(root)
        assert solver._solve(omit, need) is None
        fake = solver._solve(left, need)
        assert fake is not None and apply(left, fake) == need
        assert len(add(apply(omit, fake), need, -1)) == 720
        true = solver._solve(cols, need)
        assert true is not None and apply(cols, true) == need
        assert not panel(add(outer, apply(packets+extra[1:], true)), range(5))
        assert solver.rank(cols) == full
    return len(outer), len(pivot), len(need), len(defect), full, short, first


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print("elliptic transfers and coupled ranks", check(parser.parse_args().engine))
