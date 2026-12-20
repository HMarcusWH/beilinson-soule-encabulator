"""Enumerate rational circuits up to row and column signs."""
from incidence import read, record, coeff, possible, Engine, I
from itertools import product
from collections import Counter
import flint as fl
from sympy import Matrix
from fractions import Fraction as Q
import sys


def matrices(m):
    # Flip vertices on any spanning forest and normalize each row sign.
    # All binary rows can be taken with opposite signs in a full relation.
    component = list(I)
    fixed = []
    free = []
    for row in sorted(m, key=len):
        a = min(row)
        v = [0] * 5
        v[a] = row[a]
        for b in sorted(row)[1:]:
            r, s = (component[a], component[b])
            if r == s and len(row) > 2:
                free.append((len(fixed), b))
            v[b] = -row[b]
            if r != s:
                component = [r if i == s else i for i in component]
        fixed.append(v)
    for signs in product([-1, 1], repeat=len(free)):
        A = [r[:] for r in fixed]
        for (i, j), h in zip(free, signs):
            A[i][j] *= h
        yield tuple(sorted(map(tuple, A)))


def test(engine, deg, L):
    seen = set()
    counts = Counter()
    for M in coeff(deg, L):
        if not possible(M):
            continue
        for A in matrices(M):
            if A in seen:
                continue
            seen.add(A)
            D = fl.fmpz_mat([list(r) for r in A])
            r = D.rank()
            counts[r] += 1
            if r != 4:
                continue
            N, n = D.nullspace()
            assert n == 1
            if any((not N[i, 0] for i in I)):
                continue
            counts[0] += 1
            v = engine.call(Matrix(A))
            assert v['rank'] == 4 and all((Q(row[0]) for row in v['kernel']))
    return [len(seen), counts[5], counts[4], counts[0]]


def main(generate):
    save = 'signs.json.gz'
    native = Engine(None if generate else read(save)[0])
    rows = []
    for i, (deg, L, p) in enumerate(read('patterns.json.gz')):
        rec = test(native, deg, L)
        print(i, rec, len(native.used), flush=True)
        rows.append(rec)
    assert native.used == set(native.records)
    out = [native.records, rows]
    if generate:
        record(save, out)
    else:
        assert out == read(save)
    print([sum(v) for v in zip(*rows)], 'systems', len(native.used))

if __name__ == '__main__':
    main(sys.argv[1:] == ['--generate'])
