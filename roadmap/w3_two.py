"""Incoming span two in the (L) reduction for Z x B, B of free rank at most one.

Run .venv/bin/python -B roadmap/w3_two.py from the repository root.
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


def common_steps(B, M):
    """Write a zero-marginal matrix as sum c (e_{p+d}-e_p) tensor (e_{q+d}-e_q)."""
    free = [j for j, r in enumerate(B.mods) if not r]
    if len(free) > 1:
        raise ValueError("the transverse group must have free rank at most one")
    h = free[0] if free else None
    T = Group(B.mods, 0).elements()
    n = len(T)
    m = Q(1, n)
    row, col, moves = {}, {}, {}

    def level(p):
        return p[h] if free else 0

    def lift(i):
        return tuple(i if j == h else 0 for j in range(len(B.mods)))

    def step(p, q, d, c):
        if c and d != B.zero():
            axpy(moves, {(p, q, d): c})

    # Expand e_p - mu_origin as a centred transverse label and a telescoping
    # sum of vertical mean differences. Collect repeated terms before lifting.
    hv, vh, vv = {}, {}, {}
    I = [level(p) for p, q in M]
    J = [level(q) for p, q in M]
    start_i, start_j = min(I, default=0), min(J, default=0)
    for (p, q), c in M.items():
        axpy(row, {p: c})
        axpy(col, {q: c})
        # Torsion in both factors. Invert 1 + P by 1 - P/2.
        for d in T:
            step(p, q, d, c*m)
            for x in T:
                step(B.add(p, x), B.add(q, x), d, -c*m*m/2)
        for j in range(start_j, level(q)):
            axpy(hv, {(p, j): c})
        for i in range(start_i, level(p)):
            axpy(vh, {(i, q): c})
            for j in range(start_j, level(q)):
                axpy(vv, {(i, j): c})
    if row or col:
        raise ValueError("the matrix has a nonzero marginal")

    def mixed(p, j, c, swap):
        # Average the second factor over T. In the first factor subtract
        # the average of all endpoints on p's slice from e_p.
        i = level(p)
        for y in T:
            left, right = lift(i-1), B.add(lift(j), y)
            if swap:
                left, right = right, left
            step(left, right, B.sub(p, lift(i-1)), c*m)
            for t in T:
                step(left, right, B.add(lift(1), t), -c*m*m)

    for (p, j), c in hv.items():
        mixed(p, j, c, False)
    for (i, q), c in vh.items():
        mixed(q, i, c, True)
    for (i, j), c in vv.items():
        for x, y in product(T, repeat=2):
            step(B.add(lift(i), x), B.add(lift(j), y), lift(1), c*m*m)
    return moves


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
        for (p, q, d), c in common_steps(B, M).items():
            axpy(w, square(B, i, p, B.add(p, d), B.sub(p, q), True), c/2)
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


def check(mods):
    rng = random.Random(20261226)
    B = Group(mods, 1)
    G = Group([0, *mods])
    pts = B.elements()
    # Test the tensor construction independently on every pair of basis vectors.
    for a, b in product(pts[1:], repeat=2):
        o = pts[0]
        M = {(a, b): 1, (a, o): -1, (o, b): -1, (o, o): 1}
        replay = {}
        for (p, q, d), c in common_steps(B, M).items():
            r, s = B.add(p, d), B.add(q, d)
            axpy(replay, {(r, s): 1, (p, q): 1, (p, s): -1, (r, q): -1}, c)
        assert replay == M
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
    for mods in ([2], [3], [2, 2], [0], [0, 2], [0, 3]):
        check(mods)
