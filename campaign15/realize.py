"""Realize diagrams from pairs sharing three rows or two short words sharing one."""
from incidence import read, record, Engine
from complete import Partition, alg, eq, families
from pairs import R, I, O, U, four, orbit, comparisons
from collections import Counter, defaultdict
from itertools import combinations
import flint as fl
from multiprocessing import get_context
from math import gcd
from sympy import Matrix
import json, sys, os


def profile(D):
    # Bits encode the columns already chosen that contain a row.
    masks = defaultdict(int)
    for i, c in enumerate(D):
        for j in c:
            masks[j] |= 1 << i
    return masks


def normalized(C):
    if not C:
        return ()
    h = gcd(*C.values()) * (1 if C[min(C)] > 0 else -1)
    return tuple(sorted(((i, x // h) for i, x in C.items())))


def canonical(D):
    A = []
    for j in sorted(set().union(*D)):
        row = tuple((c.get(j, 0) for c in D))
        A.append(row if next((x for x in row if x)) > 0 else tuple((-x for x in row)))
    return tuple(sorted(A))


def plan(d, L, p):
    rows = [sum((1 << p.index(i) for i in q)) for q in L]
    out = []
    for n in range(2, len(p)):
        old = [x % 2 ** n for x in rows]
        counts = Counter(old)
        known = [m for m, x in zip(old, rows) if m and x >> n & 1]
        assert len(known) >= 2
        a, b = min(combinations(sorted(known), 2), key=lambda q: counts[q[0]] * (counts[q[1]] - (q[0] == q[1])))
        req = Counter((x % 2 ** (n + 1) for x in rows))
        req.pop(0, None)
        out.append((a, b, d[p[n]], req))
    return out


class Field(Partition):

    def __init__(self, g, L):
        super().__init__(g, L)
        self.trans = {}
        self.cache = {}
        self.calls = 0

    def column(self, W):
        C = self.col(four(W))
        for i in C:
            if i not in self.trans:
                self.trans[i] = not alg(self.reps[i], self.g)
        return {i: h for i, h in C.items() if self.trans[i]}

    def options(self, i, j):
        if i > j:
            i, j = (j, i)
        if (i, j) not in self.cache:
            found = {}
            a = self.reps[i]
            for t, (u, v, s) in enumerate(orbit(self.reps[j])):
                assert not eq(a, (u, v), self.g)
                W = [I, O, U, a, (u, v)]
                C = self.column(W)
                self.calls += 1
                if i not in C or j not in C:
                    continue
                found[normalized(C)] = (C, (i, j, t))
            self.cache[i, j] = list(found.values())
        return self.cache[i, j]


def explore(P, D, steps, counts, systems, hits, tags):
    n = len(D)
    if n == len(steps) + 2:
        A = canonical(D)
        rank = systems.get(A)
        if rank is None:
            M = Matrix(A)
            rank = M.rank()
            systems[A] = rank
        counts[n] += 1
        if rank < n:
            N = Matrix(A).nullspace()
            if all((any((v[i] for v in N)) for i in range(n))):
                hits.append(tags)
        return
    a, b, d, req = steps[n - 2]
    masks = profile(D)
    pairs = {tuple(sorted((i, j))) for i, u in masks.items() if u == a for j, v in masks.items() if i != j and v == b}
    for i, j in sorted(pairs):
        for C, tag in P.options(i, j):
            if len(C) != d:
                continue
            nxt = D + [C]
            if Counter(profile(nxt).values()) != req:
                continue
            counts[n] += 1
            explore(P, nxt, steps, counts, systems, hits, tags + [tag])


def factors(t):
    W, V = families(t)
    _, e = comparisons(four(W) + four(V))
    return sorted((f for f in e if min(fl.fmpq_mpoly(f, R).degrees()) > 0))


def job(args):
    t, f, subset = args
    W, V = families(t)
    L = four(W) + four(V)
    g = fl.fmpq_mpoly(f, R)
    P = Field(g, L)
    A, B = (P.column(W), P.column(V))
    h = len(A.keys() & B.keys())
    if t < 2:
        assert h < 3 or (len(A) == len(B) == 5 or normalized(A) == normalized(B))
    if (len(A), len(B), h) != ((5, 5, 3) if t < 2 else (3, 3, 1)):
        return
    counts = [0] * 6
    systems = {}
    hits = []
    for idx, steps in subset:
        explore(P, [A, B], steps, counts, systems, hits, [idx])
    for (i, j), pairs in P.cache.items():
        for C, tag in pairs:
            D = canonical([A, B, C])
            systems[D] = Matrix(D).rank()
    return ([t, f, P.calls, counts[2:], hits], systems)


def main(generate):
    data = read('patterns.json.gz')
    args = []
    for t in (0, 1, 2, 3, 4, 5):
        subset = [(i, plan(d, L, p)) for i, (d, L, p) in enumerate(data) if p and d[p[0]] == (5 if t < 2 else 3)]
        args.extend(((t, f, subset) for f in factors(t)))
    results = []
    systems = {}
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        for i, V in enumerate(pool.imap(job, args)):
            if not V:
                continue
            r, D = V
            systems.update(D)
            results.append(r)
            if r[-1]:
                print('hit', r[:4], len(r[-1]), flush=True)
            if i % 20 == 0:
                print(i, len(systems), flush=True)
    print('total', len(results), 'candidates', sum((x[2] for x in results)), 'survivors', sum((len(x[-1]) for x in results)), len(systems), 'systems', flush=True)
    assert not any((r[-1] for r in results))
    assert sum((r[-2][-1] for r in results)) == 0
    save = 'realized.json.gz'
    native = Engine(None if generate else read(save)[0])
    for m, rank in sorted(systems.items()):
        assert native.call(Matrix(m))['rank'] == rank
    assert native.used == set(native.records)
    out = json.loads(json.dumps([native.records, results]))
    if generate:
        record(save, out)
    else:
        assert out == read(save)

if __name__ == '__main__':
    main(sys.argv[1:] == ['--generate'])
