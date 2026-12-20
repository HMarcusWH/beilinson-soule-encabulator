"""All four-exception grids. Relations are integral, including torsion."""
from incidence import read, record, Engine
from sympy import Matrix
from itertools import product, permutations, combinations
from functools import lru_cache
from flint import fmpz_mat
from collections import Counter
import sys


class V(tuple):

    def __add__(a, b):
        return V(map(int.__add__, a, b))

    def __sub__(a, b):
        return V(map(int.__sub__, a, b))

    def __neg__(a):
        return V(map(int.__neg__, a))


def study(P, engine):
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
    for a, b in combinations(pts, 2):
        if len(set(a) | set(b)) == 4:
            neq.add(sum([A[q] for q in set(a) | set(b)], X) - Y)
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
        B = fmpz_mat(list(mat))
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
    # Opposite oriented edges can agree by either ordering within each fibre.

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
        u, v = edge(j)
        for g, h in product([0, 1], repeat=2):
            m = canon(S0 + (a[0] - v[g], b[0] - u[h], fields[i // 3] - fields[j // 3]))
            if valid(m):
                options[i].append((j, m))
                options[j].append((i, m))
    for m in sorted(set((m for rows in options for _, m in rows if m))):
        assert engine.call(Matrix(m))['rank'] == len(m)
    print('grid', n - 1, 'cells', sum(map(len, options)) // 2, 'options', flush=True)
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
    print('states', sum(counts.values()), 'terminal lattices', len(final))
    for m in sorted(final):
        assert engine.call(Matrix(m))['rank'] == len(m) == n - 1
        # Compare integral row lattices with the families in Grids.md.
        if n == 5:
            model = [sum(A.values(), X) - h for h in [X, Y + Y]]
            forms = [canon([v] + [q + q - w for q in unit[1:4]]) for v, w in zip(model, [X, Y])]
            assert m in forms
        elif len(S0) == 8:
            u = unit[7]
            z = Y + Y + Y + Y
            values = [-u - Y - Y - Y, u - Y, -u - Y - Y, u - Y - Y, u - Y - Y - Y, -u - Y, -u]
            assert m == canon([q - v for q, v in zip(unit, values)] + [z])
        else:
            u = unit[7]
            h = unit[3] - u
            values = [u - h - Y, -u - h - Y, -u - h, u + h, u - Y, -u - Y, -u]
            assert m == canon([q - v for q, v in zip(unit, values)] + [h + h, Y + Y])
        # Each edge has a complete opposite pairing over the abstract quotient.

        def match(U):
            if not U:
                return True
            i = min(U)
            return any((j in U and all((zero(m, v) for v in r)) and match(U - {i, j}) for j, r in options[i]))
        assert match(frozenset(R))
    return [L, sorted(final)]


T = range(4)
S = list(permutations(T))


def sig(p):
    return sum((i > j for i, j in combinations(p, 2))) % 2


def inv(p):
    return tuple((p.index(i) for i in T))


def test(p):
    return max((len({p[i][j] for i in T if i != j}) for j in T)) <= 2


def canon(P):
    return min((tuple((tuple((t[P[i][j]] for j in inv(t))) for i in inv(t))) for t in S))


def main(generate):
    save = 'grids.json.gz'
    engine = Engine(None if generate else read(save)[0])
    results = []
    for s in (0, 1):
        C = Counter()
        for P in product(*[[p for p in S if p[i] == i and sig(p) == s] for i in T]):
            if test(P) and test(list(map(inv, P))):
                C[canon(P)] += 1
        for p, n in C.items():
            print(p, 'orbit', n, flush=True)
            results.append([p, n, *study(p, engine)])
    assert [len(row[-1]) for row in results] == [2, 0, 1, 0, 1]
    assert set(engine.records) == engine.used
    print(len(engine.used), 'native systems')
    import json
    out = json.loads(json.dumps([engine.records, results]))
    if generate:
        record(save, out)
    else:
        assert out == read(save)

if __name__ == '__main__':
    main(sys.argv[1:] == ['--generate'])
