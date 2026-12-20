"""Finite Galois descent tests in rational group algebras. Keep the common kernel."""
from itertools import permutations, combinations
from sympy import Matrix, Rational, eye, zeros
from search import Engine, read, record
import sys


def mul(a, b):
    return tuple((a[i] for i in b))


def average(G, H):
    assert H and all((mul(a, b) in H for a in H for b in H))
    A = zeros(len(G))
    for j, b in enumerate(G):
        for a in H:
            A[G.index(mul(a, b)), j] += Rational(1, len(H))
    assert A == A.T and A * A == A
    return A


def action(G, P):
    # Recover the element of Q[G] by applying the endomorphism to the identity.
    e = G.index(tuple(range(len(G[0]))))
    return sum((P[G.index(a), e] * average_column(G, a) for a in G), zeros(len(G)))


def average_column(G, a):
    A = zeros(len(G))
    for j, b in enumerate(G):
        A[G.index(mul(a, b)), j] = 1
    return A


def check(G, H, engine):
    A = [average(G, h) for h in H]
    L = sum(A, zeros(len(G)))
    r = engine.call(L)
    K = Matrix(len(G), len(G) - r['rank'], [Rational(v) for row in r['kernel'] for v in row])
    I = eye(len(G))
    P = K * (K.T * K).inv() * K.T if K.cols else zeros(len(G))
    assert P == P.T and P * P == P and (P == action(G, P))
    assert all(((P * h).is_zero_matrix and (h * P).is_zero_matrix for h in A))
    T = (L + P).inv()
    assert T == action(G, T) and T * L == L * T == I - P
    if len(A) == 2 and A[0] * A[1] != A[1] * A[0]:
        wrong = (I - A[0]) * (I - A[1])
        assert wrong != P and any((wrong * h != zeros(len(G)) for h in A))
    return K.cols


def test(engine):
    for n in (3, 4):
        G = list(permutations(range(n)))
        H = [[s for s in G if s[i] == i] for i in range(n)]
        for size in range(1, n + 1):
            ranks = {check(G, L, engine) for L in combinations(H, size)}
            assert len(ranks) == 1
            q = ranks.pop()
            print('S', n, 'point stabilizers', size, 'remainder', q)
            assert q == len(G) - 1 - min(size, n - 1) * (n - 1)
        if n == 3:
            even = [s for s in G if sum((a > b for i, a in enumerate(s) for b in s[i + 1:])) % 2 == 0]
            assert check(G, H + [even], engine) == 0
    V = [tuple((j ^ i for j in range(4))) for i in range(4)]
    for i in [1, 2, 3]:
        assert check(V, [[V[0], h] for h in V[1:i + 1]], engine) == 3 - i
    print(len(engine.used), 'distinct systems, including noncommuting products')

if __name__ == '__main__':
    save = 'trace.json.gz'
    generate = sys.argv[1:] == ['--generate']
    engine = Engine(None if generate else read(save))
    test(engine)
    assert engine.used == set(engine.records)
    if generate:
        record(save, engine.records)
