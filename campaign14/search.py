"""Generate endpoint columns of closed chains with a single moving variable, then emit pure moves."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from sympy import Matrix
import gzip
import json
import sys
from motion import add, boundary, eliminate, face, initial, move, pre, project, terms

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'campaign6'))
from engine import Engine


def pools():
    return [(None, 0, 1, -1, 3, 5, -4), (None, 0, 1, -1, 2, 3, 6, 16), (None, 0, 1, -1, 2, -2, 3, 7, 8)]


def vector(C, rows):
    return Matrix([[v.get(a, 0) for v in C] for a in rows])


def record(path, val):
    data = gzip.compress(json.dumps(val, sort_keys=True, separators=(',', ':')).encode(), mtime=0)
    (here / path).write_bytes(data)


def read(path):
    return json.load(gzip.open(here / path))


def edge(T, a, b):
    # Source labels are constants T and one line p with p(0)=a, p(infty)=b.
    # Subtract its constant value at infinity. Clear all mixed linear faces by cones.
    Z = Counter()
    for x, h in [(a, 1), (b, -1)]:
        k, v = project(T + (x,))
        add(Z, k, h * v)
    p = move(a, b)
    if a in T or b in T:
        raise ValueError('repeated endpoint')
    v = tuple((pre(p, x) for x in T))
    for i in range(4):
        k, h = project((None,) + face(v, i) + (0,))
        add(Z, k, (-1) ** (i + 1) * h)
    return Z


def space(S):
    U = sorted({k for w in combinations(S, 5) for k, h in [project(w)] if h})
    C = [boundary((None, s, r, 1, 0)) for s, r in U]
    D = vector(C, sorted(set().union(*C)))
    return (U, D)


def dictionary(S):
    # One motion per six-element label set suffices after full mixed-row elimination.
    for T in combinations(S, 4):
        for a, b in combinations([x for x in S if x not in T], 2):
            if (a, b) != tuple((x for x in S if x in T or x in (a, b)))[:2]:
                continue
            yield ((T, a, b), edge(T, a, b))


def rhs(U, u):
    return [[str(s), str(r), str(c)] for (s, r), c in zip(U, u, strict=True) if c]


def kernel(D, native):
    # Each nonbasis column gives a circuit. Use the same well-order at every insertion.
    P = []
    for j in range(D.cols):
        if not any(D[:, j]):
            v = Matrix.zeros(j, 1)
        elif not P:
            P.append(j)
            continue
        else:
            c, dual = native.solve(D[:, P], D[:, j])
            if dual is not None:
                P.append(j)
                continue
            v = Matrix.zeros(j, 1)
            for i, h in zip(P, c, strict=True):
                v[i] = -h
        q = Matrix.zeros(D.cols, 1)
        q[j] = 1
        for i, vv in enumerate(v):
            q[i] = vv
        assert (D * q).is_zero_matrix
        yield q
    assert len(P) == D.rank()


def study(S, native):
    U, D = space(S)
    K = list(kernel(D, native))
    assert len(K) == D.cols - D.rank()
    misses = []
    certs = []
    solved = []
    result = []
    # Exhaust the base finite space, then test new rational labels in fixed height order.
    candidates = [None] + [h for n in range(2, 18) for h in (n, -n) if h not in S]
    for extra in candidates:
        V = S if extra is None else S + (extra,)
        rows, M = space(V)
        data = list(dictionary(V))
        A = vector([r for tag, r in data], rows)
        assert (M * A).is_zero_matrix
        E = Matrix.zeros(len(rows), len(U))
        for i, a in enumerate(U):
            E[rows.index(a), i] = 1
        r = A.rank()
        n = 0
        for j, k in enumerate(K):
            if j in solved:
                continue
            v = E * k
            assert (M * v).is_zero_matrix
            if r == 0:
                sol, dual = (None, v)
            else:
                sol, dual = native.solve(A, v)
            if dual is not None:
                assert (dual.T * A).is_zero_matrix and dual.dot(v)
                misses.append([extra, j, rhs(rows, dual)])
                n += 1
                continue
            # Emit the low-degree bad-at-both certificate with the orientation of the source.
            C = Counter()
            for ((T, a, b), column), c in zip(data, sol, strict=True):
                if not c:
                    continue
                h = Q(str(c))
                u = eliminate(C, T + (b, a), h)
                assert u == Counter({i: h * m for i, m in column.items()})
            goal = rhs(U, k)
            for (s, t), c in zip(U, k, strict=True):
                if c:
                    initial(C, (s, t), Q(str(c)))
            solved.append(j)
            certs.append([goal, terms(C)])
        result.append([extra, len(rows), r, n])
        print(len(S), len(K), result[-1], len(solved), flush=True)
        if not n:
            break
    assert len(solved) == len(K)
    return ([result, misses], [S, certs])

if __name__ == '__main__':
    make = sys.argv[1:] == ['--generate']
    native = Engine(None if make else read('native.json.gz')[0])
    rows, proofs = map(list, zip(*(study(S, native) for S in pools())))
    out = [native.records, rows]
    print('systems', len(native.records), 'terms', sum((len(t) for S, L in proofs for v, t in L)), flush=True)
    assert native.used == set(native.records)
    if make:
        record('native.json.gz', out)
        record('words.json.gz', proofs)
    else:
        assert json.loads(json.dumps(proofs)) == read('words.json.gz') and out == read('native.json.gz')
