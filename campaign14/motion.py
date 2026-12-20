"""Oriented paths and two-endpoint five-word moves. All coefficients are rational."""
from fractions import Fraction as Q
from itertools import permutations, combinations
from functools import lru_cache
from collections import Counter

if not __debug__:
    raise RuntimeError('Assertions required')


def point(x):
    return (Q(1), Q(0)) if x is None else (Q(x), Q(1))


def ratio(x, y):
    return None if not y else Q(x, y)


def det(a, b):
    x, y = point(a)
    u, v = point(b)
    return x * v - y * u


def mob(a, b, c, x):
    return ratio(det(a, c) * det(b, x), det(b, c) * det(a, x))


def parity(p):
    return (-1) ** sum((a > b for i, a in enumerate(p) for b in p[i + 1:]))


def add(C, k, q):
    if q:
        C[k] += q
    if not C[k]:
        C.pop(k, None)


def group(n):
    return [(p, parity(p)) for p in permutations(range(n))]


groups = {n: group(n) for n in (4, 5)}


@lru_cache(None)
def orbit(w):
    # Return the canonical tuple, signed multiplicity of this ordering and normalizing permutation.
    keys = {}
    for p, s in groups[len(w)]:
        v = [w[i] for i in p]
        if len(v) == 4:
            a, b, c, d = v
            k = (mob(a, b, c, d),)
        else:
            a, b, c, d, e = v
            k = (mob(a, e, d, b), mob(a, e, d, c))
        if k not in keys:
            keys[k] = {}
        keys[k].setdefault(s, p)
    k = min(keys)
    return (k, keys[k])


def project(w):
    if len(set(w)) < len(w):
        return ((), 0)
    k, h = orbit(w)
    return (k, 0 if len(h) > 1 else next(iter(h)))


def face(w, i):
    return w[:i] + w[i + 1:]


def boundary(w):
    d = Counter()
    for i in range(len(w)):
        k, h = project(face(w, i))
        add(d, k, (-1) ** i * h)
    return d


# A moving label is (constant numerator, z numerator, constant denominator, z denominator).


def const(a):
    x, y = point(a)
    return (x, Q(0), y, Q(0))
Z = (Q(0), Q(1), Q(1), Q(0))


def move(a, b):
    assert a != b
    x, y = point(a)
    u, v = point(b)
    return (x, u, y, v)


def at(p, e):
    return ratio(p[e], p[e + 2]) if moving(p) else ratio(p[0], p[2])


def moving(p):
    return p[0] * p[3] != p[1] * p[2]


def pre(p, a):
    x, y = point(a)
    return ratio(x * p[2] - y * p[0], y * p[1] - x * p[3])


def lift(w, i, j):
    L = list(map(const, w))
    L[i] = move(w[i], w[j])
    return tuple(L)


def emit(C, w, q):
    # Combine literal permutations, leaving the projective signs for independent replay.
    assert len(set(w)) == 5 and sum(map(moving, w)) <= 3
    for e in [0, 1]:
        assert 3 <= len({at(p, e) for p in w}) < 5
    add(C, tuple(sorted(w)), q * parity(w))


def change(C, A, B, c):
    """Emit c*(dA-dB) via the four other faces of their union."""
    i, = [i for i in range(5) if A[i] != B[i]]
    # Scalar copies of a moving label are the same projective function.
    a, b = (A[i], B[i])
    if moving(a) and moving(b) and all((a[j] * b[k] == b[j] * a[k] for j, k in combinations(range(4), 2))):
        return
    W = A[:i] + (A[i], B[i]) + A[i + 1:]
    assert len(set(W)) == 6
    for j in range(6):
        if j not in (i, i + 1):
            emit(C, face(W, j), (-1) ** (j + i) * c)


def one_to_one(C, A, B, c):
    if A == B:
        return
    assert tuple((at(p, 0) for p in A)) == tuple((at(p, 0) for p in B))
    i, = [j for j in range(5) if moving(A[j])]
    j, = [k for k in range(5) if moving(B[k])]
    if i == j:
        change(C, A, B, c)
        return
    # Change the two destinations first to get disjoint collision pairs.
    u, v = [k for k in range(5) if k not in (i, j)][:2]
    w = tuple((at(p, 0) for p in A))
    L, R = (lift(w, i, u), lift(w, j, v))
    D = L[:j] + (R[j],) + L[j + 1:]
    for X, Y in [(A, L), (L, D), (D, R), (R, B)]:
        if X != Y:
            change(C, X, Y, c)


def align(A, p):
    # Apply one constant projectivity to an entire path.
    V = [A[i] for i in p]
    a, b, c = [at(V[i], 0) for i in (0, 4, 3)]

    def act(P):
        x, u, y, v = P
        h, k = point(a)
        l, m = point(b)
        s, t = (det(a, c), det(b, c))
        return (s * (l * y - m * x), s * (l * v - m * u), t * (h * y - k * x), t * (h * v - k * u))
    # Retain exact constant labels, and remove scalar choices on moving labels.

    def reduce(P):
        if not moving(P):
            return const(at(P, 0))
        g = next((q for q in P if q))
        return tuple((v / g for v in P))
    return tuple((reduce(act(f)) for f in V))


def canonical(k):
    s, r = k
    return (const(None), const(s), const(r), const(1), Z)


def compress(C, A, c):
    """Convert c*dA to a canonical moving word, modulo emitted bad moves."""
    U = tuple((at(p, 0) for p in A))
    m = [i for i, f in enumerate(A) if moving(f)]
    assert len(set(U)) == 5 and len(m) in (1, 2)
    if len(m) == 2:
        fixed = [j for j in range(5) if j not in m]
        targets = [at(A[i], 1) for i in m]
        assert len(set(targets)) == 2
        for j in m:
            if at(A[j], 1) not in [U[k] for k in fixed]:
                h = next((k for k in fixed if U[k] not in targets))
                B = A[:j] + (move(U[j], U[h]),) + A[j + 1:]
                change(C, A, B, c)
                A = B
        i = m[0]
        B = A[:i] + (const(U[i]),) + A[i + 1:]
        change(C, A, B, c)
        A = B
    k, perms = orbit(U)
    total = 0
    for sign, p in perms.items():
        weight = Q(c * sign, len(perms))
        one_to_one(C, align(A, p), canonical(k), weight)
        total += weight
    return (k, total)


def initial(C, k, c):
    s, r = k
    A = (1 - s) / (1 - r)
    F = (-A * r, A, -s, Q(1))
    emit(C, (const(None), const(0), const(1), F, Z), c)
    emit(C, (const(None), const(0), const(r), const(A * r), Z), -c)
    # H=d(B-C(0,r,q))-d(canonical(k)).


def eliminate(C, w, c):
    """Reduce a linear-motion relation from two disjoint collisions."""
    a = list(map(const, w))
    a[0], a[2] = (move(w[0], w[1]), move(w[2], w[3]))
    H = Counter()
    for i in range(6):
        k, v = compress(C, face(tuple(a), i), c * (-1) ** i)
        add(H, k, v)
    return H


def terms(C):
    return [[str(c), [[str(x) for x in line] for line in w]] for w, c in sorted(C.items())]
