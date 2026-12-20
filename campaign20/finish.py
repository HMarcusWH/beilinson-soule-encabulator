"""Direct signed six-point certificates on exceptional curve components."""
from multiple import poly, eq, point, orbit, det, four, I, O, U
from pairs import cross
from complete import Partition
from collections import defaultdict


class ExactPartition(Partition):

    def __init__(self, g):
        self.g = g
        self.hash = defaultdict(list)
        self.n = 0
        self.reps = []
        self.pt = None
from itertools import permutations, combinations
from sympy import Matrix


def omit(w, i):
    return w[:i] + w[i + 1:]


def recover(g, ws, i, j):
    A, B = (ws[i], ws[j])
    for a in range(5):
        L = omit(A, a)
        r = cross(*L)
        for b in range(5):
            d = cross(*omit(B, b))
            if not any((eq((u, v), r, g) for u, v, e in orbit(d))):
                continue
            for Y in permutations(omit(B, b)):
                if not eq(cross(*Y), r, g):
                    continue
                S = [I, O, U, r, cross(*L[:3], A[a]), cross(*Y[:3], B[b])]
                if not eq(S[-1], S[-2], g):
                    yield S


def rational(f):
    if min(f.degrees()) == 1:
        return True
    if 2 not in f.degrees():
        return False
    q = list(f.degrees()).index(2)
    a, L = f.discriminant(q).factor()
    return sum((t.total_degree() for t, k in L if k % 2)) < 3


def classify(h, M, raw):
    g = poly(h) if h else None
    if g and rational(g):
        return ['rational']
    W = [[tuple((poly(k) for k in r)) for r in v] for v in raw]
    A = Matrix(M)
    K, = A.nullspace()
    for i in [2, 3]:
        for L in combinations(range(6), i):
            if sum((bool(c) for c in A[:, L] * K[list(L), :])) <= 3:
                return ['cut', list(L)]
    # For five distinct orbits their matching gives the only possible point permutation.
    for i, j in [(0, 1)]:
        for index, S in enumerate(recover(g, W, i, j)):
            faces = [omit(S, q) for q in range(6)]
            T = [four(w) for w in W + faces]
            P = Partition(g, sum(T, [])) if g else ExactPartition(None)
            F = [tuple((P.add(r)[0] for r in C)) for C in T]
            assert all((len(set(r)) == 5 for r in F[:6]))
            ids = {tuple(sorted(q)): a for a, q in enumerate(F[:6])}
            assert len(ids) == 6
            answer = [0] * 6
            for n, (w, r) in enumerate(zip(faces, F[6:])):
                a = ids.get(tuple(sorted(r)))
                if a is None:
                    break
                p = [F[a].index(v) for v in r]
                V = [W[a][k] for k in p]
                if not all((eq(cross(*w[:3], w[k]), cross(*V[:3], V[k]), g) for k in (3, 4))):
                    break
                answer[a] += (-1) ** (n + sum((u > v for u, v in combinations(p, 2))))
            else:
                if answer[0] and Matrix(answer) == K * answer[0] / K[0]:
                    return ['literal', index, answer]
    return ['pending', h]
