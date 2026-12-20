"""Small-circuit computation over Q(x,y)/g. Modular keys only filter exact tests."""
from third import pair, transforms, scan
from pairs import I, O, U, R, x, y, o, comparisons, det, cross, four, orbit
from sympy import Matrix
from itertools import combinations, permutations
from collections import Counter, defaultdict
import flint as fl
from math import gcd
from fractions import Fraction as Q


def alg(r, g):
    a, b = r
    if not g:
        return all((a.derivative(i) * b == a * b.derivative(i) for i in [0, 1]))

    def D(i):
        return a.derivative(i) * b - a * b.derivative(i)
    return (D(0) * g.derivative(1) - D(1) * g.derivative(0)) % g == 0


def eq(X, Y, g):
    f = det(X, Y)
    return not (f % g if g else f)


def same(W, V, g):
    for p in permutations(range(5)):
        if all((eq(cross(*W[:3], W[i]), cross(*(V[j] for j in p[:3]), V[p[i]]), g) for i in [3, 4])):
            return (-1) ** sum((a > b for i, a in enumerate(p) for b in p[i + 1:]))
    return 0


def types(j, x):
    return [I, O, U, (x, o), (o - x, o) if j == 0 else (o, o - x)]


def families(t):
    if t < 2:
        return pair(t)
    return (types((t - 2) // 2, x), types((t - 2) % 2, y))


def equations(t):
    W, V = families(t)
    L = four(W) + four(V)
    p, e = comparisons(L)
    if t == 1:
        return sorted(scan(t, same))
    return sorted((f for f in e if t == 0 or min(fl.fmpq_mpoly(f, R).degrees()) > 0))


def residue(p, v, poly):
    return sum((int(c.p) * pow(int(c.q), -1, p) * pow(v[0], i, p) * pow(v[1], j, p) for (i, j), c in poly.to_dict().items())) % p


def point(g, L):
    for prime in [1000003, 1000033, 1000037, 1000039, 1000081]:
        assert fl.fmpz(prime).is_prime()
        j = 0 if g.degrees()[0] > 0 else 1
        for n in range(1, 240):
            v = [(n + 831) ** 3 % prime] * 2
            v[j] = 1
            u = [0] * (g.degrees()[j] + 1)
            for m, c in g.to_dict().items():
                u[m[j]] += int(c.p) * pow(int(c.q), -1, prime) * pow(v[1 - j], m[1 - j], prime)
            for root, _ in fl.nmod_poly([q % prime for q in u], prime).roots():
                v[j] = int(root)
                assert not residue(prime, v, g)
                if all((residue(prime, v, z) for a, b in L for z in (a, b, a - b))):
                    return (prime, v)
    return None


class Partition:

    def __init__(self, g, L):
        self.g = g
        self.hash = defaultdict(list)
        self.n = 0
        self.reps = []
        self.pt = point(g, L)

    def key(self, a, b):
        if not self.pt:
            return 0
        p, v = self.pt
        y = residue(p, v, b)
        x = residue(p, v, a)
        assert x or y
        return None if not y else x * pow(y, -1, p) % p

    def add(self, r):
        a, b = r
        key = self.key(a, b)
        for u, v, i, h in self.hash[key]:
            if eq((a, b), (u, v), self.g):
                return (i, h)
        i = self.n
        self.n += 1
        self.reps.append(r)
        values = orbit(r)
        sign = 0 if any((h == -1 and eq((u, v), r, self.g) for u, v, h in values)) else 1
        for u, v, h in values:
            self.hash[self.key(u, v)].append((u, v, i, h * sign))
        return (i, sign)

    def col(self, L):
        C = Counter()
        for i, r in enumerate(L):
            k, h = self.add(r)
            C[k] += (-1) ** i * h
        return {i: v for i, v in C.items() if v}


def vector(cols):
    return Matrix([[v.get(i, 0) for v in cols] for i in sorted(set().union(*cols))])


def reduce_column(A, B, C):
    # Return projection modulo A,B, and both eliminated coordinates.
    i = next(iter(A))
    D = {q: A[i] * B.get(q, 0) - B.get(i, 0) * A.get(q, 0) for q in A.keys() | B.keys()}
    j = next((q for q in D if D[q]))
    d = D[j]
    a = C.get(i, 0) * B.get(j, 0) - C.get(j, 0) * B.get(i, 0)
    b = C.get(j, 0) * A[i] - C.get(i, 0) * A.get(j, 0)
    v = {k: d * C.get(k, 0) - a * A.get(k, 0) - b * B.get(k, 0) for k in A.keys() | B.keys() | C.keys()}
    v = {k: h for k, h in v.items() if h}
    if not v:
        return None
    h = gcd(*v.values()) * (1 if v[min(v)] > 0 else -1)
    return (tuple(sorted(((k, y // h) for k, y in v.items()))), Q(a, h), Q(b, h))


def rows(cols):
    # Reordering and reversing rows preserve the complete kernel.
    result = []
    for i in sorted(set().union(*cols)):
        row = tuple((c.get(i, 0) for c in cols))
        result.append(row if next((k for k in row if k)) > 0 else tuple((-k for k in row)))
    return tuple(sorted(result))


def solve(t, f):
    W, V = families(t)
    L = four(W) + four(V)
    g = fl.fmpq_mpoly(f, R)
    assert all(v % g for a, b in L for v in (a, b, a - b))
    P = Partition(g, L)
    A = P.col(L[:5])
    B = P.col(L[5:])
    D = vector([A, B])
    rank = D.rank()
    systems = {rows([A, B]): (rank, False)}
    if rank < 2:
        assert rank == 1 and A and B
        h = same(W, V, g)
        assert h and A == {k: v * h for k, v in B.items()}
        return ([t, f, 'same', h], systems)
    nonalg = {i for i in A.keys() | B.keys() if not alg(P.reps[i], g)}
    a, b = (A.keys() & nonalg, B.keys() & nonalg)
    profile = [*sorted((len(a), len(b))), len(a & b)]
    if t < 2:
        assert min(profile[:2]) >= 3 and max(profile[:2]) <= 5
        assert profile[1] - 1 > profile[2], (t, f, profile)
        if profile[:2] != [5, 5] or profile[2] < 2:
            return ([t, f, 'side', profile], systems)
    elif profile != [3, 3, 1]:
        return ([t, f, 'side', profile], systems)
    ids = []
    used = set()
    for i, r in enumerate(L):
        j, h = P.add(r)
        if j in nonalg and j not in used:
            ids.append(i)
            used.add(j)
    C = defaultdict(list)
    n = 0
    hits = []
    for tag, T in transforms(L, ids):
        QL = four(T)
        assert all((not eq(u, v, g) for u, v in combinations(T, 2)))
        H = P.col(QL)
        v = reduce_column(A, B, H)
        if not v:
            continue
        n += 1
        k, m, u = v
        for j, l, w, J in C[k]:
            # Test every pair in a common nonzero projective quotient bucket.
            matrix = rows([A, B, J, H])
            predicted = (3, l != m and w != u)
            assert systems.setdefault(matrix, predicted) == predicted
            if l != m and w != u:
                hits.append((j, tag))
        C[k].append((tag, m, u, H))
    return ([t, f, 'tested', profile, n, len(C), hits], systems)


def job(args):
    return solve(*args)
