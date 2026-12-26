"""Check the integral height reduction in BALANCED.md.

    .venv/bin/python -B roadmap/elliptic_balance.py
    .venv/bin/python -B roadmap/elliptic_balance.py --engine

Check rounded ties, both cone rules, and a finite mixed block by exact
ranks. Exercise the six-prism inequalities including all eight other faces.
The geometric existence and sign arguments are in the proofs.
"""
import argparse
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat

from elliptic_sums import certify


def dist(s):
    return min(s % 6, (-s) % 6)


def box(s):
    return {i for i in range(s//6-1, s//6+2) if abs(s-6*i) <= 4}


def height(p, m, n):
    s = sum(p)
    assert s == m+n
    return 30*(sum(x*x for x in p)+m*m+n*n)-25*s*s+dist(s)**2


def rounded():
    for s in range(-1, 5):
        R = box(s)
        two = {a+b for a, b in product(R, repeat=2)}
        three = {x+a for x in two for a in R}
        assert R == ({0} if s <= 1 else {0, 1})
        for a, b in product(R, repeat=2):
            if (s-a-b) % 2 == 0:
                assert (s-a-b)//2 in two
        for a in R:
            for m in three:
                assert abs(3*(m-a)-s) <= 7 and abs(2*m-s) <= 4
            for b in (-2, -1, 0, 1, 2):
                change = 35*b*b+10*(s-6*a)*b+dist(s+b)**2-dist(s)**2
                tie = b == 0 or (abs(b) == 1 and -b*(s-6*a) in (3, 4))
                assert change >= 0 and (change == 0) == tie
                if tie:
                    assert box(s+b) == R and a-b in R
        for t in R:
            if abs(6*t-s) > 3:
                continue
            for delta in range(-2, 3):
                tie = abs(6*t-s+5*delta) <= 3
                assert tie == (t+delta in R)
                if tie:
                    assert box(s+delta) == R and 2*t+delta in two
    # Compare literal heights of every switch with formula (2).
    for P in product(range(-2, 3), repeat=5):
        if sum(P) % 2:
            continue
        M = sum(P)//2
        for i, j in combinations(range(5), 2):
            p = [v for k, v in enumerate(P) if k not in (i, j)]
            H = height(p, M-P[i], M-P[j])
            s = sum(p)
            base = 30*sum(v*v for v in P)-24*M*M
            assert H == base-(5*s-6*M)**2+dist(s)**2 <= base


def cones():
    for l in (1, 2):
        for D in range(-1, l+2):
            for marks in product((0, 1), repeat=l):
                if abs(sum(marks)-D) > 1:
                    continue
                old = (int(D >= l),)+marks
                C = sum(old)
                assert C in (D, D+1) or (C == D-1 == 0) or (C == D+2 == l+1)
                # A different coordinate can require the second cone.
                new = int(C <= D)
                for i in range(l+1):
                    face = (new,)+old[:i]+old[i+1:]
                    count = sum(face)
                    assert count in (D, D+1)
                    for bit in face:
                        u = 3+D-count+bit
                        assert 2 <= u <= 4 and abs(u-6*bit) <= 3


def mixed_block():
    # Two distinct marked fibres for each of the eight bit patterns.
    vertices = list(product((0, 1), repeat=3))*2
    edges = list(combinations(range(len(vertices)), 2))
    triples = [q for q in combinations(range(len(vertices)), 3)
               if all(len({vertices[i][j] for i in q}) == 2 for j in range(3))]
    J = fmpz_mat(len(vertices), len(edges))
    S = fmpz_mat(len(edges), len(triples))
    index = {e: k for k, e in enumerate(edges)}
    for k, (i, j) in enumerate(edges):
        J[i, k], J[j, k] = -1, 1
    for k, (i, j, h) in enumerate(triples):
        S[index[i, j], k] = S[index[j, h], k] = 1
        S[index[i, h], k] = -1
    return J, S


def check_block(J, S, engine=False):
    assert (J*S).is_zero(), "uncancelled active deletion"
    a, b = J.rank(), S.rank()
    ranks = a, b, J.ncols()-a-b
    assert ranks == (15, 105, 0)
    if engine:
        certify(J.tolist(), S.tolist(), ranks, None)
    return ranks


def prisms():
    # Doubled centered coordinates so half-integral shifts are exact.
    for c, a, b in product(range(-4, 5), range(-1, 2), range(-1, 2)):
        for x in (c, a, -c):
            bound = 36*(x*x+b*b)-48*x*b-20*c*c+4*9
            assert bound <= 4*130
            assert max(abs(4*x-b), abs(4*b-x), abs(x+b)) <= 17
    assert (2*5*4-17)**2 > 4*130
    # Geometric labels can be distinct even for equal numerical grades.
    for p1, p2, p3, m in product(range(-2, 3), repeat=4):
        s, u, v = p1+p2+p3, p2-p3, 2*m-(p1+p2+p3)
        if p1 not in {a+b for a, b in product(box(s), repeat=2)}:
            continue
        c = s-3*p1
        a, b = c % 2, (c+p1) % 2
        assert abs(c) <= 4
        start = height((p1, p2, p3), m, s-m)
        assert 4*start == 60*(u*u+v*v)+20*c*c+4*dist(s)**2
        for x in (c, a, -c):
            raw = [0, x+u, x-u, b+v, b-v]
            assert all(y % 2 == 0 for y in raw)
            P = [p1+y//2 for y in raw]
            assert sum(P) % 2 == 0
            M = sum(P)//2
            lateral = []
            for i, j in combinations(range(5), 2):
                if (i, j) in ((1, 2), (3, 4)):
                    continue
                q = [p for k, p in enumerate(P) if k not in (i, j)]
                h = height(q, M-P[i], M-P[j])
                t = 2*(5*sum(q)-6*M)
                lateral.append(t)
                assert 4*(h-start) == (36*(x*x+b*b)-48*x*b-20*c*c-t*t
                                        +4*(dist(sum(q))**2-dist(s)**2))
            expected = [-x+4*b+i*5*u for i in (-1, 1)]
            expected += [4*x-b+i*5*v for i in (-1, 1)]
            expected += [-x-b+5*(i*u+j*v) for i, j in product((-1, 1), repeat=2)]
            assert sorted(lateral) == sorted(expected)


def run(engine=False):
    rounded()
    cones()
    prisms()
    J, S = mixed_block()
    ranks = check_block(J, S, engine)
    print("mixed block:", S.ncols(), "triangles, ranks and gap", ranks)
    return ranks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    run(parser.parse_args().engine)
