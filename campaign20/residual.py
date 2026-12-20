"""One short column with nonbinary matches. A search for three residual rows."""
from intersections import walk, quota, trie, relation
from multiple import Engine, read, record, os, sys, Path, Matrix, Counter, json, get_context, poly
from finish import rational
from itertools import permutations
import subprocess, tempfile


def diagrams():
    N = range(6)
    mappings = [[sum((1 << j for j in N if v >> p[j] & 1)) for v in range(64)] for p in permutations(N) if p[5] == 5]

    def steps(L):
        return tuple((sum((1 for m in L if m & 1 << i and m % (1 << i))) for i in range(1, 5)))
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / 'enumerate'
        subprocess.run(['c++', '-O3', '-std=c++17', Path(__file__).with_suffix('.cpp'), '-o', path], check=True)
        K = {tuple(map(int, l.split())) for l in subprocess.check_output([path]).splitlines()}
    print('labelled', len(K), flush=True)
    assert len(K) == 896090
    for t in sorted(K):
        if t not in K:
            continue
        C = {tuple(sorted((q[i] for i in t))) for q in mappings}
        assert C <= K
        K -= C
        u = max(C, key=lambda L: (min(steps(L)) >= 2, steps(L), L))
        assert min(steps(u)) >= 2
        yield u
    assert not K


def candidates(W, H, g, D):
    A = relation(W, g)
    if A.rank() != 5:
        return
    masks = [sum((1 << j for j in range(5) if A[i, j])) for i in range(A.rows)]
    assert sorted(masks) == sorted(H.values())
    for key in D:
        for Q in quota(dict(enumerate(masks)), key):
            B = A[[i for i in range(A.rows) if i not in Q], :]
            K = B.nullspace()
            assert len(K) <= 1
            if K and all(K[0]) and (sum((bool(c) for c in A * K[0])) == 3):
                yield [g, [str(c) for c in K[0]], [list(map(int, r)) for r in A.tolist()], [[[str(a), str(b)] for a, b in w] for w in W]]


def worker(item):
    return walk(item, candidates)


def tasks(L):
    work = []
    for edge, E in trie(L).items():
        for req, D in E.items():
            n = len(edge)
            parts = 6 if n == 2 and len(req) == 2 else 1
            if n == 3 and len(req) <= 3:
                parts = 4
            if n == 2 and len(req) > 2:
                parts = 3
            for t in (0, 1):
                for part in range(parts):
                    work.append((t, n, req, D, part, parts))
    return sorted(work, key=lambda w: (w[1] != 3 or w[2] != (1, 2), -w[-1]))


def main(generate):
    save = '../campaign20/residual.json.gz'
    native = Engine(None if generate else read(save)[0])
    L = sorted(diagrams())
    assert len(L) == 8130
    work = tasks(L)
    print('orbits', len(L), 'jobs', len(work), flush=True)
    out = []
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        for q in pool.imap_unordered(worker, work):
            out.append(q)
            print(len(out), q[:5], len(q[-1]), flush=True)
    out.sort(key=lambda q: q[:4])
    total = Counter()
    for t, n, r, part, D, hits in out:
        for f, v, M, W in hits:
            A = Matrix(M)
            assert native.call(A)['rank'] == 5
            w = A * Matrix(v)
            B = A[[i for i, a in enumerate(w) if not a], :]
            assert native.call(B)['rank'] == 4 and B.rows == A.rows - 3
            total['generic' if not f else 'rational' if rational(poly(f)) else 'curve'] += 1
    print('prefix counts', [sum((d.get(i, 0) for t, n, r, p, d, hits in out)) for i in range(2, 6)])
    print('classification', total, 'native', len(native.records))
    assert native.used == set(native.records)
    data = json.loads(json.dumps([native.records, out]))
    if generate:
        record(save, data)
    else:
        assert data == read(save)

if __name__ == '__main__':
    main('--generate' in sys.argv)
