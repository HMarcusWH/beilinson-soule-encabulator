"""Finite gluing test. A nonzero defect here concerns only the current label set."""
from atlas import Atlas, labels, systems
from edges import Engine, read, record, Matrix, Rational, Path, Q, combinations, sys, json
import os, subprocess, tempfile
import flint


def rank(A):
    assert all((v.is_Integer for v in A))
    return flint.fmpz_mat(A.rows, A.cols, list(map(int, A))).rank()


def lower(A, native):
    # Exhibit an invertible minor by exact block elimination.
    cols = list(A.rref()[1])
    rows = list(A[:, cols].T.rref()[1])
    H = A[rows, cols]
    while H.rows:
        k = min(H.rows, 24)
        piv = list(H[:, :k].T.rref()[1])
        tail = [i for i in range(H.rows) if i not in piv]
        M = H[piv, :k]
        assert native.call(M)['rank'] == k
        H = H[tail, k:] - H[tail, :k] * M.inv() * H[piv, k:]
    assert len(cols) == rank(A)
    return len(cols)


def filtration(A, S, B):
    # Span using only six-deletions with at least j constants.
    return [rank(B[:, [i for i, w in enumerate(S) if len(set(w) & A.const) >= j]]) for j in range(4, -1, -1)]


def cut(A, S, R, B, native):
    # Search for a cheap substitute, only then confirm the shared coefficient by solving.
    forms = {}
    cols = [{j: int(c) for j, c in enumerate(B[:, i]) if c} for i in range(B.cols)]
    for i, j in combinations(range(B.cols), 2):
        a, b = (cols[i], cols[j])
        W = sorted(a.keys() & b.keys())
        h = len(W)
        if not h or h > 2 or min(len(a), len(b)) <= 2 * h:
            continue
        ratios = {Q(a[k], b[k]) for k in W}
        if len(ratios) != 1:
            continue
        L = sorted(a.keys() - b.keys())
        M = sorted(b.keys() - a.keys())
        key = (h, *sorted([len(L), len(M)]))
        if key in forms:
            continue
        t = -ratios.pop()
        U, V = (B[:, i], B[:, j] * t)
        Z = U + V
        assert (R * Z).is_zero_matrix and (not any((Z[k] for k in W)))
        assert len(L) + len(M) == sum((q != 0 for q in Z))
        rhs = R[:, L] * Z[L, :]
        if rhs.is_zero_matrix:
            continue
        sol, err = native.solve(R[:, W], rhs)
        assert err is None and R[:, W] * sol == rhs
        assert (R[:, M] * Z[M, :] + R[:, W] * sol).is_zero_matrix
        assert max(len(L) + h, len(M) + h) < len(L) + len(M)
        forms[key] = [i, j, W, L, M, list(map(str, sol))]
    return [[list(k), v] for k, v in sorted(forms.items())]


def observable(A, S, R, B):
    # Select a compatibility vector not forced by at-least-three-constant deletions.
    ids = [i for i, w in enumerate(S) if len(set(w) & A.const) >= 3]
    D = B[:, ids]
    for v in R.nullspace():
        if len(D.row_join(v).rref()[1]) > rank(D):
            assert (R * v).is_zero_matrix
            I = list(B.T.rref()[1])
            assert len(I) == rank(B) == len(B.row_join(v).rref()[1])
            small = [M[I, list(M.rref()[1])] for M in (D, B)]
            return [dict(kind='observable', dimension=len(I), operators=[], rows=[[str(z) for z in row] for row in M.T.tolist()], rhs=['0'] * M.cols, target=list(map(str, v[I, :])), word=[]) for M in small]
    return []


def proof(p):
    directory = Path(os.environ['ENC']).parent / 'companions' / 'discovery'
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / 'q.json'
        src.write_text(json.dumps(p))
        out = []
        for a, b in [('discover', 'verify'), ('strategy_cli', 'strategy_check')]:
            path = Path(d) / (a + '.json')
            for cmd in [[a, src, '--write-evidence', path], [b, src, path]]:
                subprocess.run([sys.executable, '-B', directory / (cmd[0] + '.py'), *cmd[1:]], stdout=subprocess.DEVNULL, check=True)
            out.append(json.loads(path.read_text()))
        return out


def main(generate):
    save = '../campaign18/glue.json.gz'
    native = Engine(None if generate else read(save)[0])
    rows = []
    queries = []
    for name, L in systems():
        A = Atlas([labels[j] for j in L])
        for n in range(6, len(L) + 1):
            ids, S, R, B = A.window(range(n))
            r = lower(R, native)
            b = lower(B, native)
            assert R.cols == r + b
            dims = filtration(A, S, B)
            assert dims[-1] == b
            if n == 8:
                queries.extend(observable(A, S, R, B))
            cuts = cut(A, S, R, B, native) if n == 10 else []
            print(name, n, R.shape, r, b, dims, [u for u, v in cuts], flush=True)
            rows.append([name, n, list(R.shape), r, b, dims, cuts])
    assert len(queries) == 6
    proofs = [proof(q) for q in queries] if generate else read(save)[3]
    for i, (p, (d, s)) in enumerate(zip(queries, proofs, strict=True)):
        check_query(p, d, s, i % 2)
    assert native.used == set(native.records)
    out = [native.records, rows, queries, proofs]
    if generate:
        record(save, out)
    else:
        assert out == read(save)
    print('native', len(native.records), 'dual checks', 2 * len(queries))


def check_query(p, d, s, kind):
    M = Matrix([[Rational(v) for v in row] for row in p['rows']])
    target = Matrix(list(map(Rational, p['target'])))
    assert not any(map(Rational, p['rhs']))
    for cert in [d['certificate'], s['proof']['certificate']]:
        assert cert['kind'] == ('forced' if kind else 'ambiguous')
        assert (M * Matrix(list(map(Rational, cert['point'])))).is_zero_matrix
        if kind:
            assert M.T * Matrix(list(map(Rational, cert['lambda']))) == target
        else:
            v = Matrix(list(map(Rational, cert['direction'])))
            assert (M * v).is_zero_matrix and target.dot(v)

if __name__ == '__main__':
    main('--generate' in sys.argv)
