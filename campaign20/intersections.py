"""Search nonbinary even rows by their entire prefix incidence counts."""
from odd import design, options
from multiple import *
from sympy import Matrix


def trie(patterns):
    root = {}
    for L in patterns:
        D = root
        for n in range(1, 6):
            key = tuple(sorted((m % (1 << n) for m in L if m >> n & 1 and m % (1 << n))))
            D = D.setdefault(key, {})
    return root


def quota(H, req):
    # Select the actual rows with multiplicities prescribed by prefix masks.
    K = Counter(req)
    for sels in product(*(combinations([i for i in H if H[i] == m], a) for m, a in sorted(K.items(), key=lambda q: (len([i for i in H if H[i] == q[0]]), q[0])))):
        yield sum(sels, ())


def relation(W, f):
    C = [column(w, 1) for w in W]
    reps = []
    cols = []
    for T in C:
        v = Counter()
        for i, c in T:
            for j, a in enumerate(reps):
                if equal(i, a, 0, f):
                    v[j] += c if equal(i, a, 1, f) else -c
                    break
            else:
                v[len(reps)] = c
                reps.append(i)
        cols.append(v)
    A = Matrix([[C.get(j, 0) for C in cols] for j in range(len(reps))])
    assert all((sum((abs(c) for c in A[:, i])) == 5 for i in range(A.cols)))
    return A


def walk(item, handle_five=None):
    t, n, req, D, part, parts = item
    cursor = 0
    stats = Counter()
    hits = []

    def visit(W, H, g, D):
        nonlocal cursor
        k = len(W)
        # Split the two costly first-pair charts by third-word ordinal.
        if k == 3:
            cursor += 1
            if (cursor - 1) % parts != part:
                return
        if k != 2 or part == 0:
            stats[k] += 1
        if k == 5 and handle_five is not None:
            hits.extend(handle_five(W, H, g, D))
            return
        if k == 6:
            A = relation(W, g)
            assert sorted(H.values()) == sorted((sum((2 ** j for j in range(k) if A[i, j])) for i in range(A.rows)))
            if A.rank() == 5 and all(A.nullspace()[0]):
                hits.append((g, [list(map(int, r)) for r in A.tolist()], [[[str(a), str(b)] for a, b in w] for w in W]))
            return
        for key, nextD in D.items():
            for sel in quota(H, key):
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
                    visit(W + [w], B, f, nextD)
    for P, Q, J, g in design(t, n):
        H = {i: m for m, L in enumerate((P, Q, J), 1) for i, c in L}
        assert len(H) == 10 - n
        visit(list(pair(t)), H, g, {req: D})
    return [t, n, req, part, dict(stats), hits]


def tasks(L):
    work = []
    for edge, E in trie(L).items():
        for req, D in E.items():
            n = len(edge)
            parts = 10 if n == 2 and req == (2, 3) else 1
            for t in (0, 1):
                for part in range(parts):
                    work.append((t, n, req, D, part, parts))
    return sorted(work, key=lambda w: -w[-1])
