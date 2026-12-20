"""Reconstruct short rows from two known signed rows and propagate all specializations."""
from prefix import *


def relation2(u, v, a, b):
    # Return the test determinant, signed weights, last ratio.
    r, s = u
    p, q = v
    if a == b == 1:
        return ((r * q + p * s) ** 2 - r * p * s * q - (r * q + p * s) * s * q, (1, 1, 1), (s * q - r * q - p * s, s * q))
    if a == b == 2:
        return (r * q + p * s, (-2, -2, 1), (r * r, s * s))
    if a == 2:
        return (r * r * q - p * s * s, (-2, 1, -2), (-r, s))
    return (p * p * s - r * q * q, (1, -2, -2), (-p, q))


@lru_cache(120000)
def transitions(i, j, a, b, g):
    out = set()
    for (r, s, e), (p, q, d) in product(orbit(rows[i]), orbit(rows[j])):
        test, (l, m, w), new = relation2((r, s), (p, q), abs(a), abs(b))
        if l * e * m * d != a * b:
            continue
        if not test:
            candidates = [g]
        elif g:
            candidates = [g] if not test % poly(g) else []
        else:
            candidates = [f for f in factors(test) if min(poly(f).degrees()) > 0]
        if not candidates:
            continue
        k = put(*new)
        for f in candidates:
            if k >= 0 and valid(k, f):
                out.add((f, k, w if a == e * l else -w))
    return sorted(out, key=str)


def grow(M, R, k, g):
    if k == 6:
        yield ('full', g, tuple(R))
        return
    j = next((j for j in range(k, 6) if sum((a >= 0 and t[j] != 0 for t, a in zip(M, R))) >= 2), None)
    if j is None:
        yield ('stuck', g, tuple(R))
        return
    if j != k:
        M = [list(r) for r in M]
        for r in M:
            r[k], r[j] = (r[j], r[k])
    p, q, z = sorted([m for m, r in enumerate(M) if r[k]], key=lambda m: R[m] < 0)
    for f, u, s in transitions(R[p], R[q], M[p][k], M[q][k], g):
        if f and rational(poly(f)):
            yield ('rational', f, ())
            continue
        if not g and f and (not distinct(tuple((i for i in R if i >= 0)), f)):
            continue
        N = R.copy()
        if R[z] >= 0:
            sign = 1 if M[z][k] == s else -1
            if not f:
                others = match(R[z], u, sign)
                if others is not None:
                    for F in sorted(others):
                        if rational(poly(F)):
                            yield ('rational', F, ())
                        elif distinct(tuple((i for i in N if i >= 0)), F):
                            yield from grow(M, N, k + 1, F)
                    continue
            elif not equal(R[z], u, sign, f):
                continue
        else:
            if any((equal(i, u, 0, f) for i in R if i >= 0)):
                continue
            N[z] = u if M[z][k] == s else put(*rows[u][::-1])
        yield from grow(M, N, k + 1, f)


def placements(A, targets):
    # A and all target prefixes have identical row multisets up to row signs.
    k = len(A[0])
    for M in targets:
        U = defaultdict(list)
        for t in M:
            U[t[:k]].append(t)
        order = tuple(sorted(U))
        for parts in product(*(set(permutations(U[t])) if any(t) else [tuple(U[t])] for t in order)):
            B = {t: list(p) for t, p in zip(order, parts)}
            L = [B[orient(t)].pop() for t in A]
            L.extend(B.get((0,) * k, []))
            assert len(L) == len(M)
            yield L


def unpack(W):
    return [[tuple((poly(a) for a in r)) for r in w] for w in W]


def inspect(H, f, W):
    k = len(W)
    w = unpack(W)
    g = poly(f) if f else None
    P = Partition(g, sum([four(V) for V in w], [])) if g else ExactPartition(None)
    A = [tuple(map(int, t)) for t in vector([P.col(four(V)) for V in w]).tolist()]
    assert len(P.reps) == len(A)
    if key(A) not in H:
        return
    R = [put(*(r if firstsign(t) == 1 else r[::-1])) for r, t in zip(P.reps, A)]
    for M in placements(A, H[key(A)]):
        for kind, h, N in grow(M, R + [-1] * (len(M) - len(R)), k, f):
            yield (kind, h, M, N)


def run(item):
    s, work, records = item
    H = lookup(records, 6 - s)
    numbers = Counter()
    hits = []
    for f, W in work:
        for kind, h, M, N in inspect(H, f, W):
            numbers[kind] += 1
            if kind != 'rational':
                hits.append([kind, h, M, W, [[str(a) for a in rows[i]] if i >= 0 else None for i in N]])
    return (numbers, hits)


def main(generate):
    from order import group
    _, G = read('../campaign21/census.json.gz')
    data = read('../campaign21/prefix.json.gz')
    save = '../campaign21/short.json.gz'
    D = {s: [t for t in records if group(sorted(P[t[0]], key=int.bit_count), t[1], s)[0] == 'ordinary'] for s, _, _, P, records in G if s <= 4}
    assert [len(D[i]) for i in range(2, 5)] == [1027, 182, 201]
    tasks = [(s, B[j:j + 40], D[s]) for t, s, part, stats, B in data for j in range(0, len(B), 40)]
    out = []
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        for i, (S, hits) in enumerate(pool.imap(run, tasks)):
            out.append((dict(S), hits))
            if i % 10 == 0 or hits:
                print(i, S, len(hits), flush=True)
    data = json.loads(json.dumps(out))
    if generate:
        record(save, data)
    else:
        assert read(save) == data
    print(len(out), sum((Counter(t) for t, h in out), Counter()))
    assert sum((len(h) for t, h in out)) == 80 and all((q[0] == 'full' for t, h in out for q in h))

if __name__ == '__main__':
    main('--generate' in sys.argv)
