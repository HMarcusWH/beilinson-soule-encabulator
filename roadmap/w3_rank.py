"""Upper part of the constructive (L) reduction on Z x B, B nontrivial.

Run from the repository root with .venv/bin/python -B roadmap/w3_rank.py.
After reduce_high(G, f), only spans 0, 1 and incoming (0, 2) remain.
G is a w3local.Group beginning with a free factor, e.g. Group([0, 0, 2]).
The return value is (remainder, witness) with f = remainder + sum c_q eps(q).
"""
from fractions import Fraction
from itertools import product
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path.cwd() / "roadmap"))
from w3ring import Group, boundary, eps, valid
from w3local import e_points


def axpy(dst, src, c=1):
    for k, v in src.items():
        w = dst.get(k, 0) + c*v
        if w:
            dst[k] = w
        else:
            dst.pop(k, None)


def differential(f):
    out = {}
    for e, v in f.items():
        axpy(out, boundary(e), v)
    return out


def width(X):
    return X[1][0] - X[0][0]


def span(e):
    return max(map(width, e))


def column(left, ints, labels):
    return tuple((left+i, *a) for i, a in zip(ints, labels))


def V(B, left, n, k, a, other, b):
    """E_k(a,b) - E_k(other,b) and, one span lower, D_k(other,a)."""
    return column(left, (n, 1, 2, n),
                  (B.add(a, k), a, B.sub(B.add(a, a, k), b), B.add(other, k)))


def W(B, left, n, k, a, b, other):
    """E_k(a,other) - E_k(a,b)."""
    return column(left, (n-1, n-1, n, 0), (b, other, B.add(a, k), B.sub(b, k)))


def reduce_high(G, f):
    if not G.mods or G.mods[0] != 0:
        raise ValueError("the first coordinate must be free")
    B = Group(G.mods[1:])
    zero = B.zero()
    i = next((i for i, m in enumerate(B.mods) if m != 1), None)
    if i is None:
        raise ValueError("B must be nontrivial")
    nonzero = tuple(int(j == i) for j in range(len(B.mods)))
    left, answer = {e: Fraction(v) for e, v in f.items() if v}, {}
    for X, Y in left:
        if X == Y or any(tuple(sorted(T)) != T or len(T) != 2 for T in (X, Y)):
            raise ValueError("bad edge")
        if G.add(*X) != G.add(*Y) or any(G.norm(a) != a for a in (*X, *Y)):
            raise ValueError("noncanonical labels or sums differ")
    if differential(left):
        raise ValueError("input is not closed")

    def subtract(q, c):
        assert valid(G, *q), q
        axpy(answer, {q: c})
        axpy(left, eps(G, q), -c)

    def shell(n):
        return [(X, Y, c) for (X, Y), c in left.items() if span((X, Y)) == n]

    for n in range(max(map(span, left), default=0), 1, -1):
        # D. The width n+1 terms cancel in the entire sum, interval by interval.
        for X, Y, c in shell(n):
            if width(X) == width(Y) == n:
                a, b = X[0][1:], Y[0][1:]
                k = B.sub(X[1][1:], b)
                subtract(V(B, X[0][0]-1, n+1, k, b, a, zero), c)
        assert all(span(e) < n or span(e) == n and width(e[0]) != width(e[1]) for e in left)
        # J. The second outgoing term has target width smaller by two.
        for y in range(n-2, 1, -2):
            for X, Y, c in shell(n):
                if width(X) != n or width(Y) != y:
                    continue
                j, s = (n-y)//2, y-1
                b = X[1][1:]
                q = column(X[0][0], (n, j+1, 2*j+1, j+s),
                           (b, B.add(X[0][1:], b), B.add(Y[0][1:], b), zero))
                subtract(q, -c)
        # H. Transfer both target labels to the reference target (0, total).
        m, p = divmod(n, 2)
        for X, Y, c in shell(n):
            if width(X) != n:
                continue
            assert width(Y) == p
            r, s = Y[0][1:], Y[1][1:]
            if r == zero or (p == 0 and s == zero):
                continue
            b = X[1][1:]
            q = column(X[0][0], (n, m+p, n, m), (b, s, B.sub(b, r), r))
            subtract(q, c)
        assert all(width(X) < n for (X, Y) in left)
        if n == 2:
            break
        # V and W. Each input transfers its coefficient to E_k(0,0).
        for X, Y, c in shell(n):
            if width(X) != n-2:
                continue
            a, b = X[0][1:], X[1][1:]
            k, l = B.sub(b, Y[0][1:]), Y[0][0]
            if a != zero:
                subtract(V(B, l, n, k, a, zero, b), c)
            if b != zero:
                subtract(W(B, l, n, k, zero, zero, b), c)
        # F and G. Exactly one term reaches span n.
        for X, Y, c in shell(n):
            x = width(X)
            assert x <= n-4
            j, l = (n-x-2)//2, Y[0][0]
            a, b, r, s = (z[1:] for z in (*X, *Y))
            if X[0] == X[1]:
                q = column(l, (n-1, j+1, n, j+1), (zero, a, s, B.sub(nonzero, s)))
            else:
                q = column(l, (n-j, 1, 2, n), (zero, B.sub(r, b), B.sub(r, B.add(b, b)), s))
            subtract(q, -c)
        assert all(span(e) < n for e in left)

    check = left.copy()
    for q, c in answer.items():
        axpy(check, eps(G, q), c)
    assert check == {e: v for e, v in f.items() if v}
    assert not differential(left)
    assert all(width(X) <= 1 and width(Y) <= 2 for X, Y in left)
    return left, answer


def check(mods):
    rng = random.Random(20261226)
    B = Group(mods, 1)
    G = Group([0, *mods])
    pts = B.elements()
    origin = B.zero()
    # Independently build a directed cycle (two or three distinct labels)
    # and check the lifted V columns have the predicted diagonal part.
    for n in range(2, 9):
        for k in pts:
            cycle = rng.sample(pts, min(3, len(pts)))
            expected, f = {}, {}
            for a, b in zip(cycle, cycle[1:] + cycle[:1]):
                X = ((0, *a), (n, *B.add(b, k)))
                Y = ((0, *b), (n, *B.add(a, k)))
                expected[X, Y] = 1
                q = V(B, -1, n+1, k, b, a, origin)
                assert valid(G, *q)
                axpy(f, eps(G, q))
            assert all(span(e) <= n for e in f)
            assert {e: c for e, c in f.items() if width(e[0]) == width(e[1]) == n} == expected
            reduce_high(G, f)
    # Closed combinations with general labels and rational coefficients.
    f = {}
    for _ in range(120):
        q = tuple((rng.randrange(-2, 3), *rng.choice(pts)) for _ in range(4))
        if valid(G, *q) and max(abs(t[0]) for t in e_points(G, *q).values()) <= 4:
            axpy(f, eps(G, q), Fraction(rng.randrange(1, 6), rng.randrange(1, 7)))
    assert f
    rem, witness = reduce_high(G, f)
    print("B", mods, "edges", len(f), "witness", len(witness), "remaining", len(rem))


if __name__ == "__main__":
    for mods in ([2], [3], [2, 2], [0], [0, 2]):
        check(mods)
