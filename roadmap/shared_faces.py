"""Shared elliptic faces in rank five and the inverse-transpose comparison.

    python3 -IB roadmap/shared_faces.py --engine ../Riemann-Encabulator-2

See SHARED-FACES.md and TORUS-CYCLES.md. Test seven degree-six
functions over Q on y^2=x^3+17. Verify nonvanishings by good reduction,
incidence over Q, and a deletion cycle with a nonzero fourth wedge.
"""
import argparse
from collections import Counter
from functools import lru_cache
import importlib.util
from itertools import combinations, permutations
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import terminal_differential as td
from matrix_loops import apply, load_engine, modular_rank, rank
from plucker_reduction import combine, degree, plus, prod as times_poly, times, trim

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


P = td.P
POOL = tuple(range(7))
FACES = list(combinations(POOL, 5))
COORDS = [(f, i) for f in FACES for i in f]
# Coefficients in 1, x, x^2, x^3 and y, xy.
HIGH = (
    td.H,
    ((-8, 2, 17, 1), (21, -6)),
    ((5, -31, -8, 1), (3, 10)),
    ((-14, 1, 23, 1), (-6, -8)),
    ((26, 13, -18, 1), (7, 14)),
    ((7, -20, -23, 1), (18, 9)),
    ((19, -4, 17, 1), (-15, 17)),
)
ONE = ((1,), ())
L4 = (ONE, ((0, 1), ()), ((0, 0, 1), ()), ((), (1,)))
L5 = L4+(((), (0, 1)),)
L6 = L5+(((0, 0, 0, 1), ()),)


def omit(t, i):
    return tuple(x for x in t if x != i)


def sign(t, i):
    return (-1)**t.index(i)


def poly_mod(v, f):
    v = list(v)
    inv = pow(f[-1], -1, P)
    while len(v) >= len(f):
        q = v[-1]*inv % P
        start = len(v)-len(f)
        for i, t in enumerate(f):
            v[start+i] -= q*t
        v.pop()
    return tuple(c % P for c in v)+(0,)*(len(f)-1-len(v))


@lru_cache(None)
def simple(d):
    # At d=a+by=0, substitute y=-a/b. No division in the zero algebra.
    a, b = d
    f = plus(times_poly(a, a), times_poly(td.pd.CURVE, times_poly(b, b)), -1)
    n = degree(d)
    assert len(f) == n+1 and f[-1] % P
    for v in (b, tuple(i*x for i, x in enumerate(f) if i)):
        assert modular_rank([poly_mod((0,)*j+v, f) for j in range(n)], P) == n
    return f


@lru_cache(None)
def value(c, d):
    if d == td.H:
        return tuple(sum((y**e)*a*(x**i) for e, v in enumerate(c) for i, a in enumerate(v)) % P
                     for x, y in td.pd.POINTS)
    a, b = d
    return poly_mod(plus(times_poly(c[0], b), times_poly(c[1], a), -1), simple(d))


@lru_cache(None)
def unit(c, d):
    v = value(c, d)
    if d == td.H:
        return all(v)
    f = simple(d)
    return modular_rank([poly_mod((0,)*i+v, f) for i in range(degree(d))], P) == degree(d)


def independent(cols, d):
    assert all(unit(t, d) for t in cols)
    assert modular_rank([value(t, d) for t in cols], P) == len(cols)


def determinant(mat):
    if len(mat) == 1:
        return mat[0][0]
    return sum((-1)**i*c*determinant([r[:i]+r[i+1:] for r in mat[1:]])
               for i, c in enumerate(mat[0]))


def lifts(s, cols):
    # Compute the common scaling over Q. Use the same power of b[1]
    # for every input: pseudo-division by variable powers is not linear.
    def rem(v):
        for d in (12, 11, 10, 9, 8, 7, 5):
            e = d-5
            w = ((0,)*(e//2)+(1,), ()) if not e % 2 else ((), (0,)*((e-3)//2)+(1,))
            row = v[d % 2]
            j = d//2 if not d % 2 else (d-3)//2
            c = row[j] if j < len(row) else 0
            v = combine(td.scale(v, s[1][1]), td.scale(times(s, w), c))
        assert degree(v) <= 6 and len(v[1]) <= 1
        return v
    basis = L4+(L6[-1],)
    rows = []
    for c in cols:
        vs = [rem(times(c, t))[0] for t in basis]
        rows.append([a[3] if len(a) > 3 else 0 for a in vs])
    u = [(-1)**i*determinant([r[:i]+r[i+1:] for r in rows]) for i in range(5)]
    alpha = td.normalize((trim(u[:3]+[u[4]]), trim([u[3]])))
    assert unit(alpha, s)
    lifted = tuple(td.normalize(rem(times(alpha, c))) for c in cols)
    assert all(degree(t) == 4 for t in lifted)
    independent(lifted, s)
    return lifted


def geometry():
    assert all(P % a for a in range(2, 1001))
    assert len(set(td.pd.POINTS)) == 6 and not any(value(td.H, td.H))
    assert all(y*y == x**3+17 for x, y in td.pd.POINTS)
    for i, h in enumerate(HIGH):
        # The distinct high divisors are simple and disjoint. The six
        # remaining entries give general subsets in one hyperplane.
        assert degree(h) == 6
        others = [HIGH[j] for j in POOL if j != i]
        for c in combinations(others, 5):
            independent(c, h)
        # No two ratios of different ordered labels agree up to scalar.
        ratios = list(permutations(others, 2))
        for (u, v), (w, z) in combinations(ratios, 2):
            assert modular_rank([value(times(u, z), h), value(times(w, v), h)], P) == 2

    hits = Counter()
    b_labels, c_labels = {}, set()
    for f in FACES:
        for i, j in combinations(f, 2):
            h, k = HIGH[i], HIGH[j]
            s = combine(k, h)
            assert degree(s) == 5
            tail = omit(omit(f, i), j)
            cols = (h,)+tuple(combine(HIGH[l], h) for l in tail)
            other = (k,)+tuple(combine(HIGH[l], k) for l in tail)
            assert all(value(a, s) == value(b, s) for a, b in zip(cols, other))
            independent(cols, s)
            assert sign(f, i)*sign(omit(f, i), j) == -sign(f, j)*sign(omit(f, j), i)
            v = lifts(s, cols)
            for u, d in enumerate(v):
                out = [s]+[t for l, t in enumerate(v) if l != u]
                td.check_units(out, d)
                td.good(out, d, flags=(u == 0))
                hits['C' if u else 'B'] += 2
                if u == 0:
                    assert d not in b_labels
                    b_labels[d] = (f, i, j)
                else:
                    c_labels.add(d)
    assert hits == {'B': 420, 'C': 1260}
    assert len(b_labels) == 210 and set(b_labels).isdisjoint(c_labels)
    return sorted(b_labels.values()), len(c_labels)


def matrices(edges):
    # Absorb the evaluation sign at i. At each (f,i) the lower
    # determinant for (i,j) has one opposite occurrence at (f,j).
    tests = {key: {} for key in COORDS}
    for f, i, j in edges:
        tests[f, i]['B', f, i, j] = 1
        tests[f, j]['B', f, i, j] = -1
    assert rank(tests.values()) == 84
    for f, i in COORDS:
        for j in omit(f, i):
            g = omit(f, j)
            c = sign(f, i)*sign(omit(f, i), j)
            assert c == -sign(g, i)*sign(f, j)
            tests[f, i]['D', g, i] = sign(f, j)
    incoming = []
    for u in combinations(POOL, 6):
        v = {(omit(u, j), i): sign(u, j) for j in u for i in omit(u, j)}
        assert len(v) == 30 and not apply(tests, v)
        incoming.append(v)
    return tests, incoming


def certify(root, tests, incoming):
    spec = importlib.util.spec_from_file_location('face_rank', root/'verification'/'check_linear.py')
    linear = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(linear)
    rows = {r: i for i, r in enumerate(sorted(set().union(*tests.values())))}
    entries = sorted([rows[key], j, c] for j, v in enumerate(COORDS) for key, c in tests[v].items())
    mat = linear.Matrix({'rows': len(rows), 'columns': len(COORDS), 'entries': entries})
    assert (mat.rows, mat.columns) == (350, 105)
    left, right, free = [], [], []
    for f in FACES:
        for i in f[1:]:
            left.append(rows['B', f, f[0], i])
            right.append(COORDS.index((f, i)))
    assert len(left) == 84 and linear._unit_incidence_minor(mat, left, right)
    for f in FACES:
        j = COORDS.index((f, f[0]))
        if f[0] == 0:
            left.append(rows['D', f[1:], f[1]])
            right.append(j)
        else:
            free.append(j)
    vectors = [[[i, v[k]] for i, k in enumerate(COORDS) if k in v] for v in incoming[:-1]]
    cert = {'rank': 99, 'prime': 101, 'minor': {'rows': left, 'columns': right},
            'kernel': {'free_columns': free, 'vectors': vectors}}
    assert linear.check_rank(mat, cert)[0] == 99
    vectors[0][0][1] *= -1
    try:
        linear.check_rank(mat, cert)
    except linear.Rejected:
        pass
    else:
        raise AssertionError('Reversed sign was accepted')


def parity(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def torus_cube(n, engine=None):
    # The i-th direction is diag(1,p_i,...,p_i^n) on n+1 blocks.
    primes = (2, 3, 5, 7)[:n]
    paths, face_map = {}, {}
    total = 0
    idx = tuple(range(n+1))
    for p in permutations(range(n)):
        paths[p] = parity(p)
        ts = [prod(primes[i] for i in p[:j]) for j in idx]
        a = tuple(tuple(t**i for t in ts) for i in idx)
        # Dual column j is the polynomial vanishing at all t_l except t_j.
        # It is a kernel vector when the j-th section vanishes.
        dual = []
        for j in idx:
            v = (1,)
            for l in omit(idx, j):
                v = times_poly(v, (-ts[l], 1))
            assert all(v)
            assert all(bool(td.dot(v, col)) == (j == l) for l, col in enumerate(zip(*a)))
            dual.append(v)
        # A first-coordinate normalization leaves the t's in coordinate 1.
        exps = [tuple(int(i in p[:j]) for i in range(n)) for j in idx]
        assert [prod(q**e for q, e in zip(primes, v)) for v in exps] == ts
        total += paths[p]*determinant(exps[1:])
        face_map[p] = {}
        for j in idx:
            vs = [exps[l] for l in omit(idx, j)]
            key = tuple(tuple(a-b for a, b in zip(row, vs[0])) for row in vs)
            face_map[p][key] = sign(idx, j)
        assert len(face_map[p]) == n+1
        # Dual flags use annihilators of all proper faces. Make choices
        # intrinsic on ordered subtuples by repeating the first root.
        aux = {}
        for j in range(1, n+1):
            for face in combinations(idx, j):
                roots = [ts[i] for i in face]+[ts[face[0]]]*(n-j)
                w = (1,)
                for t in roots:
                    w = times_poly(w, (-t, 1))
                assert all(w)
                assert all(bool(td.dot(w, col)) == (l not in face)
                           for l, col in enumerate(zip(*a)))
                aux[face] = w
        # Choosing the least missing dual vertex collapses every maximal
        # boundary flag but one per omitted index. Compute its actual sign.
        boundary = Counter()
        for perm in permutations(idx):
            flag = [tuple(sorted(perm[:j])) for j in range(1, n+1)]
            images = tuple(min(set(idx)-set(face)) for face in flag)
            anchor = tuple(ts[perm[0]]**j for j in idx)
            assert all(td.dot(anchor, aux[f]) == td.dot(anchor, dual[l]) == 0
                       for f, l in zip(flag, images))
            if len(set(images)) == n:
                boundary[tuple(sorted(images))] += (-1)**n*parity(perm)*parity(images)
        assert dict(boundary) == {omit(idx, j): (-1)**n*sign(idx, j) for j in idx}
    assert total == len(paths) and not apply(face_map, paths)
    assert rank(face_map.values()) == len(paths)-1
    # Internal adjacent swaps identify frames without translation.
    # The opposite faces of a cyclic shift require a nontrivial translation.
    p = tuple(range(n))
    shift = p[1:]+p[:1]
    def path(seq):
        return [prod(primes[i] for i in seq[:j]) for j in idx]
    assert path(p)[1:] == [primes[p[0]]*v for v in path(shift)[:-1]]
    assert primes[p[0]] != 1
    for j in range(n-1):
        q = p[:j]+(p[j+1], p[j])+p[j+2:]
        assert [path(p)[l] for l in omit(idx, j+1)] == [path(q)[l] for l in omit(idx, j+1)]
        p = q
    assert p == shift
    if engine:
        report = engine.coverage(sorted(paths), [paths], face_map)
        assert (report['wanted'], report['covered']) == (1, 1)
    return total


def check(root=None):
    engine = load_engine(root) if root else None
    edges, n_other = geometry()
    assert n_other == 210
    tests, incoming = matrices(edges)
    assert len(COORDS) == 105 and rank(tests.values()) == 99 and rank(incoming) == 6
    basis = dict(enumerate(incoming[:-1]))
    for x in incoming:
        # Cone to the first vertex. All coordinates with this vertex
        # are then forced by the local deletion equations.
        coeffs = {j: x.get((u[1:], u[1]), 0)
                  for j, u in enumerate(combinations(POOL, 6)) if u[0] == 0}
        assert apply(basis, coeffs) == x
    assert len(coeffs) == 6 and all(coeffs.values())
    if engine:
        certify(root, tests, incoming)
        for k in (6, 5):
            result = engine.coverage(COORDS, incoming[:k], tests)
            assert (result['wanted'], result['covered']) == (6, k)
        for drop in (None, *basis):
            cols = [c for i, c in basis.items() if i != drop]
            result = engine.coverage(sorted(incoming[-1]), cols, tests)
            assert result['wanted'] == 1 and result['covered'] == int(drop is None)
            assert result['outside'] == 75
    assert torus_cube(3, engine) == 6
    wedge = torus_cube(4, engine)
    return len(COORDS), rank(tests.values()), rank(incoming), wedge


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print('faces, joint rank, covered, fourth wedge', check(parser.parse_args().engine))
