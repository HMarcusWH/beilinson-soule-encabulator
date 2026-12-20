"""Incidences at the extremum with seven active fields."""
from itertools import permutations, combinations, product, combinations_with_replacement
from collections import Counter
N = range(6)


def patterns():
    pairs = sorted([sum((1 << j for j in c)) for c in combinations(N, 2)])
    perms = [[sum((1 << j for j in N if v >> p[j] & 1)) for v in range(64)] for p in permutations(N)]
    for extra in (False, True):
        seen = set()
        for L in combinations_with_replacement(pairs, 6 + int(extra)):
            miss = tuple((sum((v >> j & 1 for v in L)) for j in N))
            if extra:
                if sorted(miss) != [2, 2, 2, 2, 3, 3]:
                    continue
                last = sum((1 << i for i in N if miss[i] == 3))
            else:
                if max(miss) > 2:
                    continue
                last = 63
            if (L, last) in seen:
                continue
            seen.update(((tuple(sorted((q[i] for i in L))), q[last]) for q in perms))
            yield (tuple((63 - v for v in L)) + (last,))


def words(L):
    return [tuple((i for i, v in enumerate(L) if v >> a & 1)) for a in N]
from flint import fmpz_mat
import functools, sys


def sub(x, y):
    return tuple(map(int.__sub__, x, y))


def add(x, y):
    return tuple(map(int.__add__, x, y))


def canon(M):
    H = fmpz_mat(M).hnf()
    return tuple((tuple(map(int, r)) for r in H.tolist() if any(r)))


def nf(M, v):
    for r in M:
        j = next((i for i, a in enumerate(r) if a))
        if v[j]:
            d = v[j] // r[j]
            if d:
                v = tuple((a - d * b for a, b in zip(v, r)))
    return v
from common import Matrix, Engine, record, read
import json, tempfile, subprocess
from pathlib import Path


def run(P, active=7):
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / 'pencils'
        subprocess.run(['c++', '-O3', '-ftrapv', '-std=c++17', '-DACTIVE=' + str(active), Path(__file__).with_name('pencils.cpp'), '-o', path], check=True)
        data = ''.join((' '.join(map(str, [j, len(L), *L])) + '\n' for j, L in enumerate(P)))
        return subprocess.check_output([path], input=data.encode()).decode().splitlines()


def parity(v):
    return (-1) ** sum((a > b for a, b in combinations(v, 2)))


def analyze(L, H, native, active=7):
    size = 20 - active
    W = words(L)
    V = [tuple((int(i == j) for i in range(size))) for j in range(size)]
    T = V[:6]
    X = [(0,) * size] + V[6:len(L) + 5]
    assert H == canon(list(H))

    def red(v):
        return nf(H, v)
    assert all((not any(red(sub(add(T[a], T[a]), functools.reduce(add, [X[j] for j in W[a]])))) for a in N))
    for i, j in combinations(range(len(L)), 2):
        if i < active or L[i] & L[j]:
            assert red(X[i]) != red(X[j])
    assert len(set(((W[a], red(T[a])) for a in N))) == 6
    D = []
    E = []
    for i, mask in enumerate(L):
        adj = Counter()
        vertices = set()
        for a, w in enumerate(W):
            if i not in w:
                continue
            u, v, r, s = [j for j in w if j != i]

            def vertex(y):
                p = sub(sub(T[a], X[u]), X[y])
                return tuple(sorted([red(p), red(sub(X[i], p))]))
            f = list(map(vertex, (v, r, s)))
            if len(set(f)) < 3:
                return ('collapsed', [])
            vertices.update(f)
            for x, y in zip(f, f[1:] + f[:1]):
                adj[tuple(sorted([x, y])), a] += (-1) ** w.index(i) * (1 if x < y else -1)
        if mask.bit_count() != 6 and len(vertices) != (3 if mask.bit_count() == 2 else 4):
            return ('collapsed', [])
        for edge in sorted(set((k for k, a in adj))):
            (D if mask.bit_count() != 6 else E).append([adj[edge, a] for a in N])
    A = Matrix(D)
    B = A[list(A.T.rref()[1]), :]
    rank = native.call(B)['rank']
    if rank == 6:
        return ('independent', [])
    assert rank == 5
    v, = A.nullspace()
    assert set(map(abs, v)) == {1}
    bad = [i for i, row in enumerate(E) if Matrix(row).dot(v)]
    assert not bad
    if active == 6 and L[:6] == (60, 58, 57, 39, 23, 15):
        assert list(v) == [-1, -1, -1, 1, 1, 1]
        return ('family', list(map(int, v)))
    assert L[:6] == (60, 58, 53, 43, 23, 15)
    assert all((red(z) == red(X[6]) for z in X[6:]))
    h = X[6]
    assert not any(red(functools.reduce(add, [h] * 7)))
    # Match each opposite term by translation, then take the seven-term norm.

    def multiple(n):
        return functools.reduce(add, [h] * (n % 7), X[0])
    transforms = []
    for a in range(3):
        b = 5 - a
        for m in range(1, 7):
            shift = multiple(2 * m)
            images = [red(add(X[j], shift)) for j in W[a]]
            target = [red(X[j]) for j in W[b]]
            if set(images) != set(target):
                continue
            J = [W[b][target.index(x)] for x in images]
            if red(add(T[a], multiple(5 * m))) != red(T[b]):
                continue
            if parity(J) * v[a] != -v[b]:
                continue
            transforms.append([a, b, m, J])
            break
        else:
            raise AssertionError('missing translate')
    return ('translation', [list(map(int, v)), transforms])


def main(generate):
    save = '../campaign21/seven.json.gz'
    native = Engine(None if generate else read(save)[0])
    P = list(patterns())
    assert len(P) == 18
    lines = run(P)
    S = []
    out = []
    for line in lines:
        if not line.startswith('H'):
            S.append(list(map(int, line.split())))
            continue
        i, *r = map(int, line.split()[1:])
        assert len(r) == 169
        H = tuple((row for row in zip(*[iter(r)] * 13) if any(row)))
        kind, C = analyze(P[i], H, native)
        out.append([i, kind, C, H])
        print(i, kind, C, flush=True)
    counts = Counter((r[1] for r in out))
    print(counts, len(native.records))
    assert counts == {'independent': 24, 'translation': 2}
    assert native.used == set(native.records)
    data = json.loads(json.dumps([native.records, P, S, out]))
    if generate:
        record(save, data)
    else:
        assert data == read(save)

if __name__ == '__main__':
    main('--generate' in sys.argv)
