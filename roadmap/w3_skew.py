"""Incoming span two in the (L) reduction for Z x B, arbitrary B.

Run .venv/bin/python -B roadmap/w3_skew.py from the repository root.
Call reduce_two(G, f) after reduce_high(G, f). Return (remainder, witness),
where the remainder is closed and supported in spans zero and one.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import random

from w3_rank import Group, axpy, column, differential, eps, reduce_high, span, valid, width


def moment(B, f):
    """For each centre, sum both occurrences of the middle point into M."""
    out = defaultdict(dict)
    for (X, Y), c in f.items():
        if width(Y) != 2:
            continue
        assert width(X) == 0
        L = Y[0][1:]
        for z in X:
            i, a = z[0], z[1:]
            axpy(out[i], {(a, B.sub(L, a)): c})
    return dict(out)


def square(B, centre, a, b, L, reflect=False):
    """A witness whose span-two part is e_L(a,a) + e_L(b,b) - 2e_L(a,b).

    With reflect=True fix the right target instead of the left.
    """
    assert a != b
    sign = -1 if reflect else 1
    t = next((v for v in Group(B.mods, 1).elements() if v not in (a, b)), None)
    if t is None:  # C2
        q = column(centre, (0, sign, sign, -sign),
                   (a, B.sub(B.add(b, b), L), B.sub(B.add(a, b), L), L))
        return {q: 1}
    return {column(centre, (0, 0, -sign, sign),
                   (g, u, L, B.sub(B.add(t, g), L))): -1 for u, g in ((a, b), (b, a))}


def six(B, i, e, f):
    """The universal six-column combination centred at i (adjacent centre i-1)."""
    o = B.zero()
    assert e != o and f != o
    m = B.sub(f, e)
    return {
        column(i-2, (1, 1, 0, 3), (e, o, e, f)): 1,
        column(i-2, (3, 1, 2, 3), (f, e, e, m)): 1,
        column(i-2, (3, 1, 2, 3), (m, o, m, f)): -1,
        column(i-2, (3, 1, 2, 3), (f, e, B.add(e, f), m)): -1,
        column(i-2, (3, 2, 3, 2), (m, f, f, B.neg(e))): -1,
        column(i-2, (3, 2, 3, 2), (f, e, o, f)): -1,
    }


def rectangle(B, i, e, f):
    """Matrix (delta_e - delta_0) tensor (delta_f - delta_0), all other matrices zero."""
    o = B.zero()
    w = {}
    axpy(w, six(B, i, e, f), Q(1, 2))
    m, n = B.sub(f, e), B.sub(e, f)
    for c, p, q, d in ((-1, m, o, n), (1, m, o, e), (-2, o, o, f), (-1, o, o, e),
                       (1, o, n, f), (-1, f, B.neg(f), e), (2, f, f, n)):
        if d != o:
            axpy(w, square(B, i, p, B.add(p, d), B.sub(p, q), True), Q(-c, 4))
    return w


def reduce_two(G, f):
    """Remove incoming span two. The input must already have no other span-two terms."""
    if G.mods[0] != 0:
        raise ValueError("the first coordinate must be free")
    B = Group(G.mods[1:])
    left, answer = {e: Q(c) for e, c in f.items() if c}, {}
    if differential(left) or any(width(X) > 1 or width(Y) > 2 for X, Y in left):
        raise ValueError("expected a closed remainder from reduce_high")

    def subtract(w):
        for q, c in w.items():
            assert valid(G, *q), q
            axpy(left, eps(G, q), -c)
        axpy(answer, w)

    for i, M in moment(B, left).items():
        w = {}
        for (a, b), c in M.items():
            if a != B.zero() and b != B.zero():
                axpy(w, rectangle(B, i, a, b), c)
        subtract(w)
    assert not any(moment(B, left).values())
    w = {}
    for (X, Y), c in left.items():
        if width(Y) == 2 and X[0] != X[1]:
            axpy(w, square(B, X[0][0], X[0][1:], X[1][1:], Y[0][1:]), -c/2)
    subtract(w)
    assert all(span(e) <= 1 for e in left)
    assert not differential(left)
    check = left.copy()
    for q, c in answer.items():
        axpy(check, eps(G, q), c)
    assert check == {e: v for e, v in f.items() if v}
    return left, answer


def universal():
    """Compare all surviving width-two rows in the free group on e,f."""
    B, G = Group([0, 0]), Group([0, 0, 0])
    o, e, f = B.zero(), (1, 0), (0, 1)
    m, n, s = B.sub(f, e), B.sub(e, f), B.add(e, f)
    expected, actual = {}, {}

    def add(i, L, a, b, c):
        X = tuple(sorted(((i, *a), (i, *b))))
        Y = ((i-1, *L), (i+1, *B.sub(B.add(a, b), L)))
        axpy(expected, {(X, Y): c})

    for L, c in ((n, 1), (e, -1)):
        add(1, L, o, o, c)
        add(1, L, e, e, c)
        add(1, L, o, e, -2*c)
    twice = B.add(e, e)
    for L, a, b, c in ((o, m, o, 1), (f, m, f, -1), (o, o, f, -1), (f, f, f, 1),
                       (e, o, s, 1), (twice, e, s, -1), (e, o, e, -1), (twice, e, e, 1)):
        add(2, L, a, b, c)

    w = six(B, 2, e, f)
    assert len(w) == 6
    for q, c in w.items():
        assert valid(G, *q), q
        axpy(actual, eps(G, q), c)
    assert not differential(actual)
    assert {k: c for k, c in actual.items() if span(k) >= 2} == expected
    print("Six-column identity checked over the free group on two transverse labels")


def check(mods):
    rng = random.Random(20261226)
    B = Group(mods, 1)
    G = Group([0, *mods])
    pts = B.elements()
    # Test the tensor construction independently on every pair of basis vectors.
    o = B.zero()
    nonzero = [a for a in pts if a != o]
    for a, b in product(nonzero, repeat=2):
        M = {(a, b): 1, (a, o): -1, (o, b): -1, (o, o): 1}
        replay = {}
        for q, c in rectangle(B, 2, a, b).items():
            assert valid(G, *q), q
            axpy(replay, eps(G, q), c)
        assert not differential(replay)
        assert all(width(X) <= 1 and width(Y) <= 2 for X, Y in replay)
        assert {i: v for i, v in moment(B, replay).items() if v} == {2: M}
    f = {}
    for centre in (-2, 0, 1):
        for a, b in product(pts, repeat=2):
            if a == b:
                continue
            L = rng.choice(pts)
            for reflect in (True, False):
                col = {}
                for q, c in square(B, centre, a, b, L, reflect).items():
                    assert valid(G, *q)
                    axpy(col, eps(G, q), c)
                assert not differential(col)
                assert all(span(e) <= 2 for e in col)
                assert sorted(c for e, c in col.items() if span(e) == 2) == [-2, 1, 1]
                axpy(f, col, Q(rng.randrange(1, 7), rng.randrange(1, 4)))
    rem, witness = reduce_two(G, f)
    # Exercise the interface between the two reductions.
    f = {}
    for _ in range(10):
        q = tuple((rng.randrange(-1, 2), *rng.choice(pts)) for _ in range(4))
        if valid(G, *q):
            axpy(f, eps(G, q))
    high, _ = reduce_high(G, f)
    low, _ = reduce_two(G, high)
    print("B", mods, "witness", len(witness), "remaining", len(rem), "composed", len(low))


if __name__ == "__main__":
    universal()
    for mods in ([2], [3], [2, 2], [0], [0, 2], [0, 0]):
        check(mods)
