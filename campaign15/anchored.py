"""Generate forced curve factors for the six diagrams with a four-row word."""
from incidence import read, record, Engine
from realize import Field, canonical, plan, explore
from multiprocessing import get_context
from sympy import Matrix
import os, json
from pairs import R, det, orbit, four, factors, comparisons
from complete import alg, same
from third import pair, transforms
from itertools import combinations, product
from collections import Counter, defaultdict
import flint as fl
import sys
left = [0, 1, 2]
right = [5, 6, 7]
private = left + right


def meet(a, b):
    # None denotes an equality before imposing any curve condition.
    out = set()
    for u, v, h in orbit(b):
        d = det(a, (u, v))
        if not d:
            return None
        out.update(factors(d))
    return out


def double(A, B):
    # Two distinct pairs of positions are required. At least one polynomial
    # condition is necessary unless a generic double match occurs.
    L = [[meet(a, b) for b in B] for a in A]
    out = set()
    for i, j in combinations(range(3), 2):
        for k, m in product(range(3), repeat=2):
            if k == m:
                continue
            u, v = (L[i][k], L[j][m])
            assert u is not None or v is not None
            out.update(v if u is None else u if v is None else u & v)
    return out


def atlas(t):
    W, V = pair(t)
    L = four(W) + four(V)
    bad = {f for a, b in L for q in (a, b, a - b) for f in factors(q)}
    rules = defaultdict(set)
    pool = {}
    for tag, T in transforms(L, private):
        i, j, _ = tag
        F = four(T)
        if same(T, W, None) or same(T, V, None):
            continue
        if i in left and j in right:
            for a in F[:3]:
                for b in L[3:5]:
                    fs = meet(a, b)
                    assert fs is not None
                    rules[2].update(fs)
        if t == 0:
            continue
        if i in left and j in right:
            e, c = comparisons(F)
            assert len(e) == 5
            rules[11].update(c)
        known = False
        for a in F[:3]:
            for k in private:
                if k in (i, j):
                    continue
                fs = meet(a, L[k])
                assert fs is not None
                rules[7].update(fs)
            for k in [3, 4]:
                if meet(a, L[k]) is None:
                    known = True
        assert not known
        pool[tag] = F[:3]
    for (p, A), (q, B) in combinations(pool.items(), 2):
        if set(p[:2]) & set(q[:2]):
            continue
        if sum((i in left for i in p[:2] + q[:2])) != 2:
            continue
        rules[4].update(double(A, B))
    # Cases 6 and 7 share a test. Cases 4 and 5 share one as well.
    return {i: fs - bad for i, fs in rules.items()}


def options(t):
    W, V = pair(t)
    L = four(W) + four(V)
    return [(tag, four(T)[:3]) for tag, T in transforms(L, private) if tag[0] in left and tag[1] in right]


def filter_curves(t, allf):
    choices = options(t)
    out = {}
    for f in sorted(allf):
        g = fl.fmpq_mpoly(f, R)
        if min(g.degrees()) == 0:
            continue
        hits = []
        for tag, F in choices:
            for a, b in F:
                if a % g and b % g and (a - b) % g and alg((a, b), g):
                    hits.append(tag)
                    break
        if hits:
            out[f] = hits
    return out
routes = {2: (1, 2, 0, 3, 4), 4: (1, 2, 0, 3, 4), 5: (1, 2, 0, 3, 4), 6: (2, 3, 0, 4, 1), 7: (2, 4, 0, 3, 1), 11: (3, 4, 0, 1, 2)}


def check_routes(data):
    assert set(routes) == {i for i, (d, L, p) in enumerate(data) if not p}
    for idx, p in routes.items():
        d, L, _ = data[idx]
        assert [d[i] for i in p[:3]] == [5, 5, 4]
        rows = Counter((''.join(sorted(('ABHCD'[p.index(i)] for i in q))) for q in L))
        assert rows['AH'] == rows['BH'] == 1
        if idx == 2:
            assert rows['AB'] == rows['ABCD'] == rows['AC'] == rows['BC'] == 1
        else:
            assert rows['AB'] == 2
        if idx in [4, 5]:
            assert rows['CD'] == 2 and rows['AC'] + rows['BC'] == rows['AD'] + rows['BD'] == 2
            assert rows['AC'] + rows['AD'] == rows['BC'] + rows['BD'] == 2
        if idx in [6, 7]:
            assert rows['AC'] + rows['BC'] >= 3
        if idx == 11:
            assert d[p[3]] == 3 and rows['AC'] == rows['BC'] == 1


def check_field(args):
    t, f, subset = args
    W, V = pair(t)
    L = four(W) + four(V)
    g = fl.fmpq_mpoly(f, R)
    P = Field(g, L)
    A, B = (P.column(W), P.column(V))
    if (len(A), len(B), len(A.keys() & B.keys())) != (5, 5, 2):
        return
    counts = [0] * 6
    systems = {}
    hits = []
    for idx, steps in subset:
        explore(P, [A, B], steps, counts, systems, hits, [idx])
    for pairs in P.cache.values():
        for C, tag in pairs:
            D = canonical([A, B, C])
            systems.setdefault(D, None)
    return ([t, f, P.calls, counts[2:], hits], systems)


def scan(args):
    t, fs = args
    return filter_curves(t, fs)


def main(generate):
    data = read('patterns.json.gz')
    check_routes(data)
    cases = []
    sizes = []
    systems = {}
    results = []
    jobs = int(os.getenv('JOBS', 6))
    with get_context('fork').Pool(jobs) as pool:
        for t in (0, 1):
            rules = atlas(t)
            fs = sorted(set.union(*rules.values()))
            print(t, len(fs), {i: len(v) for i, v in rules.items()}, flush=True)
            out = {}
            for part in pool.imap(scan, [(t, fs[i:i + 48]) for i in range(0, len(fs), 48)]):
                out.update(part)
            print(t, 'remain', len(out), {i: len(v & set(out)) for i, v in rules.items()}, flush=True)
            sizes.append([len(fs), len(out)])
            subset = [(i, plan(d, L, routes[i])) for i, (d, L, p) in enumerate(data) if i in routes and (t or i == 2)]
            cases.extend(((t, f, subset) for f in sorted(out)))
        for val in pool.imap(check_field, cases, chunksize=2):
            if val:
                r, D = val
                results.append(r)
                systems.update(D)
    print(sizes, len(results), sum((r[2] for r in results)), 'tested', len(systems), 'systems', flush=True)
    assert not any((r[-1] for r in results))
    assert sum((r[-2][-1] for r in results)) == 0
    save = 'anchored.json.gz'
    native = Engine(None if generate else read(save)[0])
    for A, v in sorted(systems.items()):
        M = Matrix(A)
        rank = native.call(M)['rank']
        assert rank == M.rank() and (v is None or rank == v)
    assert native.used == set(native.records)
    out = json.loads(json.dumps([native.records, sizes, results]))
    if generate:
        record(save, out)
    else:
        assert out == read(save)

if __name__ == '__main__':
    main(sys.argv[1:] == ['--generate'])
