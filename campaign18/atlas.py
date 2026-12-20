"""Closed configurations over y^2=x^3-x. Literal deletions and signed projective charts."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign16'))
from edges import I, O, U, X, Y, x, y, z, o, alg, cross, det, eq, omit, Partition, Counter, combinations, Matrix, sumcols, clean, matrix
from pairs import orbit
from complete import point, residue
from itertools import permutations
G = y * y - x * x * x + x
labels = [I, O, U, X, Y, (x + y + o, o), (2 * o, o), (x * x + y + 3 * o, o), (y + 5 * o, x + 2 * o), (x * x - 3 * o, x + y), (o - x, o), (o, x), (z - o, o), (o, y), (x * y, o), (x * x, o), (x + y, o), (x - y, o), (x + o, o), (y + o, o)]


def parity(w):
    return (-1) ** sum((a > b for a, b in combinations(w, 2)))


class Atlas:

    def __init__(self, L, full=False):
        self.full = full
        self.L = L
        self.V = {}
        self.edges = []
        self.sample_functions = []
        self.reps = []
        self.hash = {}
        self.const = set()
        self.words = {}
        self.orbits = {}
        self.edgekey = {}
        self.cache = {}
        assert all((det(a, b) % G for a, b in combinations(L, 2)))
        self.pts = point(G, [cross(*w) for w in combinations(L, 4)])
        self.pr = Partition(G, [])
        self.pr.pt = self.pts if '--exact' not in sys.argv else None
        if '--exact' in sys.argv:
            self.pts = None
        for i, v in enumerate(L):
            if eq(v, I, G) or alg(v, G):
                self.const.add(i)

    def form(self, u):
        return cross(*(self.L[i] for i in u))

    def signed(self, u):
        if u not in self.cache:
            v = self.form(u)
            self.cache[u] = self.pr.add(v)
        return self.cache[u]

    def edge(self, r):
        a, b = r

        def D(t):
            return (t.derivative(0) * G.derivative(1) - t.derivative(1) * G.derivative(0)) % G
        n = (D(a) * b - a * D(b)) % G
        d = a * b % G
        if not n:
            return (None, 0)
        # A modular key only chooses the comparisons. Equal differentials
        # agree at this point, and all compared denominators are units there.
        k = 0
        if self.pts:
            p, v = self.pts
            k = residue(p, v, n) * pow(residue(p, v, d), -1, p) % p
        for i, s in self.hash.get(k, []):
            N, B = self.edges[i]
            if not (n * B - s * N * d) % G:
                return (i, s)
        j = len(self.edges)
        self.edges.append((n, d))
        self.sample_functions.append(r)
        self.hash.setdefault(k, []).append((j, 1))
        self.hash.setdefault(-k % p if self.pts else 0, []).append((j, -1))
        return (j, 1)

    def triangle(self, j):
        if j not in self.edgekey:
            a, b = self.pr.reps[j]
            C = Counter()
            for r in [(a, b), (a - b, a), (b, a - b)]:
                h, s = self.edge(r)
                C[h] += s
            self.edgekey[j] = clean(C)
            assert bool(self.edgekey[j]) != alg((a, b), G)
        return self.edgekey[j]

    def column(self, u):
        if u in self.words:
            return self.words[u]
        faces = [self.signed(omit(u, i)) for i in range(5)]
        if not self.full and any((alg(self.pr.reps[j], G) for j, s in faces)):
            self.words[u] = (None, 0)
            return self.words[u]
        # Identify all ordered cross-ratios exactly, including their six
        # values. A common ordered triple determines the projectivity.

        def ratio_id(v):
            if v not in self.orbits:
                j, h = self.signed(v)
                a = self.form(v)
                t = min((i for i, (l, r, s) in enumerate(orbit(self.pr.reps[j])) if eq(a, (l, r), G)))
                self.orbits[v] = (j, t)
            return self.orbits[v]
        signs = {}
        for w in permutations(u):
            pair = (ratio_id(w[:4]), ratio_id(w[:3] + w[4:]))
            signs.setdefault(pair, set()).add(parity(w))
        m = min(signs)
        C = sumcols((((-1) ** i * s, self.triangle(j)) for i, (j, s) in enumerate(faces)))
        if len(signs[m]) > 1:
            assert not C
            self.words[u] = (None, 0)
        else:
            s = next(iter(signs[m]))
            if m not in self.V:
                self.V[m] = (len(self.reps), s)
                self.reps.append((u, C))
            j, t = self.V[m]
            assert C == sumcols([(s * t, self.reps[j][1])])
            self.words[u] = (j, s * t)
        return self.words[u]

    def delete(self, u):
        C = Counter()
        for i in range(6):
            j, s = self.column(omit(u, i))
            C[j] += (-1) ** i * s
        return clean(C)

    def window(self, L):
        ids = sorted({self.column(w)[0] for w in combinations(sorted(L), 5) if self.column(w)[1]})
        S = [w for w in combinations(sorted(L), 6)]
        D = [self.delete(w) for w in S]
        R = matrix([self.reps[i][1] for i in ids])
        B = Matrix([[C.get(j, 0) for C in D] for j in ids])
        assert (R * B).is_zero_matrix
        return (ids, S, R, B)


def systems():
    yield ('plain', list(range(10)))
    yield ('transforms', [0, 1, 2, 3, 4, 10, 11, 12, 13, 14])
    yield ('sums', [0, 1, 2, 3, 4, 16, 17, 18, 19, 6])


def demo():
    for name, L in systems():
        A = Atlas([labels[j] for j in L])
        for n in range(6, len(L) + 1):
            ids, S, R, B = A.window(range(n))
            r = len(R.rref()[1])
            t = len(B.rref()[1])
            print(name, n, R.shape, r, t, R.cols - r - t, flush=True)

if __name__ == '__main__':
    demo()
