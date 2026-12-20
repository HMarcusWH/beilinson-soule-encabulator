"""Enumerate labelled even supports, solve their row conditions and verify fillings."""
from intersections import tasks, walk
from finish import classify
from multiple import Engine, read, record, os, sys, Path, Matrix, Counter, json, get_context
from itertools import permutations
import subprocess, tempfile


def diagrams():
    N = range(6)
    mappings = [[sum((1 << j for j in N if v >> p[j] & 1)) for v in range(64)] for p in permutations(N)]

    def steps(L):
        return tuple((sum((1 for m in L if m & 1 << i and m % (1 << i))) for i in range(1, 6)))
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / 'enumerate'
        subprocess.run(['c++', '-O3', '-std=c++17', Path(__file__).with_suffix('.cpp'), '-o', path], check=True)
        K = {tuple(map(int, l.split())) for l in subprocess.check_output([path]).splitlines()}
    print('labelled', len(K), flush=True)
    assert len(K) == 470770
    while K:
        t = next(iter(K))
        C = {tuple(sorted((q[i] for i in t))) for q in mappings}
        assert C <= K
        K -= C
        u = max(C, key=lambda L: (min(steps(L)) >= 2, steps(L), L))
        assert min(steps(u)) >= 2
        yield u


def inspect(item):
    t, n, req, part, D, L = walk(item)
    return [t, n, req, part, D, [(h, M, raw, classify(h, M, raw)) for h, M, raw in L]]


def main(generate):
    save = '../campaign20/even.json.gz'
    native = Engine(None if generate else read(save)[0])
    L = sorted(diagrams())
    assert len(L) == 940
    work = tasks(L)
    print('orbits', len(L), 'jobs', len(work), flush=True)
    out = []
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        for q in pool.imap_unordered(inspect, work):
            out.append(q)
            print(len(out), q[:5], Counter((k[3][0] for k in q[-1])), flush=True)
    out.sort(key=lambda q: q[:4])
    total = Counter()
    for t, n, r, part, D, hits in out:
        for f, M, W, result in hits:
            A = Matrix(M)
            assert native.call(A)['rank'] == 5 and all(A.nullspace()[0])
            total[result[0], bool(f)] += 1
    print('prefix counts', [sum((d.get(i, 0) for t, n, r, p, d, hits in out)) for i in range(2, 7)])
    print('classification', total, 'native', len(native.records))
    assert total == {('literal', False): 20, ('literal', True): 236, ('rational', True): 336}
    assert native.used == set(native.records)
    data = json.loads(json.dumps([native.records, L, out]))
    if generate:
        record(save, data)
    else:
        assert data == read(save)
    assert all((k in ('literal', 'cut', 'rational') for k, f in total))

if __name__ == '__main__':
    main('--generate' in sys.argv)
