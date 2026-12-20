"""Grow a six-word diagram starting from two short words."""
from short import *
from order import group
from itertools import permutations


def valid_set(R, g):
    return distinct(tuple((i for i in R if i >= 0)), g)


def attach(R, h, i, sgn, g):
    # The new row i contributes with sign sgn relative to target slot h.
    j = R[h]
    if j < 0:
        if i < 0 or not valid(i, g) or any((equal(i, b, 0, g) for b in R if b >= 0)):
            return
        A = R.copy()
        A[h] = i if sgn == 1 else put(*rows[i][::-1])
        yield (A, g)
    elif g:
        if equal(i, j, sgn, g):
            yield (R, g)
    else:
        F = match(i, j, sgn)
        if F is None:
            yield (R, None)
        else:
            for f in sorted(F):
                if valid_set(R, f):
                    yield (R, f)


def seed(L, w, j, z, M, orientation):
    indices = [i for i, m in enumerate(L) if m >> j & 1]
    if w[j] < 0:
        d = z * z - z + o
        V = [(o - z, d, 1), (z, d, 1), (z * (z - o), d, 1)]
    else:
        indices.sort(key=lambda i: i == w[j])
        V = [(z, o, -2), (-z, o, -2), (z * z, o, 1)]
    out = {}
    for i, (a, b, c) in zip(indices, V):
        assert abs(c) == abs(M[i][j])
        out[i] = put(a, b) if c * orientation == M[i][j] else put(b, a)
    return out


def start(L, w, M, a, b):
    for eps, eta in product((-1, 1), repeat=2):
        A = seed(L, w, a, x, M, eps)
        B = seed(L, w, b, y, M, eta)
        common = set(A) & set(B)
        R = [A[i] if i in A else B.get(i, -1) for i in range(len(L))]
        if common:
            i, = common
            F = match(A[i], B[i], 1)
            assert F is not None
            for f in sorted(F):
                if valid_set(R, f):
                    yield (R, f)
        else:
            assert valid_set(R, None)
            yield (R, None)


def insert(R, g, T):
    P = sorted((i for i, t in enumerate(T) if t), key=lambda j: R[j] < 0)
    a, b = P[:2]
    i, j = (R[a], R[b])
    assert i >= 0 and j >= 0
    if len(P) == 3:
        h = P[2]
        for f, u, s in transitions(i, j, T[a], T[b], g):
            if f and (not g) and (not valid_set(R, f)):
                continue
            yield from attach(R, h, u, 1 if s == T[h] else -1, f)
    else:
        # Fix first two slots by a common ordering of the anchors.
        assert len(P) == 5
        for h, F in make((i, T[a]), (j, T[b])):

            def recurse(A, f, D):
                if not D:
                    yield (A, f)
                    return
                p, (u, c) = D[0]
                for B, l in attach(A, p, u, 1 if -c == T[p] else -1, f):
                    yield from recurse(B, l, D[1:])
            for V in permutations(F):
                yield from recurse(R, g, list(zip(P[2:], V)))


def solve(item):
    s, i, L, w, M, W = item
    stats = Counter()
    hits = []

    def visit(R, g, p):
        stats[p] += 1
        if g and rational(poly(g)):
            stats['rational'] += 1
            return
        if p == 6:
            assert all((i >= 0 for i in R)) and valid_set(R, g)
            hits.append([g, [[str(a) for a in rows[i]] for i in R]])
            return
        T = [r[W[p]] for r in M]
        for B, f in insert(R, g, T):
            visit(B, f, p + 1)
    for R, g in start(L, w, M, *W[:2]):
        visit(R, g, 2)
    return (s, i, W, dict(stats), hits)


def get_jobs(G):
    D = Counter()
    jobs = []
    rest = []
    for s, _, _, P, records in G:
        for i, (j, w, M, v) in enumerate(records):
            L = sorted(P[j], key=int.bit_count)
            kind, W = group(L, w, s)
            D[s, kind] += 1
            if kind in ('free', 'linked'):
                jobs.append((s, i, L, w, M, W))
            if kind == 'none':
                rest.append((s, j))
    assert rest == [(2, 8), (2, 8), (2, 9), (2, 9)]
    print(D, flush=True)
    return jobs


def main(generate):
    _, G = read('../campaign21/census.json.gz')
    save = '../campaign21/seeds.json.gz'
    args = get_jobs(G)
    out = []
    with get_context('fork').Pool(int(os.getenv('JOBS', 5))) as pool:
        for r in pool.imap_unordered(solve, args):
            print(r[:4], len(r[-1]), flush=True)
            out.append(r)
    assert not any((r[-1] for r in out))
    data = json.loads(json.dumps(sorted(out)))
    if generate:
        record(save, data)
    else:
        assert read(save) == data

if __name__ == '__main__':
    main('--generate' in sys.argv)
