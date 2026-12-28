"""One mixed column per packet and the order-six Krylov comparison.

    python3 -IB roadmap/fibre_residues.py --engine ../Riemann-Encabulator-2 --full

See FIBRE-RESIDUES.md. The arrays use rational arithmetic on
y^2=x^3+17, with good reduction only for nonvanishing. Separate lift
controls work in characteristics 2, 3 and 101.
"""
import argparse
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from terminal_flags import primitive, residue, pl, rt, td, N, load_engine
from source_factorization import Basis, apply

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def reduce_poly(t, f):
    while t and len(t) >= len(f):
        r = Fraction(t[-1], f[-1])
        t = pl.plus(t, (0,)*(len(t)-len(f))+f, -r)
    return t


def linear(v, cols):
    u = rt.ZERO
    for a, col in zip(v, cols):
        u = pl.combine(u, col, a)
    return u


def krylov(h, seed):
    rand = Random(seed)
    v = [(tuple(rand.randint(1, 25) for _ in range(i))+(1,), ()) for i in N]
    # The residue functional is the coefficient of x^2 y, up to scale.
    def trace(u):
        a = residue(u, h)[1]
        return a[2] if len(a) == 3 else 0
    gram = [[trace(rt.times(a, b)) for a in v] for b in v]
    dual = [linear(row, v) for row in td.inverse(gram)]
    for a in v+dual:
        assert rt.coprime(primitive(a[0]), rt.norm(h))
    high = {}
    labels = []
    for i, d in enumerate(dual):
        row = {}
        for j, a in enumerate(v):
            u = rt.times(d, a)
            assert trace(u) == int(i == j)
            if i == j:
                continue
            t = residue(u, h)
            assert pl.degree(t) <= 5
            z = trace(rt.times(((0, 1), ()), u))
            assert z == (t[1][1] if len(t[1]) == 2 else 0)
            assert bool(z) == (i <= j+1)
            ints = primitive(t[0]+t[1])
            row[j] = ints[:len(t[0])], ints[len(t[0]):]
        assert all(rt.disjoint(a, b) for a, b in combinations([h, *row.values()], 2))
        labels.extend(row.values())
        for j, t in row.items():
            if pl.degree(t) == 5:
                high[i, j] = (t, [h]+[a for k, a in row.items() if k != j])
    assert len(set(labels)) == 30
    return high


def independent(columns, n):
    assert all(len(q) <= n for q in columns)
    assert len(Basis([dict(enumerate(q)) for q in columns])) == n


def packet(f, cols, pivot):
    # Clear the common denominator for y=-a/b. Normalize the other four
    # columns into polynomials of degree <=3 using the top coefficient pairing.
    a, b = f
    n = rt.norm(f)
    assert len(n) == 6 and len(b) == 2
    reps = [reduce_poly(pl.plus(pl.prod(c, b), pl.prod(d, a), -1), n) for c, d in cols]
    independent(reps, 5)
    gram = []
    for r in reps:
        prod = [reduce_poly((0,)*i+r, n) for i in range(5)]
        gram.append([q[4] if len(q) == 5 else 0 for q in prod])
    u = tuple(row[pivot] for row in td.inverse(gram))
    hs = [reduce_poly(pl.prod(u, col), n) for col in reps]
    assert [q[4] if len(q) > 4 else 0 for q in hs] == [int(i == pivot) for i in range(5)]
    polynomials = [primitive(q) for q in hs]
    independent([p for i, p in enumerate(polynomials) if i != pivot], 4)
    for p in polynomials:
        assert p[-1] % rt.P and rt.coprime(p, n) and rt.coprime(p, pl.pd.CURVE)
        assert rt.coprime(p, tuple(i*t for i, t in enumerate(p) if i))
    for p, q in combinations(polynomials, 2):
        if not rt.coprime(p, q):
            # Reject only after confirming a common factor over Q.
            while q:
                p, q = q, reduce_poly(p, q)
            assert len(p) > 1
            return None
    g = polynomials[pivot]
    assert len(g) == 5 and rt.coprime(g, b)
    # A two-function interpolation into L4 would imply A divisible by B.
    assert reduce_poly(a, b)
    return g


def subdivision(root):
    """Replay the whole flag subdivision, with every exterior face retained."""
    engine = load_engine(root)
    h = ((4, 1, 3, 1), (2, 1))
    rand = Random(781)
    old = [tuple(rand.randint(1, 30) for _ in N) for i in N]
    original = tuple(1 << i for i in N)

    @cache
    def minor(s):
        # Descending rows of the degree filtration.
        if not s:
            return 1
        return sum((-1)**(len(s)-1+j)*old[i][6-len(s)]*minor(rt.omit(s, i))
                   for j, i in enumerate(s))

    assert minor(N)
    lines = {}
    for mask in range(1, 64):
        s = tuple(i for i in N if (1 << i) & mask)
        v = tuple(sum((-1)**j*minor(rt.omit(s, i))*old[i][r]
                      for j, i in enumerate(s)) for r in N)
        q = primitive(pl.trim(v))
        assert len(q) == 7-len(s) and rt.coprime(q, rt.norm(h))
        lines[mask] = q
    assert len(set(lines.values())) == 63

    def trace(v):
        b = residue((v, ()), h)[1]
        return b[2] if len(b) == 3 else 0

    @cache
    def pairing(i, j):
        return trace(pl.prod(lines[i], lines[j]))

    def dual(word):
        mat = [[pairing(i, j) for j in word] for i in word]
        for row in td.inverse(mat):
            u = linear(primitive(row), [(lines[j], ()) for j in word])
            d = primitive(u[0])
            assert rt.coprime(d, rt.norm(h))
            yield d

    @cache
    def lift(u, i):
        p = pl.prod(u, lines[i])
        t = residue((p, ()), h)
        assert pl.degree(t) <= 5
        assert trace((0,)+p) == (t[1][1] if len(t[1]) == 2 else 0)
        q = primitive(t[0]+t[1])
        return q[:len(t[0])], q[len(t[0]):]

    def admissible(u, face):
        v = [h]+[lift(u, i) for i in face]
        assert all(rt.disjoint(a, b) for a, b in combinations(v, 2))

    def boundary(word):
        d = {}
        for j, k in enumerate(word):
            face = rt.omit(word, k)
            d[tuple(sorted(face))] = (-1)**j*rt.parity(face)
        return d

    def homotopy(face):
        if len(face) > 1:
            yield (sum(face),)+face, 1
            for j, k in enumerate(face):
                for rest, a in homotopy(rt.omit(face, k)):
                    yield (sum(face),)+rest, -(-1)**j*a

    # Compare scalings before the projective quotient. Two incident
    # hyperplanes may disagree only on a dependent face.
    multipliers = {}
    dependent = set()

    def register(u, face):
        key = tuple(sorted(face))
        if multipliers.setdefault(key, u) != u:
            if key not in dependent:
                assert len(Basis([dict(enumerate(lines[i])) for i in key])) < 5
                dependent.add(key)

    columns, coeffs = [], {}

    def add(word, sign):
        assert len(word) == len(set(word)) == 6
        coeffs[len(columns)] = sign
        columns.append(boundary(word))

    for p in permutations(original):
        word = tuple(sum(p[j:]) for j in N)
        add(word, rt.parity(p))
        for i, u in enumerate(dual(word)):
            face = rt.omit(word, word[i])
            register(u, face)
            admissible(u, face)
            for j in N:
                if i != j:
                    assert (pl.degree(lift(u, word[j])) == 5) == (i <= j+1)
    assert len(columns) == 720
    for i, u in enumerate(dual(original)):
        face = rt.omit(original, original[i])
        register(u, face)
        admissible(u, face)
        assert all(pl.degree(lift(u, j)) == 5 for j in face)
        for word, a in homotopy(face):
            add(word, (-1)**i*a)
            admissible(u, word)
            for j in word:
                register(u, rt.omit(word, j))
    assert len(columns) == 1236
    target = boundary(original)
    assert apply(columns, coeffs) == target
    assert apply(columns, {**coeffs, 720: -coeffs[720]}) != target
    next_map = {key: boundary(key) for key in multipliers}
    report = engine.coverage(target, columns, next_map)
    assert report['wanted'] == report['covered'] == 1
    assert (report['rank_A'], report['rank_out'], report['outside']) == (1236, 1235, 3705)
    assert len(dependent) == 255
    assert engine.coverage(target, columns[:720], next_map)['covered'] == 0
    return report, len(dependent)


def lift_controls():
    """Test the Weierstrass lift at both parities, including characteristic two."""
    def sample(p, r, tiny=False):
        def mod(a):
            return pl.trim(i % p for i in a)

        def div(a, b):
            a, b = mod(a), mod(b)
            q = ()
            while a and len(a) >= len(b):
                term = (0,)*(len(a)-len(b))+(a[-1]*pow(b[-1], -1, p) % p,)
                q = pl.plus(q, term)
                a = mod(pl.plus(a, pl.prod(term, b), -1))
            return q, a

        def inverse(a, b):
            d, e = (1,), ()
            while b:
                q, f = div(a, b)
                d, e = e, mod(pl.plus(d, pl.prod(q, e), -1))
                a, b = b, f
            if len(a) != 1:
                return ()
            return mod(x*pow(a[0], -1, p) for x in d)

        def norm(a, b):
            return mod(pl.plus(pl.prod(a, a), pl.prod(b, pl.plus(
                pl.prod(a, ell), pl.prod(b, cubic))), -1))

        def good(n, d):
            return (len(n) == d+1 and inverse(branch, n)
                    and inverse(mod(i*x for i, x in enumerate(n) if i), n))

        rand = Random(200*p+r)
        ell = (1,) if p == 2 else ()
        cubic = (1, 1, 0, 1) if p in (2, 3) else (17, 0, 0, 1)
        if tiny:
            assert (p, r) == (2, 6)
            cubic = (1, 0, 0, 1)
        branch = mod(pl.plus(pl.prod(ell, ell), cubic, 4))
        for idx in range(16 if tiny else 5000):
            if tiny:
                a = tuple((idx >> j) & 1 for j in range(3))+(1,)
                b = (idx >> 3, 1)
            else:
                a = tuple(rand.randrange(p) for _ in range(r//2))+(1,)
                b = tuple(rand.randrange(p) for _ in range((r-3)//2))+(1,)
            d = inverse(a, b)
            if len(d) != len(b)-1 or not good(norm(a, b), r):
                continue
            def lift_poly(i):
                t = (0,)*i+(1,)
                c = div(pl.prod(d, t), b)[1]
                q, rem = div(pl.plus(t, pl.prod(a, c), -1), b)
                assert not rem
                return q, mod(-x for x in c)
            u = lift_poly(0)
            if not good(norm(*u), r-2):
                continue
            # Disjoint points suffice. Opposite sheets can share x.
            assert mod(pl.plus(pl.prod(b, u[0]), pl.prod(d, a))) == (1,)
            assert not mod(pl.plus(pl.prod(b, u[1]), pl.prod(d, b)))
            for i in (0, 1):
                v = lift_poly(i+1)
                shift = tuple(mod(pl.plus(t, (0,)+s, -1)) for t, s in zip(v, u))
                c = shift[1][-1] if shift[1] else 0
                assert i or c
                assert shift == tuple(mod(c*x for x in f) for f in (a, b))
                u = v
            return True
        return False

    assert not sample(2, 6, tiny=True)
    return sum(sample(p, r) for p in (2, 3, 101) for r in range(6, 13))


def triangular_deletion(root):
    """Project all faces of a special elliptic deletion with a common multiplier."""
    engine = load_engine(root)
    nodes = (-2, -1, 2, 8, 43)
    ys = (3, -4, -5, 23, 282)
    f = ((47, 15, -8), (7, 1))
    for x, y in zip(nodes, ys):
        assert y*y == x**3+17 and 47+15*x-8*x*x+(7+x)*y == 0
    assert len(rt.norm(f)) == 6
    cols = [tuple(1+int(i == j) for j in range(5)) for i in range(-1, 4)]
    cols.append(tuple(a+b for a, b in zip(cols[1], cols[2])))
    inverse = td.inverse([[x**i for i in range(5)] for x in nodes])
    faces = [rt.omit(N, i) for i in N]
    ranks = [engine.rank([dict(enumerate(cols[i])) for i in face]) for face in faces]
    assert ranks == [4, 5, 5, 4, 4, 5]

    def project(seed, indices):
        rand = Random(seed)
        u = [rand.randint(1, 1000) for _ in nodes]
        reps = [tuple(td.dot(a, [x*y for x, y in zip(u, v)]) for a in inverse)
                for v in cols]

        @cache
        def minor(s):
            if not s:
                return 1
            return sum((-1)**(len(s)-1+j)*reps[i][5-len(s)]*minor(rt.omit(s, i))
                       for j, i in enumerate(s))

        @cache
        def poly(s):
            p = primitive(pl.trim(sum((-1)**j*minor(rt.omit(s, i))*reps[i][r]
                                      for j, i in enumerate(s)) for r in range(5)))
            assert len(p) == 6-len(s) and p[-1] % rt.P
            if len(p) > 1:
                assert all(rt.coprime(p, q) for q in (
                    rt.norm(f), f[1], pl.pd.CURVE, tuple(i*t for i, t in enumerate(p) if i)))
            return p

        result = []
        for i in indices:
            images = {}
            for perm in permutations(faces[i]):
                word = tuple(poly(tuple(sorted(perm[j:]))) for j in range(5))
                assert all(rt.coprime(a, b) for a, b in combinations(word, 2))
                assert word not in images
                images[word] = (-1)**i*rt.parity(perm)
            assert len(images) == 120
            result.append(images)
        return result

    projected = project(782, (1, 2, 5))
    rows = set().union(*projected)
    assert len(rows) == 180 and len({w[-1] for w in rows}) == 6
    assert not apply(projected, {i: 1 for i in range(3)})
    assert engine.rank(projected) == 2
    altered = projected[:2]+project(783, (5,))
    assert engine.rank(altered) == 3
    unmatched = apply(altered, {i: 1 for i in range(3)})
    assert len(unmatched) == 240
    return ranks, len(rows), len(unmatched)


def check(root=None):
    engine = load_engine(root) if root else None
    h = ((4, 1, 3, 1), (2, 1))
    top = krylov(h, 719)
    assert len(top) == 20
    # Each parent has five choices of pivot. In the formal list a
    # transfer has one parent, one complete-fibre row, and four
    # lower rows, each deficient by the fibre count.
    transfers, packets, target, bad = [], set(), {}, []
    choices, first, last = [], {}, {}
    for (i, j), (f, cols) in top.items():
        parent = (0, i, j)
        target[parent] = (-1)**(i+j-int(j > i))
        options = []
        for pivot in range(5):
            g = packet(f, cols, pivot)
            if g is None:
                bad.append((i, j, pivot))
                continue
            options.append(len(transfers))
            packets.add(g)
            transfers.append({parent: 1, (1, *g): -(-1)**pivot})
        assert options
        first[options[0]] = last[options[-1]] = target[parent]
        choices.extend({k: 1, options[0]: -1} for k in options[1:])
    assert bad == [(2, 1, j) for j in (0, 2, 3, 4)] + [
        (3, 2, 0), (3, 2, 3), (3, 2, 4), (4, 3, 0)]
    assert len(packets) == 92
    # Differences between admissible choices span 72 comparison
    # directions and leave a single output for each parent.
    diffs = [apply(transfers, w) for w in choices]
    assert all(all(k[0] == 1 for k in c) for c in diffs)
    def ends(choice):
        z = apply(transfers, choice)
        assert {k: a for k, a in z.items() if not k[0]} == target
        return {k: a for k, a in z.items() if k[0]}
    diff = dict(ends(first))
    for k, a in ends(last).items():
        diff[k] = diff.get(k, 0)-a
    diff = {k: a for k, a in diff.items() if a}
    assert len(diff) == 38
    assert len(Basis(diffs)) == 72
    if engine:
        assert engine.rank(transfers) == 92 and engine.rank(diffs) == 72
        v = engine._solve(diffs, diff)
        assert v is not None and apply(diffs, v) == diff
        assert engine._solve(transfers, target) is None
    return len(top), len(packets), len(diffs), len(diff)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    if args.full and not args.engine:
        parser.error('--full requires --engine')
    print('Krylov outputs, quartics, comparison rank, comparison terms',
          check(args.engine))
    if args.full:
        controls = lift_controls()
        assert controls == 21
        print('Weierstrass lift controls', controls)
        print('special deletion ranks, triangular rows, unmatched if changed',
              triangular_deletion(args.engine))
        print('full comparison and faces with different scalings', subdivision(args.engine))
