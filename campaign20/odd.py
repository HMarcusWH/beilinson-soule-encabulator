"""Four-column parity condition before integral signing."""
from multiple import *
from sympy import Matrix


def options(chosen, g):
    (i, _), (j, _) = chosen[:2]
    targets = tuple(((a, 0) for a, b in chosen[2:]))
    for s in (-1, 1):
        for h, F in make((i, 1), (j, s)):
            for f, extra in meet(F, targets, g):
                yield (f, extra, h)


def design(t, n):
    A, B = [column(w, c) for w, c in zip(pair(t), (1, 1))]
    if n == 2:
        yield (A[:3], B[:3], A[3:], None)
    else:
        for (p, P), (q, Q) in product(select(A[:3], 1), select(B[:3], 1)):
            for f, _ in meet(p, ((q[0][0], 0),), None):
                assert f is not None
                if distinct(tuple((i for i, _ in A + Q)), f):
                    yield (P, Q, A[3:] + p, f)


def matrix(t, f, r, s):
    A, B = [column(w, c) for w, c in zip(pair(t), (1, 1))]

    def fresh(u):
        i, j, h = u
        return column([I, O, U, rows[i], orbit(rows[j])[h][:2]], 1)
    D = [A, B, fresh(r), fresh(s)]
    reps = []
    M = []
    for C in D:
        v = Counter()
        for i, c in C:
            for a, j in enumerate(reps):
                if equal(i, j, 0, f):
                    v[a] += c * (1 if equal(i, j, 1, f) else -1)
                    break
            else:
                v[len(reps)] = c
                reps.append(i)
        M.append(v)
    R0 = Matrix([[C[a] for C in M] for a in range(len(reps))])
    assert all((sum((abs(a) for a in R0[:, j])) == 5 for j in range(4)))
    assert all((sum(R0[i, :]) % 2 == 0 for i in range(len(reps))))
    return R0


def job(args):
    t, n = args
    counts = Counter()
    examples = []
    for P, Q, J, g in design(t, n):
        M = tuple((i for i, c in P + Q + J))
        assert distinct(M, g)
        for q in range(n):
            for quad in combinations(J, q):
                for C, E in select(P + Q, 5 - n):
                    if any((len(set(C) & set(V)) + q > n or len(set(E) & set(V)) + q > n for V in (P, Q))):
                        continue
                    targets = C + quad
                    for f, extra, h in options(targets, g):
                        counts['prefix'] += 1
                        if not distinct(M + tuple((i for i, c in extra)), f):
                            continue
                        D = E + quad + extra
                        for z, remaining, k in options(D, f):
                            assert not remaining
                            if not distinct(M + tuple((i for i, c in extra)), z):
                                continue
                            A = matrix(t, z, (targets[0][0], targets[1][0], h), (D[0][0], D[1][0], k))
                            if max((sum((bool(a * b) for a, b in zip(A[:, i], A[:, j]))) for i, j in combinations(range(4), 2))) > n:
                                continue
                            counts['dependent' if A.rank() < 4 else 'independent'] += 1
                            examples.append([z, [list(map(int, r)) for r in A.tolist()]])
    return [t, n, dict(counts), examples]


def main(generate):
    save = '../campaign20/odd.json.gz'
    native = Engine(None if generate else read(save)[0])
    with get_context('fork').Pool(int(os.getenv('JOBS', 4))) as pool:
        out = list(pool.imap(job, product(range(2), (2, 3))))
    arms = Counter()
    for t, n, D, hits in out:
        print(t, n, D)
        for f, M in hits:
            assert f and min(poly(f).degrees()) == 1
            assert native.call(Matrix(M))['rank'] == 4
            arms[f] += 1
    assert len(arms) == 4 and set(arms.values()) == {2}
    assert native.used == set(native.records)
    print('rational', sum(arms.values()), 'native', len(native.records))
    data = [native.records, out]
    if generate:
        record(save, data)
    else:
        assert data == read(save)

if __name__ == '__main__':
    main('--generate' in sys.argv)
