"""Signed pentad and four-prism replay for HIGH-SWITCHES §§3–4.

    .venv/bin/python -B roadmap/elliptic_cones.py

Use distinct integer tags as formal labels. Keep the numerical grade
separate. No assertion about geometric realizability of the examples.
"""
from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

D = 10**7


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def key(rows, m, n):
    assert m != n and len(set(rows)) == 3
    assert add(m, n) == tuple(map(sum, zip(*rows)))
    sign = (-1)**(sum(i > j for i, j in combinations(rows, 2))+(m > n))
    return (tuple(sorted(rows)), min(m, n), max(m, n)), sign


def pentad(P):
    assert len(set(P)) == 5
    totals = tuple(map(sum, zip(*P)))
    assert not any(t % 2 for t in totals)
    M = tuple(t//2 for t in totals)
    chain, boundary = Counter(), Counter()
    for i, j in combinations(range(5), 2):
        r = [x for x in P if x not in (P[i], P[j])]
        K, sign = key(r, sub(M, P[i]), sub(M, P[j]))
        chain[K] += sign*(-1)**(i+j-1)
    for (r, m, n), c in chain.items():
        for i in range(3):
            pair = r[:i]+r[i+1:]
            boundary[pair, m] += c*(-1)**i
            boundary[pair, n] -= c*(-1)**i
    assert not any(boundary.values()) and len(chain) == 10
    return chain


def cone(chain, X, Y, fresh, expect):
    edges = [(k, c) for k, c in chain.items() if c and {X, Y} <= set(k[0])]
    assert len(edges) == expect
    for K, c in edges:
        r, m, n = K
        W, = set(r)-{X, Y}
        R = [sub(add(i, fresh), add(X, Y)) for i in (m, n)]
        column = pentad([X, Y, W]+R)
        assert abs(column[K]) == 1
        for k, s in column.items():
            chain[k] -= c*column[K]*s
    assert all(not c or not {X, Y} <= set(k[0]) for k, c in chain.items())


def check_case(offset, sign, shifts):
    # U has centered sum zero. Scalar grades test both signs of the long
    # vector. The tags distinguish labels that carry the same grade.
    U = (0, 0)
    A, B = (112, offset), (1192, D*sign)
    levels = [(300, 11), (1524, shifts), (4158, 0), (6712, -shifts), (-300, -11)]
    pairs = [(add(s, x), sub(s, x)) for s, x in zip(levels, [A, B, A, B, A])]
    chain = Counter()
    for i in range(4):
        column = pentad([U, *pairs[i], *pairs[i+1]])
        for k, w in column.items():
            chain[k] += (-1)**i*w
        if not i:
            single = column.copy()
            cone(single, *pairs[1], (100001, 0), 3)
            assert sum(bool(c) and not set(pairs[1]).intersection(k[0])
                       for k, c in single.items()) == 4
    for i in (1, 2, 3):
        assert all(not c or set(k[0]) != {U, *pairs[i]} for k, c in chain.items())
    # Endpoints are opposite under inversion, including the orientation.
    first, last = [(k, c) for k, c in chain.items()
                   if c and set(k[0]) in ({U, *pairs[0]}, {U, *pairs[4]})]
    (r, m, n), c = first
    other, parity = key([sub(U, x) for x in r], sub(U, m), sub(U, n))
    assert last == (other, -parity*c)
    for i in (1, 3):
        cone(chain, *pairs[i], (100000+i, 0), 4)
    for (rows, m, n), c in chain.items():
        if not c:
            continue
        p = [x[1] for x in rows]
        if max(map(abs, p)) < 1000:
            assert abs(abs(m[1])-D) < 1000 and abs(abs(n[1])-D) < 1000
            continue
        s = sum(p)
        H = 30*(sum(x*x for x in p)+m[1]**2+n[1]**2)-25*s*s+min(s % 6, -s % 6)**2
        assert H < 60*D*D


def run():
    # Bound arithmetic in units of sqrt(r).
    assert D >= 10**7 and 60*D*D >= 6912734
    assert 20*7**2+4*(60*4**2+9) == 4*1214
    assert 1214 < min(20*8**2, 60*5**2)
    assert 3*(6*D+3)+4*40*10**5 < 3*7*D
    cases = list(product((-50, 0, 49), (-1, 1), (-2, 0, 3)))
    for case in cases:
        check_case(*case)
    print("signed cone and four-prism examples", len(cases))
    return len(cases)


if __name__ == "__main__":
    run()
