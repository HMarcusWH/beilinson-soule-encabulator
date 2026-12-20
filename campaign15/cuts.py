"""Checks of the three-row cut argument and glued cycles over an elliptic function field."""
from incidence import Engine, read, record
from complete import types
from pairs import Y, x, y, o, four, orbit, det
from realize import Field, canonical, normalized
from itertools import combinations
from math import gcd
from sympy import Matrix, zeros, eye
import flint as fl
import sys


def symbolic():
    # r = x/(1-x). Deletion gives [r^2]-2[r]-2[-r].
    r = (x, o - x)
    D = x * x - x + o
    roots = [(o - x, D), (x, D), (x * x - x, D)]
    assert all((det(a, b) for a, b in combinations(roots, 2)))
    assert sum((a for a, b in roots)) == D
    for a, b in roots:
        assert a * a * (b - a) == x * x * (x - o) ** 2
    assert roots[1][0] == x * (roots[0][0] + roots[1][0])
    for j, want in enumerate([[(x * x, (o - x) ** 2), r, (-x, o - x)], roots]):
        col = [0] * 3
        F = four(types(j, x))
        for i, v in enumerate(F):
            if j == 1 and i >= 3:
                continue
            k, h = [(k, h) for k, q in enumerate(want) for a, b, h in orbit(q) if not det(v, (a, b))][0]
            col[k] += h * (-1) ** i
        if j == 1:
            assert any((h == 1 and (not det(F[3], (a, b))) for a, b, h in orbit(F[4])))
        assert col == ([1, -2, -2] if j == 0 else [1, 1, 1])
    print('Both deletion identities and all three cubic roots checked', flush=True)


def branch(n, a, engine):
    # The nonzero critical transposition conjugated by the cycles at zero.
    b = n - a
    edges = {(j % a, a + j % b) for j in range(a * b)}
    assert len(edges) == a * b
    # Select a spanning tree and test the rank of the differences.
    M = zeros(n, n - 1)
    tree = [(i, j) for i, j in sorted(edges) if i == 0 or j == a]
    assert len(tree) == n - 1
    for j, (s, t) in enumerate(tree):
        M[s, j] = 1
        M[t, j] = -1
    assert engine.call(M)['rank'] == n - 1
    # Character of powers recovers cycle lengths at 0 and infinity.
    weights = tuple(((a if j % a == 0 else 0) + (b if j % b == 0 else 0) - 1 for j in range(1, n + 1)))
    return weights


def rank(A):
    return fl.fmpz_mat([[int(v) for v in row] for row in A.tolist()]).rank()


def centers(n, engine):
    C = n * eye(n) - Matrix.ones(n)
    # Subtract the last row, then divide by n. The deleted row
    # is minus the sum of the differences. No large pivots are needed.
    reduced = Matrix([list((C[i, :] - C[-1, :]) / n) for i in range(n - 1)])
    assert -Matrix.ones(1, n - 1) * reduced == C[-1, :]
    assert rank(reduced) == rank(C)
    r = engine.call(reduced)
    assert r['rank'] == n - 1 and len(set((v[0] for v in r['kernel']))) == 1
    for j in range(2, min(n, 4) + 1):
        assert engine.call(reduced[:, :j])['rank'] == rank(C[:, :j]) == min(j, n - 1)


def glue(j, engine):
    F = types(j, x)
    g = y * y - x ** 3 + x
    L = [F + [v] for v in [Y, (x + y + o, o)]]
    faces = [[w[:i] + w[i + 1:] for i in range(6)] for w in L]
    P = Field(g, [a for side in faces for W in side for a in four(W)])
    sides = [[P.column(w) for w in side] for side in faces]
    assert sides[0][-1] == sides[1][-1]
    central = sides[0][-1]
    assert len(central) == 3
    Z = sides[0][:5] + sides[1][:5]
    assert len({normalized(v) for v in Z + [central]}) == 11
    A = Matrix(canonical(Z + [central]))
    u = Matrix([1, -1, 1, -1, 1])
    v = Matrix.vstack(u, -u)
    M = A[:, :10]
    assert (M * v).is_zero_matrix
    b = M[:, :5] * u
    assert b == A[:, 10] and sum((bool(x) for x in b)) == 3
    assert M[:, 5:] * u == b
    assert engine.call(M)['rank'] == M.rank()
    # Find the central class by two of the three rows, with all twists.
    proved = 0
    for i, k in combinations(sorted(central), 2):
        data = [v for v, tag in P.options(i, k)]
        rows = sorted(set(central).union(*data))
        target = Matrix([central.get(t, 0) for t in rows])
        N = Matrix([[v.get(t, 0) for v in data] for t in rows])
        assert N.rows <= 24
        r = engine.call(N, target)
        assert 'solution' in r
        assert any((normalized(d) == normalized(central) for d in data))
        proved += 1
    print('cut', j, 'projected rank', M.rank(), 'ten words, two five-word sides, recovered from', proved, 'row pairs')
    return [[list(map(int, row)) for row in A.tolist()], proved]


def tetrahedron(engine):
    # The four triples on four points. A different definition of a triangle
    # orientation only flips columns.
    pairs = list(combinations(range(4), 2))
    triangles = list(combinations(range(4), 3))
    D = zeros(6, 4)
    for i, T in enumerate(triangles):
        for j in range(3):
            D[pairs.index(T[:j] + T[j + 1:]), i] = (-1) ** j
    assert engine.call(D)['rank'] == D.rank() == 3
    assert (D * Matrix([1, -1, 1, -1])).is_zero_matrix
    print('four-row tetrahedron checked')


def main(generate):
    save = 'relations.json.gz'
    native = Engine(None if generate else read(save)[0])
    symbolic()
    tetrahedron(native)
    count = 0
    for n in range(2, 25):
        print('degree', n, flush=True)
        centers(n, native)
        seen = set()
        for a in range(1, n // 2 + 1):
            if gcd(n, a) != 1:
                continue
            wt = branch(n, a, native)
            assert wt not in seen
            seen.add(wt)
            count += 1
    out = [native.records, [glue(j, native) for j in range(2)]]
    assert set(native.records) == native.used
    if generate:
        record(save, out)
    else:
        assert out == read(save)
    print(count, 'coprime shapes,', len(native.used), 'distinct systems')

if __name__ == '__main__':
    main(sys.argv[1:] == ['--generate'])
