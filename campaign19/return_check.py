"""Reconstruct full signed projective matrices and check the original correction identities."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign18'))
from glue import rank, lower
from atlas import Atlas, G, labels, systems
from edges import I, O, U, X, Y, x, y, o, Engine, Matrix, matrix, eq, read, record
from model import components, words, boundary, inversion, h


def projective(A):
    n = len(A.L)
    cols = []
    for w in words(n, 5):
        j, s = A.column(w)
        cols.append({j: s} if s else {})
    return matrix(cols)


def affine(A):
    cols = []
    for w in words(len(A.L), 3):
        if 0 in w:
            cols.append({})
        else:
            j, s = A.signed((0,) + w)
            cols.append({j: s} if s else {})
    return matrix(cols)


def lift_test(L, native):
    A = Atlas(L, True)
    P = projective(A)
    V = Atlas(L)
    Q0 = projective(V)
    # Normalize each projective class by a literal occurrence.
    n = len(L)
    D6 = boundary(n, 6)
    F = []
    for w in words(n, 4):
        j, s = A.signed(w)
        F.append({j: s} if s else {})
    D4 = matrix(F)
    literal = [words(n, 5).index(w) for w, C in A.reps]
    D = D4 * boundary(n, 5)
    assert D[:, literal] * P == D
    sel = Q0[:, literal]
    assert sel * P == Q0
    E = matrix([C for w, C in A.reps])
    # The two passes discover functions in different orders.
    change = [A.edge(r) for r in V.sample_functions]
    converted = [{change[j][0]: change[j][1] * c for j, c in C.items()} for w, C in V.reps]
    assert len(set((i for i, s in change))) == len(change)
    assert matrix(converted) * sel == E
    B = P * D6
    assert (D[:, literal] * B).is_zero_matrix
    # Lift the entire deletion basis, retaining auxiliary rows. A reduced
    # preimage with coefficient vector u lifts to the full cycle B*u.
    assert sel * B == Q0 * D6 and (E * B).is_zero_matrix
    I = list((sel * B).rref()[1])
    assert len(I) == sel.rows - rank(E)
    assert lower(sel * B[:, I], native) == len(I)
    assert (D[:, literal] * B[:, I]).is_zero_matrix
    return [P.rows, sel.rows, len(I), len(I) - rank(sel * B[:, I])]


def triangles(L, native):
    n = len(L)
    A = Atlas(L, True)
    P = projective(A)
    F = affine(A)
    inv = (1, 0, 2, 3, 5, 4, 7, 6, 9, 8)
    assert all((eq(L[j], L[i][::-1], G) for i, j in enumerate(inv)))
    T, C, Z = components(inv)
    V = native.kernel(F * C)
    c = C * V
    z = h(n, 4, 0) * h(n, 3, 1) * c
    d3 = boundary(n, 3)
    d5 = boundary(n, 5)
    d6 = boundary(n, 6)
    goal = (h(n, 3, 1) - h(n, 3, 0)) * c
    assert c.rank() == V.cols and z == 2 * Z * V
    assert (d3 * c).is_zero_matrix and (F * c).is_zero_matrix and (inversion(inv, 3) * c == -c)
    assert d5 * z == goal
    M = P * d6
    A0 = P * z
    J = list(A0.rref()[1])
    if not J:
        assert (P * z).is_zero_matrix and d5 * z == goal
        return [V.cols, 0, len(z.todok()), 0, []]
    U = []
    for j in J:
        u, err = native.solve(M, A0[:, j])
        assert err is None
        U.append(u)
    K = A0[:, J]
    ids = list(K.T.rref()[1])
    u = Matrix.hstack(*U) * K[ids, :].inv() * A0[ids, :]
    w = z - d6 * u
    assert (P * w).is_zero_matrix and d5 * w == goal
    # Mutations must break the identity being checked.
    i, j = next(((i, j) for i, j in u.todok() if not M[:, i].is_zero_matrix))
    assert not (P * w[:, j] + M[:, i] * u[i, j]).is_zero_matrix
    a, b = next(iter(w.todok()))
    assert not (d5 * w[:, b] - goal[:, b] - 2 * w[a, b] * d5[:, a]).is_zero_matrix
    return [V.cols, len(J), len(w.todok()), len(u.todok()), [[i, j, str(t)] for (i, j), t in sorted(u.todok().items())]]


def main(generate):
    path = '../campaign19/return.json.gz'
    native = Engine(None if generate else read(path)[0])
    rows = []
    for name, I0 in systems():
        L = [labels[i] for i in I0]
        r = lift_test(L, native)
        print(name, r, flush=True)
        rows.append(r)
    for t in [(x * y, o), (o - x, o), (x + y, o), (x - y, o), (x * x, o)]:
        L = [I, O, U, (-o, o), X, X[::-1], Y, Y[::-1], t, t[::-1]]
        r = triangles(L, native)
        print('triangles', r[:4], flush=True)
        rows.append(r)
    import atlas
    global G
    G = atlas.G = x * x * y - x * y * y - x * y + o
    L = [I, O, U, (-o, o), X, X[::-1], Y, Y[::-1], (x * y, o), (o, x * y)]
    r = triangles(L, native)
    assert r[1] > 0
    print('second curve', r[:4], flush=True)
    rows.append(r)
    assert native.used == set(native.records)
    out = [native.records, rows]
    if generate:
        record(path, out)
    else:
        assert out == read(path)
    print('return certificates', len(native.records))

if __name__ == '__main__':
    main('--generate' in sys.argv)
