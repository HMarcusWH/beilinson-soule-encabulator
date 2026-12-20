"""Grow an ordinary prefix with the signed row incidence prescribed by the census."""
from common import *
from odd import design, options
from intersections import quota
from itertools import permutations


def firstsign(t):
    return next((a for a in t if a), 1) // abs(next((a for a in t if a), 1))


def orient(t):
    s = firstsign(t)
    return tuple((s * a for a in t))


def key(M):
    return tuple(sorted((orient(r) for r in M if any(r))))


def extensions(M, n):
    # For each possible relative scaling of the first n columns by signs,
    # return the prefix key and the signed tails in the same row coordinates.
    for sign in product((-1, 1), repeat=n - 1):
        p = (1,) + sign
        H = []
        for r in M:
            t = tuple((a * b for a, b in zip(r, p))) + tuple(r[n:])
            H.append(orient(t))
        yield (key([r[:n] for r in H]), tuple(sorted(H)))


def lookup(records, n):
    T = defaultdict(set)
    for i, w, M, v in records:
        for A, B in extensions(M, n):
            T[A].add(B)
    return T


def build(G):
    # Restrict to prefixes admitting a two-row growth order.
    return {s: [t for t in records if weight(P[t[0]], s)[0]] for s, sizes, r, P, records in G if s <= 4}


def matched(M, W, H, g):
    vals = {}
    for i, c in column(W, 1):
        hits = [j for j in H if equal(i, j, 0, g)]
        j, = hits
        vals[j] = c if equal(i, j, 1, g) else -c
    assert len(vals) == 5
    k = len(next(iter(M.values()))) if M else 0
    return {j: M.get(j, (0,) * k) + (vals.get(j, 0),) for j in H}


def work(t, n, db, part, total):
    T = [None, None] + [lookup(db, k) for k in range(2, 7 - n)]
    steps = []
    for k in range(2, 6 - n):
        D = defaultdict(set)
        for A in T[k + 1]:
            B = key([r[:k] for r in A])
            D[B].add(tuple(sorted((sum((1 << j for j, v in enumerate(r[:k]) if v)) for r in A if r[k] and any(r[:k])))))
        steps.append(D)
    stats = Counter()
    cursor = 0

    def visit(W, H, g, M):
        nonlocal cursor
        k = len(W)
        K = key(M.values())
        if K not in T[k]:
            return
        if k == 3:
            cursor += 1
            if (cursor - 1) % total != part:
                return
        if k != 2 or part == 0:
            stats[k] += 1
        if g is not None and rational(poly(g)):
            if k != 2 or part == 0:
                stats['rational'] += 1
            return
        if k == 6 - n:
            yield (g, [[[str(a), str(b)] for a, b in w] for w in W])
            return
        for req in sorted(steps[k - 2][K]):
            for sel in quota(H, req):
                for f, extra, h in options(tuple(((i, 1) for i in sel)), g):
                    N = tuple((i for i, s in extra))
                    if g is None and f is not None:
                        if not distinct(tuple(H) + N, f):
                            continue
                    elif not distinct(N, f) or any((equal(i, j, 0, f) for i in N for j in H)):
                        continue
                    B = H.copy()
                    for i in sel:
                        B[i] += 1 << k
                    for i in N:
                        B[i] = 1 << k
                    w = [I, O, U, rows[sel[0]], orbit(rows[sel[1]])[h][:2]]
                    A = matched(M, w, B, f)
                    yield from visit(W + [w], B, f, A)
    out = []
    for m in (3, 2):
        for P, Q, J, g in design(t, m):
            H = {i: a for a, L in enumerate((P, Q, J), 1) for i, c in L}
            W = list(pair(t))
            M = matched({}, W[0], H, g)
            M = matched(M, W[1], H, g)
            out.extend(visit(W, H, g, M))
    return [t, n, part, dict(stats), out]


def worker(a):
    return work(*a)


def main(generate):
    _, G = read('../campaign21/census.json.gz')
    save = '../campaign21/prefix.json.gz'
    args = [(t, n, V, i, m) for n, V in build(G).items() for t in (1, 0) for m in [12 if n == 2 and t else 3 if n == 2 else 1] for i in range(m)]
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        out = []
        for r in pool.imap_unordered(worker, args):
            print(r[:4], len(r[4]), sum((not f for f, W in r[4])), flush=True)
            out.append(r)
    data = json.loads(json.dumps(sorted(out)))
    if generate:
        record(save, data)
    else:
        assert read(save) == data

if __name__ == '__main__':
    main('--generate' in sys.argv)
