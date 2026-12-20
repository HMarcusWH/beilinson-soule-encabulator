"""Exact chart recognition on Q(x,y) and supplied geometrically integral plane curves."""
from pathlib import Path
import sys, json
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign15'))
from incidence import read, record, Engine
from pairs import I, O, U, X, Y, x, y, o, z, det, cross, four
from complete import alg, eq, Partition
from lift import g, coord, pencil, examples, value, pt, add
from sympy import Matrix, Rational
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations


def clean(C):
    return {i: a for i, a in C.items() if a}


def sumcols(terms):
    C = Counter()
    for c, D in terms:
        for i, v in D.items():
            C[i] += c * v
    return clean(C)


def matrix(cols):
    return Matrix([[c.get(i, 0) for c in cols] for i in sorted(set().union(*cols))])


def omit(w, i):
    return w[:i] + w[i + 1:]


def project(a, b):
    assert a or b
    if not b:
        return (1, Q(0))
    return (0, Q(str(a)) / Q(str(b)))


def label(p):
    return value(None if p[0] else p[1])


def edge(i, u, v):
    assert u != v
    return ((i, min(u, v), max(u, v)), 1 if u < v else -1)


class Charts:

    def __init__(self, G, native):
        self.G = G
        self.native = native
        self.gen = []
        self.rows = {}
        self.log = []
        self.P = Partition(G if G else g, [])
        self.P.g = G
        self.P.pt = None

    def change(self, t, r):
        a, b = t
        c, d = r
        polys = [(v % self.G if self.G else v).to_dict() for v in (a * d, b * d, -a * c, -b * c)]
        M = Matrix([[Rational(str(p.get(i, 0))) for p in polys] for i in sorted(set().union(*polys))])
        ids = list(M.T.rref()[1])
        B = M[ids, :]
        if max((len(str(a)) for a in B)) > 7:
            B = B.rref()[0]
        result = self.native.call(B)
        assert result['rank'] == len(ids) in (3, 4)
        if len(ids) == 4:
            return None
        N = Matrix([[Rational(q) for q in row] for row in result['kernel']])
        assert N.shape == (4, 1) and (M * N).is_zero_matrix
        u, v, w, h = N
        assert u * h != v * w
        F = (project(-h, w), project(-v, u), project(h - v, u - w))
        assert eq(cross(*map(label, F), t), r, self.G)
        return F

    def triangle(self, j):
        if j in self.rows:
            return self.rows[j]
        r = self.P.reps[j]
        if alg(r, self.G):
            return None
        for i, t in enumerate(self.gen):
            F = self.change(t, r)
            self.log.append((j, i, None if F is None else list(map(str, F))))
            if F is not None:
                break
        else:
            i = len(self.gen)
            self.gen.append(r)
            F = self.change(r, r)
            self.log.append((j, i, list(map(str, F))))
        self.rows[j] = (i, F)
        return (i, F)

    def faces(self, w):
        L = four(w)
        for a, b in L:
            assert all((v % self.G if self.G else v for v in (a, b, a - b)))
        return self.P.col(L)

    def edges(self, w):
        C = Counter()
        for j, c in self.faces(w).items():
            row = self.triangle(j)
            if row is None:
                continue
            i, F = row
            for u, v in zip(F, F[1:] + F[:1]):
                k, s = edge(i, u, v)
                C[k] += c * s
        return clean(C)

    def boundary(self, T):
        return sumcols(((c, self.faces(w)) for c, w in T))

    def lift(self, T):
        D = self.boundary(T)
        apices = {}
        A = []
        for j, c in D.items():
            row = self.triangle(j)
            if row is None:
                continue
            i, F = row
            p = apices.setdefault(i, F[0])
            if p not in F:
                A.append((-c, [*map(label, (p, *F)), self.gen[i]]))
        assert all((not self.edges(w) for _, w in A))
        B = self.boundary(T + A)
        assert all((alg(self.P.reps[j], self.G) for j in B))
        if not B:
            return (A, [], 0)
        # The controls have rational good points, a stronger property than needed.
        for n, P in enumerate(points(self.G), 1):
            S = []
            for c, w in T + A:
                v = [tuple((f(*P) for f in t)) for t in w]
                if not all((det(a, b) for a, b in combinations(v, 2))):
                    break
                S.append((-c, [label(project(*t)) for t in v]))
            else:
                assert not self.boundary(T + A + S)
                return (A, S, n)
        raise AssertionError('No rational point certified')


def points(G):
    if not G:
        for n in range(2, 50):
            yield (n, n * n + 5)
        return
    assert G == g
    W = pt(1, 10)
    Z = None
    for _ in range(40):
        Z = add(Z, W)
        if Z:
            import flint
            yield tuple((flint.fmpq(t.numerator, t.denominator) for t in Z))


def elliptic():
    for i, Y0, cells in examples():
        P, _, L, _ = read('grids.json.gz')[1][i]
        points0 = {tuple(a): b for a, b in zip(L, cells)}
        T = []
        for j, p in enumerate(P):
            side = [points0[h, p[h]] for h in range(4) if j != h]
            a = [coord(None, v) for v in side]
            b = [coord(Y0, v) for v in side]
            T.append(((-1) ** j, [I, O, U, cross(*a, X), cross(*b, pencil(Y0))]))
        yield T


def test(G, T, native):
    P = Charts(G, native)
    D = matrix([P.faces(w) for _, w in T])
    R = matrix([P.edges(w) for _, w in T])
    v = Matrix([c for c, w in T])
    assert not (D * v).is_zero_matrix and (R * v).is_zero_matrix
    assert native.kernel(R).cols == 1
    assert all((not (R * v - 2 * v[i] * R[:, i]).is_zero_matrix for i in range(len(T))))
    if G:
        assert D.rank() == 4 and R.shape == (30, 4)
    A, S, n = P.lift(T)
    assert A and (not P.boundary(T + A + S))
    assert P.boundary(T + A[1:] + S)
    if S:
        assert P.boundary(T + A)
    C = P.edges(T[0][1])
    i, a, b = next(iter(C))
    for k in ((len(P.gen), a, b), (i, b, a)):
        altered = C.copy()
        altered[k] = altered.pop((i, a, b))
        assert sumcols([(T[0][0], altered)] + [(c, P.edges(w)) for c, w in T[1:]])
    print('lift', D.shape, R.shape, len(P.gen), 'cones', len(A), 'constant terms', len(S), 'point', n)
    return [P.log, len(A), len(S), n]


def main(generate):
    path = '../campaign16/edges.json.gz'
    native = Engine(None if generate else read(path)[0])
    data = [test(g, T, native) for T in elliptic()]
    w = [I, O, U, (3 * o, o), X, Y]
    P = Charts(None, native)
    assert not sumcols((((-1) ** i, P.edges(omit(w, i))) for i in range(6)))
    data.append(test(None, [((-1) ** i, omit(w, i)) for i in range(4)], native))
    assert P.P.add((2 * o, o))[1] == 0
    assert P.change(X, (x * x, o)) is None
    assert P.change(X, (x + 3 * o, 2 * x + o)) is not None
    assert native.used == set(native.records)
    out = json.loads(json.dumps([native.records, data]))
    if generate:
        record(path, out)
    else:
        assert out == read(path)
    print('chart systems', len(native.records))

if __name__ == '__main__':
    main('--generate' in sys.argv)
