"""Six active fields, all rows of degree two on an elliptic curve."""
from seven import *


def shapes6():
    pairs = sorted([sum((1 << j for j in c)) for c in combinations(N, 2)])
    perms = [[sum((1 << j for j in N if v >> p[j] & 1)) for v in range(64)] for p in permutations(N)]
    for h in range(3, -1, -1):
        seen = set()
        for L in combinations_with_replacement(pairs, 6 - h):
            if L in seen:
                continue
            seen.update((tuple(sorted((q[i] for i in L))) for q in perms))
            miss = tuple((sum((v >> j & 1 for v in L)) - 1 for j in N))
            if min(miss) < 0 or max(miss) > 3 - h:
                continue
            seen2 = set()
            st = [q for q in perms if tuple(sorted((q[i] for i in L))) == L]
            for A in combinations_with_replacement(pairs, 3 - h):
                if A in seen2:
                    continue
                if tuple((sum((v >> j & 1 for v in A)) for j in N)) != miss:
                    continue
                seen2.update((tuple(sorted((q[i] for i in A))) for q in st))
                yield (tuple((63 - v for v in L)) + (63,) * h + A)


def family():
    V = [tuple((int(i == j) for i in range(14))) for j in range(14)]
    T = V[:6]
    X = [(0,) * 14] + V[6:]
    h, B, C, d = (X[1], X[3], X[8], T[5])
    triple = lambda a: [a, add(a, h), sub(a, h)]
    labels = triple(X[0]) + triple(B) + [add(C, h), sub(C, h), C]
    relations = [add(add(h, h), h), sub(add(d, d), add(B, C))]
    relations.extend((sub(x, z) for x, z in zip(X, labels)))
    relations.extend((sub(t, z) for t, z in zip(T, [add(d, B)] * 3 + [d] * 3)))
    return canon(relations)


def verify(P, lines, generate):
    save = '../campaign21/six.json.gz'
    native = Engine(None if generate else read(save)[0])
    S = []
    out = []
    base = family()
    for line in lines:
        if not line.startswith('H'):
            S.append(list(map(int, line.split())))
            continue
        i, *r = map(int, line.split()[1:])
        assert len(r) == 196
        H = tuple((row for row in zip(*[iter(r)] * 14) if any(row)))
        kind, C = analyze(P[i], H, native, 6)
        if kind == 'family':
            assert i == 108
            assert all((not any(nf(H, r)) for r in base))
        out.append([i, kind, C, H])
    assert any((H == base and kind == 'family' for i, kind, C, H in out))
    assert native.used == set(native.records)
    checks = Counter((r[1] for r in out))
    print(checks, len(native.records), flush=True)
    assert checks == {'independent': 12, 'family': 16, 'translation': 6}
    data = json.loads(json.dumps([native.records, P, S, out]))
    if generate:
        record(save, data)
    else:
        assert data == read(save)

if __name__ == '__main__':
    P = list(shapes6())
    assert len(P) == 128
    verify(P, run(P, 6), '--generate' in sys.argv)
