"""Verify ordinary and short words on the surviving curves and subtract signed boundaries."""
from short import *
from finish import recover, omit, cross
from complete import same


def data(item):
    kind, f, M, W, R = item
    g = poly(f) if f else None
    v, = Matrix(M).nullspace()
    W = unpack(W)
    P = ExactPartition(g)
    R = [tuple((poly(x) for x in t)) for t in R]
    for k, r in enumerate(R):
        assert P.add(r) == (k, 1)
    for j, w in enumerate(W):
        assert P.col(four(w)) == {i: r[j] for i, r in enumerate(M) if r[j]}
    assert len(W) == 4
    for j in (4, 5):
        m = {i: r[j] for i, r in enumerate(M) if r[j]}
        a, b = list(m)[:2]
        for r, s, e in orbit(R[b]):
            w = [I, O, U, R[a], (r, s)]
            if any((eq(p, q, g) for p, q in combinations(w, 2))):
                continue
            L = P.col(four(w))
            if L == m:
                break
            if L == {i: -x for i, x in m.items()}:
                v[j] *= -1
                break
        else:
            raise AssertionError('no short')
        W.append(w)
    M = vector([P.col(four(w)) for w in W])
    assert M * Matrix(v) == Matrix.zeros(M.rows, 1)
    return (W, v, g, M)


def close(item):
    W, v, g, A = data(item)
    assert all((abs(c) == 1 for c in v))
    assert g is not None
    for i, j in combinations(range(4), 2):
        for index, S in enumerate(recover(g, W, i, j)):
            assert all((not eq(a, b, g) for a, b in combinations(S, 2)))
            faces = [omit(S, n) for n in range(6)]
            P = ExactPartition(g)
            cols = [P.col(four(w)) for w in W + faces]
            F = [set(c) for c in cols]
            assert len(set(map(frozenset, F[:6]))) == 6
            images = []
            for n in range(6):
                if F[6 + n] in F[:6]:
                    k = F.index(F[6 + n])
                    c = same(faces[n], W[k], g)
                    if c:
                        images.append((n, k, (-1) ** n * c))
            for sign in (-1, 1):
                pairs = [(n, k) for n, k, c in images if c == sign * v[k]]
                if len(set((k for n, k in pairs))) != len(pairs) or len(pairs) < 3:
                    continue
                u = [k for k in range(6) if all((k != b for a, b in pairs))]
                t = [n for n in range(6) if all((n != a for a, b in pairs))]
                keep = u + [6 + n for n in t]
                if len(keep) > 5 and sum((len(F[k]) == 5 for k in keep)) < 5:
                    continue
                B = vector([cols[k] for k in keep])
                z = Matrix([int(v[k]) for k in u] + [-sign * (-1) ** n for n in t])
                if keep:
                    assert (B * z).is_zero_matrix
                return [A.tolist(), B.tolist(), [i, j, index, sign, pairs], [len(F[k]) for k in keep]]
    raise AssertionError(item[1])


def main(generate):
    G = read('../campaign21/short.json.gz')
    L = [h for D, H in G for h in H]
    assert len(L) == 80
    save = '../campaign21/faces.json.gz'
    native = Engine(None if generate else read(save)[0])
    results = []
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        for A, B, proof, counts in pool.imap(close, L):
            assert native.call(Matrix(A))['rank'] == 5
            if B:
                assert native.call(Matrix(B))['rank'] < len(counts)
            results.append([proof, counts])
    print(Counter((tuple(sorted(r[-1])) for r in results)), len(native.records))
    assert native.used == set(native.records)
    out = json.loads(json.dumps([native.records, results]))
    if generate:
        record(save, out)
    else:
        assert read(save) == out

if __name__ == '__main__':
    main('--generate' in sys.argv)
