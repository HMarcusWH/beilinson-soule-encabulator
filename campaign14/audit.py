"""Certify small circuits over function fields. Run without arguments for offline replay."""
import os
import sys
import flint as fl
from collections import Counter
from fractions import Fraction as Q
from multiprocessing import get_context
from sympy import Matrix
from pairs import R, x, y, z, four, comparisons, make
from third import pair
from complete import alg, types, job, equations
from search import Engine, record, read
import json


def generic():
    for i in [0, 1]:
        L = four(types(i, x))
        M = make(5, comparisons(L)[0])
        assert sorted((abs(t) for t in M)) == ([1, 2, 2] if i == 0 else [1, 1, 1])
        assert all((not alg(r, None) for r in L))
        W, V = pair(i)
        L = four(W) + four(V)
        assert all((not alg(r, None) for r in L))
        p, s = comparisons(L)
        D = make(10, p)
        assert D.rank() == 2 and D.rows == 8
        assert sorted((a * b for a, b in D.tolist() if a * b)) == ([-1, 1] if i == 0 else [1, 1])
        assert len(s) == [120, 129][i]
        yield M
        yield D


def discriminant(f):
    g = fl.fmpq_mpoly(f, R)
    assert g.degrees()[0] == 2
    a, b, c = (sum((R.constant(v) * y ** j for (k, j), v in g.to_dict().items() if k == i), z) for i in (2, 1, 0))
    h, = [h for h in (y, y - 1, y * (y - 1)) if b * b - 4 * a * c == -3 * h * h]
    return str(h)


def main(generate):
    keys = (0, 1, 2, 3, 5)
    curves = {t: equations(t) for t in keys}
    assert [len(v) for v in curves.values()] == [120, 1362, 48, 72, 87]
    args = [(t, f) for t in keys for f in curves[t]]
    print(len(args), 'curve cases', flush=True)
    stats = Counter()
    out = []
    systems = {}
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        for i, (r, D) in enumerate(pool.imap(job, args, chunksize=4)):
            stats[r[0], r[2]] += 1
            out.append(r)
            for k, v in D.items():
                assert systems.setdefault(k, v) == v
            if r[2] == 'tested' and r[-1]:
                print('circuit', r[:6], len(r[-1]), 'square factor', discriminant(r[1]), flush=True)
            if i % 400 == 399:
                print(i + 1, len(systems), 'matrix types', flush=True)
    print(stats, flush=True)
    assert sum((len(r[-1]) for r in out if r[2] == 'tested')) == 18
    save = 'curves.json.gz'
    native = Engine(None if generate else read(save)[0])
    for M in generic():
        assert native.call(M)['rank'] == M.cols
    for A, (rank, full) in sorted(systems.items()):
        r = native.call(Matrix(A))
        assert r['rank'] == rank
        if len(A[0]) == 4:
            assert all((len(v) == 1 for v in r['kernel']))
            assert all((Q(v[0]) != 0 for v in r['kernel'])) == full
    assert native.used == set(native.records)
    result = json.loads(json.dumps([native.records, out]))
    if generate:
        record(save, result)
    else:
        assert result == read(save)
    print(len(native.used), 'distinct RE2 systems,', sum((r[4] for r in out if r[2] == 'tested')), 'nonzero projections')

if __name__ == '__main__':
    main(sys.argv[1:] == ['--generate'])
