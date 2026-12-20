"""Identify the seven rows of a triple match from two outgoing rows."""
from multiple import column, pair, select, meet, distinct, poly, rows, orbit, det, x, y, o, fl, product, combinations, read, record, Engine, sys
from collections import defaultdict, Counter
from sympy import Matrix, Rational
import json


def triples():
    A, B = [column(w, c) for w, c in zip(pair(1), (1, -1))]
    for (p, P), (q, Q) in product(select(A[:3], 1), select(B[:3], 1)):
        for f, _ in meet(p, q, None):
            assert f is not None
            if distinct(tuple((i for i, c in A + Q)), f):
                yield (poly(f), P, Q, A + Q)


def powers(U, V, d, e):
    return [U[0] ** i * U[1] ** (d - i) * V[0] ** j * V[1] ** (e - j) for i in range(d + 1) for j in range(e + 1)]


def nullspace(P, f, native):
    L = [(a % f).to_dict() for a in P]
    M = Matrix([[Rational(str(p.get(k, 0))) for p in L] for k in sorted({k for p in L for k in p})])
    V = native.kernel(M)
    assert (M * V).is_zero_matrix
    return V


def linear(L, v):
    return sum((a * fl.fmpq(int(b.p), int(b.q)) for a, b in zip(L, v)))


def inverse(f, r, s, t, native):
    F = powers(r, s, 1, 2)
    L = powers((x, o), (y, o), 1, 2)
    V = nullspace(F + [t * p for p in F], f, native)
    for i in range(V.cols):
        a, b = (V[:6, i], -V[6:, i])
        if linear(F, b) % f:
            assert not (linear(F, a) - t * linear(F, b)) % f
            return (linear(L, a), linear(L, b))
    raise AssertionError('no certified inverse')


def subst(P, X, Y, d, e):
    assert P.degrees()[0] <= d and P.degrees()[1] <= e
    return sum((c * X[0] ** i * X[1] ** (d - i) * Y[0] ** j * Y[1] ** (e - j) for (i, j), c in P.to_dict().items()))


def subpair(L, X, Y):
    d, e = map(max, zip(*(a.degrees() for a in L)))
    return tuple((subst(a, X, Y, d, e) for a in L))


def compatible(f, A, B):
    for W in (A, B):
        assert len(W) == 7
        assert all((w % f for a, b in W for w in (a, b, a - b)))
        assert not any((not det(h, (a, b)) % f for h, k in combinations(W, 2) for a, b, s in orbit(k)))
    return all((any((not det(h, (a, b)) % f for k in B for a, b, s in orbit(k))) for h in A))


def main(generate):
    saved = '../campaign20/links.json.gz'
    native = Engine(None if generate else read(saved)[0])
    groups = defaultdict(list)
    archive = []
    for f, A, B, allrows in triples():
        for (i, c), (j, d) in product(A, B):
            r, s = (rows[i], rows[j])
            K = nullspace(powers(r, s, 3, 3), f, native)
            assert K.shape == (16, 1)
            rel = linear(powers((x, o), (y, o), 3, 3), K)
            assert tuple(rel.degrees()) == (3, 3)
            assert not subst(rel, r, s, 3, 3) % f
            X, Y = [inverse(f, r, s, t, native) for t in (x, y)]
            transforms = defaultdict(list)
            for u, v in [((x, o), (y, o)), ((y, o), (x, o))]:
                for (a, b, e), (l, m, n) in product(orbit(u), orbit(v)):
                    P = subst(rel, (a, b), (l, m), 3, 3)
                    key = str(P / P.leading_coefficient())
                    transforms[key].append(((a, b), (l, m)))
            key = min(transforms)
            F = poly(key)
            for U, V in transforms[key]:
                x1, y1 = [subpair(L, U, V) for L in (X, Y)]
                image = [subpair(rows[j], x1, y1) for j, _ in allrows]
                G = groups[key]
                assert compatible(F, G[0] if G else image, image)
                G.append(image)
            archive.append([str(f), [str(a) for a in r + s + X + Y], key, len(transforms[key])])
    print('pairs of arms', len(archive), 'canonical curves', len(groups), 'images', list(map(len, groups.values())), 'native', len(native.records))
    assert len(archive) == 48 and sorted(map(len, groups.values())) == [36] * 4
    assert native.used == set(native.records)
    data = [native.records, archive]
    if generate:
        record(saved, data)
    else:
        assert data == read(saved)

if __name__ == '__main__':
    main('--generate' in sys.argv)
