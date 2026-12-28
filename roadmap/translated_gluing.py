"""Translated incidence and simultaneous gluing on an elliptic four-cube.

    python3 -IB roadmap/translated_gluing.py --full --engine ../Riemann-Encabulator-2

See TRANSLATED-GLUING.md. Check the twenty-four simplices, all signed
incidences and the obstruction to one common lift over Q. In full mode
certify the open conditions and lower determinant separations by reduction.
"""
import argparse
from collections import Counter
from itertools import combinations, permutations
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shared_faces as sf
from flag_transfers import mds
from matrix_loops import apply, load_engine, rank
from shared_faces import P, independent, omit, parity, sign, td, unit, value
from terminal_differential import H, pl

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


INDEX = tuple(range(5))
CUBE = list(permutations(range(4)))
SLOTS = (-1,)+INDEX
POINTS = td.pd.POINTS
PRIMES = (2, 3, 5, 7)
PARAM = ((1, 1, 1, 1), PRIMES, (11, 13, 17, 19), (23, 29, 31, 37),
         (41, 43, 47, 53), (59, 61, 67, 71))


def cartesian(p):
    return [tuple(int(i in p[:j]) for i in range(4)) for j in INDEX]


def ratios(exps):
    return tuple(tuple(a-b for a, b in zip(row, exps[0])) for row in exps)


def columns(p):
    return tuple(tuple(prod(t**i for t, i in zip(row, v)) for row in PARAM)
                 for v in cartesian(p))


def faces(p):
    seq = cartesian(p)
    # Strict order by the second/first point ratio after translation fixes
    # the ordering, so no additional signed permutations identify faces.
    return {i: ratios([seq[j] for j in omit(INDEX, i)]) for i in INDEX}


def lifts(n, p):
    # Add an auxiliary last column for interpolation only.
    v = columns(p)
    mat = [list(row)+[2**i] for i, row in enumerate(zip(*v))]
    t = td.raw_lifts(mat)
    z = [t[5, i] for i in INDEX]
    for j, (x, y) in enumerate(POINTS):
        vals = [sum(a*x**i for i, a in enumerate(c))+y*sum(a*x**i for i, a in enumerate(d))
                for c, d in z]
        assert all(vals)
        assert all(vals[i]*v[0][j] == vals[0]*v[i][j] for i in INDEX)
    out = {-1: H}
    for i, t in enumerate(z):
        out[i] = pl.combine(H, td.normalize(t), 11+5*n+i)
    return out


def mod(t):
    return tuple(pl.trim(x % P for x in a) for a in t)


def canonical(t):
    a, (b,) = mod(t)
    inv = pow(b, -1, P)
    return tuple(x*inv % P for x in a), (1,)


def detectors(data):
    lower = Counter()
    central = {}
    exposed = set()
    for p, frame in data.items():
        for j in SLOTS:
            mds(frame[j], tuple(frame[k] for k in omit(SLOTS, j)))
        for i in INDEX:
            rest = omit(SLOTS, i)
            ratios_here = [(u, v) for u, v in permutations(rest, 2)]
            for (u, v), (w, z) in combinations(ratios_here, 2):
                test = [pl.times(frame[u], frame[z]), pl.times(frame[w], frame[v])]
                assert sf.modular_rank([value(t, frame[i]) for t in test], P) == 2
        for missing in SLOTS:
            face = omit(SLOTS, missing)
            for i, j in combinations(face, 2):
                f = mod(frame[i])
                s = mod(pl.combine(frame[j], frame[i]))
                assert pl.degree(s) == 5
                tail = omit(omit(face, i), j)
                u = (f,)+tuple(mod(pl.combine(frame[k], frame[i])) for k in tail)
                independent(u, s)
                v = tuple(canonical(t) for t in sf.lifts(s, u))
                for a, g in enumerate(v):
                    rest = [s]+[v[l] for l in range(4) if l != a]
                    td.check_units(rest, g)
                    td.good(rest, g, flags=(a == 0))
                    lower[g] += 1
                if missing == -1:
                    exposed.add(v[0])
                if i == -1:
                    jj = omit(INDEX, missing).index(j)
                    key = (faces(p)[missing], jj)
                    assert central.setdefault(key, v[0]) == v[0]
    assert len(exposed) == 240 and all(lower[v] == 1 for v in exposed)
    assert len(central) == len(set(central.values())) == 240
    assert all(lower[v] == 2 for v in central.values())
    return sum(lower.values()), len(exposed), len(central)


def check(full=False, root=None):
    data = {p: lifts(n, p) for n, p in enumerate(CUBE)}
    assert len({f for row in data.values() for f in row.values()}) == 121
    terms, outer, inner = [], [], []
    total = 0
    for p in CUBE:
        total += parity(p)*sf.determinant(cartesian(p)[1:])
        assert all(v[0] == 1 for v in columns(p))
        cen = {(-1, key): sign(INDEX, i) for i, key in faces(p).items()}
        ext = {(1, p, i, j): sign(SLOTS, i)*sign(omit(SLOTS, i), j)
               for i in INDEX for j in omit(SLOTS, i)}
        assert (len(ext), len(cen)) == (25, 5)
        terms.append(ext | cen)
        outer.append(ext)
        inner.append(cen)
    assert total == 24
    coeff = {i: parity(p) for i, p in enumerate(CUBE)}
    hits = Counter(k for c in inner for k in c)
    assert len(hits) == 60 and set(hits.values()) == {2}
    assert rank(inner) == 23 and not apply(inner, coeff)
    target = apply(outer, coeff)
    assert len(target) == 600 and apply(terms, coeff) == target
    # A path of adjacent interchanges matches unchanged lists. The closing
    # face is translated by the first nonconstant generator.
    p = tuple(range(4))
    q = p
    for i in range(3):
        q1 = q[:i]+(q[i+1], q[i])+q[i+2:]
        assert columns(q)[:i+1]+columns(q)[i+2:] == columns(q1)[:i+1]+columns(q1)[i+2:]
        q = q1
    assert columns(p)[1:] != columns(q)[:-1]
    assert faces(p)[0] == faces(q)[4]
    if root:
        solver = load_engine(root)
        assert solver._ranks(terms, set(target)) == (24, 23)
        assert solver._solve(terms, target) == coeff
        assert solver._solve(terms[:-1], target) is None
    info = detectors(data) if full else ()
    return (len(target), len(hits), rank(inner), total), info


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    print("translated cube gluing", check(args.full, args.engine))
