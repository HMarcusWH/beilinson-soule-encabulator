"""Finite local closure. Replay the row identities and Fourier support argument of FINITE.md.

    .venv/bin/python -B roadmap/w3_finite.py

The symbolic checks use the free abelian group on four generators. Numerical
checks exercise several cyclic and noncyclic groups. Exact ranks handle the
small groups not covered by the Fourier fibre count.
"""
from collections import defaultdict
from itertools import permutations, product
from pathlib import Path
import sys

from flint import fmpz_mat

sys.path.insert(0, str(Path.cwd() / "roadmap"))
from w3_rank import axpy
from w3ring import Group, boundary, edges, eps, valid
from w3local import e_points


def pair(a, b):
    return tuple(sorted((a, b)))


def edge(a, b, c, d):
    X, Y = pair(a, b), pair(c, d)
    return {(X, Y): 1} if X != Y else {}


def rows(G, q):
    g, u, v, w = q
    labels = e_points(G, *q)
    t, d, r, z = (labels[k] for k in ("q1", "q2", "q3", "q4"))
    return {
        "1": edge(u, z, t, r), "2": edge(g, z, u, w), "3": edge(d, z, w, r),
        "a": edge(g, z, d, t), "b": edge(d, t, g, z), "5": edge(g, u, v, d),
        "6": edge(u, d, g, r), "7": edge(u, t, v, z), "8": edge(u, u, v, r),
        "9": edge(d, t, u, w), "0": edge(g, t, v, w),
    }


def bad(G, p, q, r):
    out = {}
    for x, y, z in ((p, q, r), (q, r, p), (r, p, q)):
        axpy(out, edge(x, z, y, G.sub(G.add(x, z), y)), 2)
        axpy(out, edge(y, y, G.sub(G.add(y, x), z), G.sub(G.add(y, z), x)), -1)
    return out


def symbolic():
    G = Group([0]*4)
    q = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    g, u, v, w = q
    raw = rows(G, q)
    out = {}
    for key, col in raw.items():
        axpy(out, col, 1 if key in "125679" else -1)
    assert out == eps(G, q)
    for name, direction in (
        ("17", (1, 0, 0, 1)), ("2", (0, 0, 1, 0)), ("568", (0, 0, 0, 1)),
        ("9", (1, 0, 1, 0)), ("3", (1, 1, 2, 0)), ("ab", (0, -1, -1, 1)),
        ("0", (0, 1, 0, 0)),
    ):
        for x in q:
            shifted = tuple(G.add(a, tuple(i*t for t in x)) for a, i in zip(q, direction))
            test = rows(G, shifted)
            assert all(test[k] == raw[k] for k in name)
    for p, loops, cancels in (
        ((g, g, v, w), "236", "1a 9b 58 70"),
        ((g, u, g, w), "590", "13 2a 7b 68"),
        ((g, u, u, w), "1ab5678", "23 90"),
        ((g, u, v, g), "270", "18 63 5a 9b"),
        ((g, u, v, G.sub(G.add(g, u), v)), "139", "2a 6b 50 78"),
    ):
        test = rows(G, p)
        assert not eps(G, p)
        assert all(not test[k] for k in loops)
        assert all(test[a] == test[b] for a, b in cancels.split())
    p = (g, u, v, G.sub(G.add(g, g), v))
    tri = (g, u, G.sub(G.add(g, u), v))
    assert all(eps(G, p) == bad(G, *t) for t in permutations(tri))
    assert not bad(G, g, g, u)


def orbit_check(G):
    # The character group has the same product coordinates.
    A, zero = G.elements(), G.zero()
    orbits, bins = set(), defaultdict(set)
    for t in product(A, repeat=3):
        if not all(b == zero or G.add(a, b) == zero or G.add(b, c) == zero
                   for a, b, c in permutations(t)):
            continue
        a, b, c = t
        key = tuple(sorted(t))
        orbits.add(key)
        bins[G.add(a, b), c].add(key)
    expected = {(zero, zero, zero)}
    for a in A:
        expected.add(tuple(sorted((a, G.neg(a), zero))))
        expected.add(tuple(sorted((a, a, G.neg(a)))))
    assert orbits == expected
    # Every nonconstant orbit has an exclusive bin on P=Q.
    assert orbits - {(zero, zero, zero)} <= {next(iter(v)) for v in bins.values() if len(v) == 1}

    surviving = set()
    for a, b, c in product(A, repeat=3):
        if zero in (a, c, G.add(a, c), G.add(b, c), G.add(a, b, c)):
            continue
        surviving.add(min((a, b, c), (G.neg(a), b, G.add(a, c)),
                          (a, G.neg(b), G.add(b, c)), (G.neg(a), G.neg(b), G.add(a, b, c))))
    return len(surviving)


def check(mods):
    G = Group(mods)
    A = G.elements()
    E = edges(G)
    dim = orbit_check(G)
    if not E:
        assert dim == 0
        return
    boundary_cols = [boundary(e) for e in E]
    matrix = fmpz_mat([[col.get(t, 0) for col in boundary_cols] for t in product(A, repeat=2)])
    assert dim == len(E) - matrix.rank()
    if len(A) <= 6:
        cols = []
        for q in product(A, repeat=4):
            col = eps(G, q)
            if valid(G, *q):
                cols.append([col.get(e, 0) for e in E])
            else:
                g, u, v, w = q
                if G.add(v, w) == G.add(g, g):
                    assert col == bad(G, g, u, G.sub(G.add(g, u), v))
                else:
                    assert not col
        R = fmpz_mat(cols).transpose() if cols else fmpz_mat(len(E), 0)
        assert (matrix*R).is_zero()
        rank = R.rank()
        assert dim-rank == int(len(A) == 3)
        print("orders", mods, "edges", len(E), "kernel", dim, "valid rank", rank)
    else:
        print("orders", mods, "edges", len(E), "Fourier dimension", dim)


if __name__ == "__main__":
    symbolic()
    for mods in ([1], [2], [3], [4], [2, 2], [5], [6], [8], [2, 2, 2], [3, 3]):
        check(mods)
    print("OK: formal rows, Fourier support and small finite bases")
