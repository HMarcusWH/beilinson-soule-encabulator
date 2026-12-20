"""All four-exception grids. Relations are integral, including torsion."""
from pathlib import Path
import sys, json
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign15'))
from grids import V, T, S, canon, sig, test, inv
from incidence import read, record, Engine
from sympy import Matrix
from itertools import product, permutations, combinations
from functools import lru_cache
from flint import fmpz_mat
from collections import Counter


def study(P, engine, reverse=False):
    # The free generators are the occupied cells in sorted order, then Y.
    # X is the zero of the group law. Never divide the relations by a gcd.
    pts = [[(j, p[j]) for j in T if j != i] for i, p in enumerate(P)]
    L = sorted(set(sum(pts, [])))
    n = len(L) + 1
    unit = [V((int(i == j) for i in range(n))) for j in range(n)]
    X, Y = (unit[-1] - unit[-1], unit[-1])
    A = dict(zip(L, unit))
    neq = {Y}
    sys0 = set()
    for p, q in combinations(L, 2):
        a, b = (A[p], A[q])
        neq.add(a - b)
        for h, z in enumerate([X, Y]):
            (sys0 if p[h] == q[h] else neq).add(a + b - z)
    triangles = []
    fields = []
    for i, side in enumerate(pts):
        for j in range(3):
            p, q = [A[v] for k, v in enumerate(side) if k != j]
            r = A[side[j]]
            d = X + Y - p - q
            F = [(X - q, Y - p), (X - p, Y - q), (r, d - r)]
            if (i + j) % 2:
                F.reverse()
            triangles.append(F)
            fields.append(d)
            neq.update([d - X, d - Y])
            for a, b in combinations(F, 2):
                neq.update([a[0] - b[0], a[0] - b[1]])

    def canon(mat):
        B = fmpz_mat(list(mat)[::-1] if reverse else list(mat))
        H, U = B.hnf(transform=True)
        assert U * B == H and abs(U.det()) == 1
        return tuple((tuple(map(int, r)) for r in H.tolist() if any(r)))

    def zero(mat, v):
        for r in mat:
            j = next((i for i, x in enumerate(r) if x))
            if v[j] == 0:
                continue
            if v[j] % r[j]:
                return False
            t = v[j] // r[j]
            v = tuple((a - t * b for a, b in zip(v, r)))
        return not any(v)

    def valid(m):
        return not any((zero(m, v) for v in neq))
    # Allow either edge orientation and both orderings inside each fibre.

    def edge(i):
        t, k = divmod(i, 3)
        return (triangles[t][k], triangles[t][(k + 1) % 3])
    R = range(36)
    S0 = canon(sys0) if sys0 else ()
    assert valid(S0)
    options = [[] for _ in R]
    for i, j in combinations(R, 2):
        if i // 9 == j // 9:
            continue
        a, b = edge(i)
        for g, h, swap in product([0, 1], repeat=3):
            u, v = edge(j)[::-1 if swap else 1]
            m = canon(S0 + (a[0] - v[g], b[0] - u[h], fields[i // 3] - fields[j // 3]))
            if valid(m):
                options[i].append((j, m))
                options[j].append((i, m))
    counts = Counter()
    final = set()

    @lru_cache(maxsize=30000)
    def merge(m, r):
        a = canon(m + r)
        return a if valid(a) else None

    @lru_cache(maxsize=30000)
    def solve(m, U):
        counts[len(U)] += 1
        if not U:
            final.add(m)
            return
        # Pick an edge with few partners. For that edge keep every partner.
        best = None
        for i in sorted(U, key=lambda x: len(options[x])):
            opts = set()
            for j, r in options[i]:
                if j not in U:
                    continue
                val = merge(m, r)
                if val is not None:
                    opts.add((i, j, val))
                if best and len(opts) >= len(best):
                    break
            if not opts:
                return
            if not best or len(opts) < len(best):
                best = opts
            if len(best) == 1:
                break
        for i, j, val in best:
            solve(val, U - {i, j})
    solve(S0, frozenset(R))

    def reduce_row(m, v):
        for r in m:
            j = next((i for i, x in enumerate(r) if x))
            q = v[j] // r[j]
            v = tuple((a - q * b for a, b in zip(v, r)))
        return v
    for m in sorted(final):
        # Independent check on terminal relations. Recover the signed
        # edge chain with alternating word coefficients, without pairing.
        assert len(set(map(sig, P))) == 1
        assert engine.call(Matrix(m))['rank'] == len(m)
        oriented = Counter()
        for i in R:
            a, b = [tuple(sorted((reduce_row(m, t) for t in pair))) for pair in edge(i)]
            assert a != b
            u, v = sorted([a, b])
            oriented[reduce_row(m, fields[i // 3]), u, v] += 1 if a == u else -1
        assert not any(oriented.values())
    return sorted(final)


def main(generate, reverse):
    C = Counter()
    for P in product(*[[p for p in S if p[i] == i] for i in T]):
        if test(P) and test(list(map(inv, P))):
            C[canon(P)] += 1
    assert len(C) == 13
    saved = '../campaign17/parity.json.gz'
    native = Engine(None if generate else read(saved)[0])
    rows = [[P, n, study(P, native, reverse)] for P, n in sorted(C.items())]
    assert sorted((len(r[-1]) for r in rows)) == [0] * 10 + [1, 2, 164]
    assert native.used == set(native.records)
    out = json.loads(json.dumps([native.records, rows]))
    if generate:
        record(saved, out)
    else:
        assert out == read(saved)
    print('two fields', sum(C.values()), len(C), 'grids, 167 integral lattices, all orientable', len(native.records), 'certificates')

if __name__ == '__main__':
    main('--generate' in sys.argv, '--reverse' in sys.argv)
