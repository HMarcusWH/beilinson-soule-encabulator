"""Test all four deformations on one smooth cubic with explicit cross-ratios."""
from incidence import read, record, Engine
from pairs import I, O, U, X, x, y, o, cross, four, det
from realize import Field, canonical
from fractions import Fraction as Q
from sympy import Matrix
from collections import defaultdict
import sys
# v^2 = u (u+1) (u+49). None is the origin of the cubic.
g = y * y - x * (x + o) * (x + 49 * o)


def pt(u, v):
    assert v * v == u * (u + 1) * (u + 49)
    return (Q(u), Q(v))


def neg(A):
    return None if A is None else (A[0], -A[1])


def slope(A, B):
    if A is None or B is None:
        return None
    u, v = A
    if u != B[0]:
        return (v - B[1]) / (u - B[0])
    if not v or v != B[1]:
        return None
    return (3 * u * u + 100 * u + 49) / (2 * v)


def add(A, B):
    if A is None:
        return B
    if B is None:
        return A
    h = slope(A, B)
    if h is None:
        return None
    u = h * h - 50 - A[0] - B[0]
    return pt(u, h * (A[0] - u) - A[1])


def value(q):
    return I if q is None else (o * q.numerator, o * q.denominator)


def coord(D, A):
    if D is None:
        return value(None if A is None else A[0])
    return value(slope(neg(D), A))


def pencil(D):
    if D is None:
        return X
    u, v = D
    return ((v.denominator * y + o * v.numerator) * u.denominator, (u.denominator * x - o * u.numerator) * v.denominator)


def examples():
    E = [None, pt(0, 0), pt(-1, 0), pt(-49, 0)]
    P = pt(1, 10)
    Z = pt(7, 56)
    assert add(Z, Z) == E[1]
    yield (0, add(P, P), E)
    yield (0, add(P, P), [add(P, v) for v in E])
    a = add(P, neg(Z))
    b = add(a, neg(Z))
    c = add(b, neg(Z))
    yield (2, Z, [neg(a), a, neg(b), b, c, neg(c), neg(P), P])
    h = add(P, E[2])
    u = add(P, E[1])
    v = add(h, E[1])
    yield (4, E[1], [v, neg(v), neg(h), h, u, neg(u), neg(P), P])


def check(G, Y, cells, engine):
    P, _, L, _ = G
    assert len(set(cells)) == len(L)
    A = {tuple(k): v for k, v in zip(L, cells)}
    C = Field(g, [])
    C.pt = None
    terms = []
    triangles = defaultdict(list)
    for i, perm in enumerate(P):
        side = [A[j, perm[j]] for j in range(4) if j != i]
        a = [coord(None, p) for p in side]
        b = [coord(Y, p) for p in side]
        w = [I, O, U, cross(*a, X), cross(*b, pencil(Y))]
        terms.append(((-1) ** i, w))
        assert len(C.column(w)) == 5
        triangles[None].append(((-1) ** i, a))
        triangles[Y].append((-(-1) ** i, b))
        for j, r in enumerate(side):
            p, q = side[:j] + side[j + 1:]
            d = add(Y, neg(add(p, q)))
            F = [coord(d, v) for v in (neg(q), neg(p), r)]
            face = cross(*F, pencil(d))
            assert not det(face, four(w)[j]) % g
            triangles[d].append(((-1) ** (i + j), F))
    for D, faces in triangles.items():
        anchor = faces[0][1][0]
        for c, F in faces:
            if all((det(anchor, v) for v in F)):
                terms.append((-c, [anchor, *F, pencil(D)]))
    cols = [C.column(w) for c, w in terms]
    M = Matrix(canonical(cols))
    coeff = Matrix([c for c, w in terms])
    assert (M * coeff).is_zero_matrix
    assert not (M[:, 1:] * coeff[1:, :]).is_zero_matrix
    rank = engine.call(M)['rank']
    assert rank == M.rank()
    print('lift', len(cells), 'cells', len(triangles), 'pencils', M.shape, rank, flush=True)
    return [len(cells), len(triangles), list(M.shape), rank]


def main(generate):
    grid = read('grids.json.gz')[1]
    save = 'lift.json.gz'
    native = Engine(None if generate else read(save)[0])
    data = [check(grid[i], Y, A, native) for i, Y, A in examples()]
    assert native.used == set(native.records)
    out = [native.records, data]
    if generate:
        record(save, out)
    else:
        assert out == read(save)

if __name__ == '__main__':
    main(sys.argv[1:] == ['--generate'])
