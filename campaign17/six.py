"""Exhaust the one tetrahedron case with four unit columns and one double."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign15'))
from incidence import read, record, Engine
from realize import Field, canonical, factors
from pairs import four, R
from complete import families
from sympy import Matrix
from itertools import combinations, product
from multiprocessing import get_context
import complete
import os, json
import flint as fl


def key(A):
    return tuple(sorted(A.items()))


def options(P, ids, size):
    for i, j in combinations(sorted(ids), 2):
        for C, tag in P.options(i, j):
            if len(C) == size:
                yield C


def disabled(g, L):
    return None


def case(args):
    complete.point = disabled
    t, f = args
    W, V = families(t)
    P = Field(fl.fmpq_mpoly(f, R), four(W) + four(V))
    E, A = (P.column(W), P.column(V))
    if (len(E), len(A), len(E.keys() & A.keys())) != (5, 5, 3):
        return
    pool = {}
    for B in options(P, E, 5):
        h = len(B.keys() & E.keys())
        if h <= 3 and len(B.keys() & A.keys()) <= 3:
            pool[key(B)] = B
    pairs = set()
    for B, C in combinations(pool.values(), 2):
        if len(B.keys() & C.keys()) <= 3:
            pairs.add(canonical([E, A, B, C]))
    return ([t, f, len(pool), P.calls, len(pairs)], pairs)


def possible(M):
    # Compare against the sum of a fifth light column and the tetrahedron.
    # Row-wise sign changes and permutations preserve all three quantities.
    for a, b, c in product([1, -1], repeat=3):
        v = [2 * x + a * y + b * z + c * w for x, y, z, w in M]
        size = sum((q != 0 for q in v))
        norm = sum(map(abs, v))
        if (size, norm) not in ((7, 7), (8, 9)):
            continue
        if sum((q != 0 and r[0] != 0 for q, r in zip(v, M))) <= 4:
            yield (a, b, c)


def main(generate):
    args = [(t, f) for t in (0, 1) for f in factors(t)]
    rows = []
    systems = set()
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        for out in pool.imap(case, args):
            if out is None:
                continue
            r, M = out
            rows.append(r)
            systems.update(M)
    assert len(rows) == 68 and len(systems) == 2113
    save = '../campaign17/six.json.gz'
    native = Engine(None if generate else read(save)[0])
    for m in sorted(systems):
        A = Matrix(m)
        assert native.call(A)['rank'] == A.rank()
        assert not list(possible(m))
    assert native.used == set(native.records)
    # An artificial partial sum meets the support and norm tests.
    assert list(possible([(1, -1, -1, 0)] * 2 + [(1, -1, 0, 0)] + [(1, 0, -1, 0)] + [(1, 0, 0, -1)] + [(0, 1, 0, -1)] * 2 + [(0, 0, 1, 0)] * 2 + [(0, 0, 0, 1)] * 2))
    out = [native.records, rows]
    if generate:
        record(save, out)
    else:
        assert out == read(save)
    print('one field', len(rows), sum((r[3] for r in rows)), len(systems), 'signed survivors 0')

if __name__ == '__main__':
    main('--generate' in sys.argv)
