"""Enumerate supports then all rank-five signed circuits and verify full cuts."""
from shapes import *
from common import Matrix, Engine, read, record
from math import gcd


def run_cpp(s, patterns):
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / 'signs'
        subprocess.run(['c++', '-ftrapv', '-O3', '-std=c++17', Path(__file__).with_name('signs.cpp'), '-o', path], check=True)
        data = ''.join((' '.join(map(str, [j, s, len(L), *sorted(L, key=int.bit_count)])) + '\n' for j, L in enumerate(patterns)))
        result = subprocess.check_output([path], input=data.encode())
        for row in result.splitlines():
            i, *w = map(int, row.split())
            L = sorted(patterns[i], key=int.bit_count)
            M = list(zip(*[iter(w[6:])] * 6))
            assert len(M) == len(L)
            assert all((u == -1 or (j >= 6 - s and L[u] >> j & 1) for j, u in enumerate(w[:6])))
            for a, r in enumerate(M):
                assert next((x for x in r if x)) > 0
                assert all((abs(x) == (L[a] >> j & 1) * (1 if w[j] in (-1, a) else 2) for j, x in enumerate(r)))
            yield (i, w[:6], M)


def main(generate):
    save = '../campaign21/census.json.gz'
    native = Engine(None if generate else read(save)[0])
    out = []
    for s, sizes, L in catalog():
        P = [l for l in L if parity(l)]
        A = list(run_cpp(s, P))
        active = set()
        records = []
        for i, w, C in A:
            M = Matrix(C)
            R = native.call(M)
            assert R['rank'] == 5
            z, = M.nullspace()
            assert min(z) > 0
            den = 1
            for x in z:
                den = den * x.q // gcd(den, x.q)
            v = [int(x * den) for x in z]
            B = [[x * y for x, y in zip(r, v)] for r in C]
            assert all((sum(r) == 0 for r in B))
            for p in (2, 3):
                assert all((sum((sum((r[j] for j in q)) != 0 for r in B)) >= 4 for q in combinations(N, p)))
            records.append([i, w, C, v])
            active.add(i)
        print(s, sizes, len(L), len(P), len(active), len(A), len(native.records), flush=True)
        out.append([s, sizes, len(L), P, records])
    assert native.used == set(native.records)
    data = json.loads(json.dumps([native.records, out]))
    if generate:
        record(save, data)
    else:
        assert data == read(save)

if __name__ == '__main__':
    main('--generate' in sys.argv)
