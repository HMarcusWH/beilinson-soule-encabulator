"""Recompute the signed residuals and test six-point reductions independently of the search."""
from multiple import Engine, read, os, Counter, Matrix, get_context, poly, four, combinations, eq
from finish import rational, recover, omit, cross, ExactPartition
from complete import Partition, vector


def matching(words, v, g):
    for i, j in combinations(range(5), 2):
        for index, S in enumerate(recover(g, words, i, j)):
            assert all((not eq(a, b, g) for a, b in combinations(S, 2)))
            faces = [omit(S, n) for n in range(6)]
            T = [four(w) for w in words + faces]
            P = Partition(g, sum(T, [])) if g else ExactPartition(None)
            F = [tuple((P.add(r)[0] for r in C)) for C in T]
            assert all((len(set(r)) == 5 for r in F[:5]))
            ids = {tuple(sorted(q)): a for a, q in enumerate(F[:5])}
            assert len(ids) == 5
            answer = [0] * 5
            for n, (w, r) in enumerate(zip(faces, F[5:])):
                a = ids.get(tuple(sorted(r)))
                if a is None:
                    continue
                p = [F[a].index(x) for x in r]
                V = [words[a][k] for k in p]
                if not all((eq(cross(*w[:3], w[k]), cross(*V[:3], V[k]), g) for k in (3, 4))):
                    continue
                answer[a] += (-1) ** (n + sum((u > w0 for u, w0 in combinations(p, 2))))
            counts = Counter((a / b for a, b in zip(v, answer) if b))
            if counts and max(counts.values()) >= 4:
                scale = max(counts, key=counts.get)
                assert sum((a == scale * b for a, b in zip(v, answer))) >= 4
                return ['match', i, j, index, answer, str(scale), counts[scale]]
    return ['pending']


def check(item):
    f, v, M, raw = item
    W = [[tuple((poly(k) for k in r)) for r in w] for w in raw]
    g = poly(f) if f else None
    P = ExactPartition(g)
    A = vector([P.col(four(w)) for w in W])
    assert A == Matrix(M)
    z = Matrix(v)
    assert all(z) and sum((bool(c) for c in A * z)) == 3
    if g and rational(g):
        return ['rational']
    return matching(W, z, g)


def main():
    db, out = read('../campaign20/residual.json.gz')
    native = Engine(db)
    L = [h for t, n, r, p, D, hits in out for h in hits]
    for f, v, M, W in L:
        A = Matrix(M)
        B = A[[i for i, c in enumerate(A * Matrix(v)) if not c], :]
        assert native.call(A)['rank'] == 5 and native.call(B)['rank'] == 4
    assert native.used == set(native.records)
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        results = list(pool.imap(check, L))
    print('residuals', len(L), Counter(((z[0], z[-1]) for z in results)))
    assert not any((z[0] == 'pending' for z in results))
    assert Counter(((z[0], z[-1]) for z in results)) == {('match', 5): 210, ('rational', 'rational'): 306}

if __name__ == '__main__':
    main()
