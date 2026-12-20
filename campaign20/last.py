"""One three-row column with all rows paired."""
from graphs import N, edges, permutations, combinations, triangles, plan, relabel
from symmetry import close
from collections import Counter


def short():
    s = 1
    deg = [5] * (6 - s) + [3] * s
    seen = set()
    rel = [q for p, q in zip(permutations(N), relabel) if all((deg[p[i]] == deg[i] for i in N))]

    def gen(k, d, L):
        if k == len(edges):
            if any(d) or L in seen:
                return
            if any((sum((deg[i] for i in t)) - 2 * sum((L[e] for e in T)) <= 3 for t, T in zip(combinations(N, 3), triangles))):
                return
            C = {tuple((L[i] for i in p)) for p in rel}
            seen.update(C)
            yield max(C, key=lambda l: (min(map(sum, plan(l)[:5 - s])) >= 2, tuple(map(sum, plan(l)[:5 - s])), l))
            return
        i, j = edges[k]
        for c in range(d[i] if j == 5 else 0, min((deg[i] + deg[j] - 4) // 2, d[i], d[j]) + 1):
            D = d.copy()
            D[i] -= c
            D[j] -= c
            yield from gen(k + 1, D, L + (c,))
    yield from gen(0, deg, ())
from multiple import test, os, get_context, read, record, Engine, Matrix, json, sys


def visit(L):
    return test(L, 5)


def main(generate):
    save = '../campaign20/last.json.gz'
    native = Engine(None if generate else read(save)[0])
    L = sorted(short())
    assert len(L) == 40 and all((min(map(sum, plan(v)[:4])) >= 2 for v in L))
    for v in L:
        A = Matrix([[int(k == i) - int(k == j) for k in range(6)] for (i, j), n in zip(edges, v) for _ in range(n)])
        assert A.shape == (14, 6) and native.call(A)['rank'] == 5
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        out = list(pool.imap(visit, L))
        print('prefix counts', [sum((D.get(i, 0) for name, D, hits in out)) for i in range(2, 6)], 'native', len(native.records))
        closures = list(pool.imap(close, [h for name, D, hits in out for h in hits]))
    stats = Counter((c[0] for c in closures))
    print('closures', stats)
    assert stats == {'involution': 18, 'rational': 24, 'five faces': 12}
    assert native.used == set(native.records)
    data = json.loads(json.dumps([native.records, out, closures]))
    if generate:
        record(save, data)
    else:
        assert data == read(save)

if __name__ == '__main__':
    main('--generate' in sys.argv)
