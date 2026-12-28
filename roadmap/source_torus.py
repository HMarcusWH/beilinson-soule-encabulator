"""A nonbounding coloured GL5 cycle, with two independent choices of lifts.

    python3 -IB roadmap/source_torus.py --engine ../Riemann-Encabulator-2

See SOURCE-FACTORIZATION.md. Checks in the function presentation. No
assumption that a nonzero group class has a nonzero primitive projection.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rank_two as rt
from terminal_differential import normalize, pl, scale
from shared_faces import parity, determinant
from source_factorization import Basis, apply, axpy, factor, load_engine, replay, scaled

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


PRIMES = (2, 3, 5, 7)
STD = (rt.ZERO,)*4+(rt.ONE,)


def draw():
    seed = 391
    def coefficient():
        nonlocal seed
        seed = 48271*seed % rt.P
        return seed % 43 + 1
    return tuple(tuple(((coefficient(), coefficient()), (coefficient(),))
                       for _ in range(5)) for _ in range(5))


COLORS = draw()


def skip(t, i):
    return t[:i]+t[i+1:]


def path(r, p):
    return tuple(((r+i) % 5, tuple(int(j in p[:i]) for j in range(4))) for i in range(5))


def key(face):
    # Quotient by simultaneous left translation. Distinct step vectors give
    # distinct group elements, witnessed by the valuations of the determinant.
    return tuple((r, tuple(a-b for a, b in zip(x, face[0][1]))) for r, x in face)


@lru_cache(None)
def vertex(v):
    r, x = v
    return tuple(scale(u, t**a) for u, t, a in zip(COLORS[r], PRIMES+(1,), x+(0,)))


@lru_cache(None)
def det(cols):
    if not cols:
        return rt.ONE
    ans = rt.ZERO
    for i, col in enumerate(cols):
        a = col[len(cols)-1]
        if a != rt.ZERO:
            ans = pl.combine(ans, pl.times(a, det(skip(cols, i))), (-1)**(len(cols)-1+i))
    return ans


def frame(u, apex):
    v = (apex,)+u
    g = tuple(normalize(det(skip(v, i))) for i in range(6))
    assert all(pl.degree(x) >= 5 for x in g)
    assert all(rt.disjoint(a, b) for a, b in combinations(g, 2))
    return g


def residues(f, a, b):
    # On f=c+dy=0 the substitution y=-c/d clears all denominators equally.
    c, d = f
    q = rt.norm(f)
    def value(g):
        return pl.plus(pl.prod(g[0], d), pl.prod(g[1], c), -1)
    def line(w):
        while len(w) >= len(q):
            w = pl.plus(tuple(t*q[-1] for t in w), (0,)*(len(w)-len(q))+q, -w[-1])
        assert w
        return normalize((w, ()))
    # The minor labels have been normalized independently by constants.
    x, y = value(a[0]), value(b[0])
    for u, v in zip(a[1:], b[1:]):
        assert line(pl.prod(value(u), y)) == line(pl.prod(x, value(v)))


def compact():
    ids = {}
    def label(f):
        return ids.setdefault(f, len(ids))
    return label


def Q(f, tail):
    # Pointed function words. Retain all oriented faces before any projection.
    assert len(set((f,)+tail)) == 6
    out = {}
    for j in range(len(tail)):
        other = skip(tail, j)
        out[f, tuple(sorted(other))] = (-1)**j*parity(other)
    assert not last(out)
    return out


def last(x):
    out = {}
    for (f, t), c in x.items():
        for i in range(len(t)):
            axpy(out, {(f, skip(t, i)): 1}, c*(-1)**i)
    return out


def left(x):
    # Compare each possible first entry with the least in the same list.
    out = {}
    for (f, tail), c in x.items():
        t = tuple(sorted((f,)+tail))
        if f == t[0]:
            for i in t[1:]:
                axpy(out, {(t, i): 1}, -c)
        else:
            axpy(out, {(t, f): 1}, (-1)**t.index(f)*c)
    return out


def check(root=None):
    engine = load_engine(root) if root else None
    ids = compact()
    B, X, R, changes, A, H, references = [], [], [], [], [], {}, {}
    z, wedge, doubled = {}, 0, 0
    def lift(f, t):
        return Q(ids(f), tuple(ids(g) for g in t))
    def change(f, a, b, weight):
        residues(f, a, b)
        column = axpy(lift(f, a), lift(f, b), -1)
        if column:
            assert not last(column)
            coeffs[len(changes)] = weight
            changes.append(column)
    for r in range(5):
        for p in permutations(range(4)):
            u = path(r, p)
            z[len(B)] = parity(p)
            wedge += parity(p)*determinant([x for _, x in u[1:]])
            doubled += parity(p)*determinant([tuple(2*y for y in x) for _, x in u[1:]])
            beta = {key(skip(u, i)): (-1)**i for i in range(5)}
            assert len(beta) == 5
            B.append(beta)
            v = tuple(map(vertex, u))
            g = frame(v, STD)
            alt = (rt.ZERO,)*3+(rt.ONE, ((11+len(B),), ()))
            h = frame(v, alt)
            assert h[0] == g[0]
            x = lift(h[0], h[1:])
            X.append(x)
            R.append(scaled(left(x), -1))
            coeffs = {}
            change(g[0], g[1:], h[1:], 1)
            for i in range(5):
                edge = key(skip(u, i))
                f, tail = g[i+1], skip(g, i+1)
                if edge not in references:
                    references[edge] = (f, tail)
                    H[edge] = scaled(left(lift(f, tail)), -1)
                f0, t0 = references[edge]
                assert f0 == f
                change(f, t0, tail, (-1)**i)
            A.append(coeffs)
    assert wedge == 120 and not apply(B, z)
    assert doubled - 2*wedge == 1680
    assert set(Counter(i for beta in B for i in beta).values()) == {2}
    assert len(Basis(B)) == len(B)-1
    C = list(map(left, changes))
    replay(B, C, R, A, H)
    target = apply(R, z)
    assert target and apply(C, apply(A, z)) == target
    d = axpy(apply(X, z), apply(changes, apply(A, z)), 1)
    assert d and not last(d) and not left(d)
    # Read off the actual unoriented-support function chain with signs.
    words = {(f,)+t: c for (f, t), c in d.items() if f < min(t)}
    raw_boundary, pointed = {}, {}
    for word, c in words.items():
        for j, f in enumerate(word):
            axpy(raw_boundary, {skip(word, j): 1}, c*(-1)**j)
            axpy(pointed, {(f, skip(word, j)): 1}, c*(-1)**j)
    assert len(words) == 720 and not raw_boundary and pointed == d
    # A second solution by elimination, with no supplied cone coefficients.
    ok, a, h = factor(B, C, R, engine)
    assert ok
    repaired = axpy(apply(X, z), apply(changes, apply(a, z)), 1)
    assert not last(repaired) and not left(repaired)
    # Wrong signs and an empty correction space cannot pass.
    assert not factor(B, [], R)[0]
    bad = [dict(col) for col in A]
    bad[0] = scaled(bad[0], -1)
    try:
        replay(B, C, R, bad, H)
    except AssertionError:
        pass
    else:
        raise AssertionError('An incorrect source column was accepted')
    return len(B), len(H), wedge, doubled-2*wedge, len(C), len(Basis(C)), len(target), len(d), len(words)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print('top, faces, determinant, doubling defect, corrections, rank, residual, pointed terms, words',
          check(parser.parse_args().engine))
