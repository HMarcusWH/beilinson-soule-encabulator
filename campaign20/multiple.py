"""Realize binary matches by signed two-row recovery, with exact exceptional divisors."""
import sys, os, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign15'))
from incidence import read, record, Engine
from pairs import I, O, U, X, Y, x, y, R, o, four, orbit, det, factors
from third import pair
from complete import alg, eq, point, residue
from itertools import product, combinations
from functools import lru_cache
from collections import Counter
import flint as fl
from graphs import catalog, code, plan
from multiprocessing import get_context
# Intern ordinary row representatives as indices to cache comparisons.
rows = []
ids = {}


def put(a, b):
    if not a or not b or a == b:
        return -1
    d = a.gcd(b)
    a, b = (a // d, b // d)
    u = b.leading_coefficient()
    a, b = (a / u, b / u)
    key = (str(a), str(b))
    if key not in ids:
        ids[key] = len(rows)
        rows.append((a, b))
    return ids[key]


def column(W, c):
    return tuple(((put(*r), (-1) ** i * c) for i, r in enumerate(four(W))))


@lru_cache(120000)
def make(a, b):
    i, c = a
    j, d = b
    C = []
    for h, (r, s, e) in enumerate(orbit(rows[j])):
        if c * e != -d:
            continue
        L = column([I, O, U, rows[i], (r, s)], -c)
        if any((j < 0 for j, t in L)):
            continue
        C.append((h, L[:3]))
    return C


@lru_cache(150000)
def match(a, b, sgn):
    # None denotes an identity. Otherwise take all admissible Q-divisors.
    D = set()
    for r, s, e in orbit(rows[b]):
        if sgn and e != sgn:
            continue
        f = det(rows[a], (r, s))
        if not f:
            return None
        if min(f.degrees()) > 0:
            D.update((h for h in factors(f) if min(poly(h).degrees()) > 0))
    return frozenset(D)


@lru_cache(60000)
def poly(h):
    return fl.fmpq_mpoly(h, R)


@lru_cache(300000)
def valid(i, g):
    a, b = rows[i]
    if g is None:
        return not alg((a, b), None)
    f = poly(g)
    return all((v % f for v in (a, b, a - b))) and (not alg((a, b), f))


@lru_cache(300000)
def equal(i, j, s, g):
    if i == j:
        return s != -1
    if g is None:
        return match(i, j, s) is None
    f = poly(g)
    return any((not det(rows[i], (a, b)) % f for a, b, e in orbit(rows[j]) if not s or e == s))


def distinct(ids, g):
    return all((valid(i, g) for i in ids)) and (not any((equal(i, j, 0, g) for i, j in combinations(ids, 2))))


def meet(L, targets, g):
    # Match each required target to a different free face.
    if not targets:
        yield (g, L)
        return
    (j, d), rest = (targets[0], targets[1:])
    for k, (i, c) in enumerate(L):
        if g is None:
            D = match(i, j, -c * d)
            cand = [None] if D is None else sorted(D)
        else:
            cand = [g] if equal(i, j, -c * d, g) else []
        for f in cand:
            yield from meet(L[:k] + L[k + 1:], rest, f)


def select(L, m):
    for K in combinations(range(len(L)), m):
        yield (tuple((L[i] for i in K)), tuple((v for i, v in enumerate(L) if i not in K)))


def test(L, end=6):
    A, B = [column(w, c) for w, c in zip(pair(1), (1, -1))]
    H = plan(L)
    counts = Counter()
    hits = []

    def visit(groups, g, seen, path):
        n = len(groups)
        counts[n] += 1
        if n == end:
            assert end == 6 and (not any(groups)) or (end == 5 and tuple(map(len, groups)) == H[4])
            hits.append((g, [([(str(rows[k][0]), str(rows[k][1]), s) for k, s in sel], h) for sel, h in path]))
            return
        for parts in product(*(select(V, m) for V, m in zip(groups, H[n - 1]))):
            chosen = sum((p[0] for p in parts), ())
            others = tuple((p[1] for p in parts))
            for h, F in make(*chosen[:2]):
                for f, extra in meet(F, chosen[2:], g):
                    allids = seen + tuple((i for i, c in extra))
                    if g is None and f is not None:
                        if not distinct(allids, f):
                            continue
                    else:
                        N = tuple((i for i, c in extra))
                        if not distinct(N, f) or any((equal(i, j, 0, f) for i in N for j in seen)):
                            continue
                    visit(others + (extra,), f, allids, path + [(chosen, h)])
    if H[0][0] == 2:
        S = tuple((i for i, c in A + B[:3]))
        assert distinct(S, None)
        visit((A[:3], B[:3]), None, S, [])
    else:
        for (p, P), (q, Q) in product(select(A[:3], 1), select(B[:3], 1)):
            for f, _ in meet(p, q, None):
                assert f is not None
                S = tuple((i for i, c in A + Q))
                if distinct(S, f):
                    visit((P, Q), f, S, [])
    return (code(L), dict(counts), hits)
from sympy import Matrix
from graphs import edges


def main(generate):
    save = '../campaign20/multiple.json.gz'
    native = Engine(None if generate else read(save)[0])
    graphs = catalog()
    C = [L for L in graphs if min(map(sum, plan(L))) >= 2]
    special = [code(L) for L in graphs if L not in C]
    assert len(C) == 30 and special == ['111111111111111', '310100101301103', '310100101310013']
    for L in graphs:
        M = Matrix([[int(k == i) - int(k == j) for k in range(6)] for (i, j), n in zip(edges, L) for _ in range(n)])
        assert M.shape == (15, 6) and native.call(M)['rank'] == 5 and (M * Matrix([1] * 6)).is_zero_matrix
    assert native.used == set(native.records)
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        out = list(pool.imap(test, C))
    candidates = Counter((g for name, D, hits in out for g, path in hits))
    print('graphs', len(graphs), 'orders', len(C), 'survivors', candidates, flush=True)
    for f in candidates:
        assert f is not None
        a = poly(f)
        assert a.degrees()[0] == 2 and a.discriminant(0) in [-3 * v * v for v in (y, y * (y - o), y - o)]
    total = [sum((D.get(i, 0) for name, D, hits in out)) for i in range(2, 7)]
    print('prefix counts', total, 'native', len(native.records))
    data = json.loads(json.dumps([native.records, out, special]))
    if generate:
        record(save, data)
    else:
        assert data == read(save)

if __name__ == '__main__':
    main('--generate' in sys.argv)
