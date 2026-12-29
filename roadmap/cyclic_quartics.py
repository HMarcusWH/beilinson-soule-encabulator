"""Cyclic quartic generation. Run from the repository root:

python3 -IB roadmap/cyclic_quartics.py [--full] [--engine /path/to/RE2]

Rebuild the transfer patterns and verify the matrices and all the rank
lower bounds of CYCLIC-QUARTICS.md. Quick mode stops after degree nine.
"""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import isqrt
from operator import mul
from pathlib import Path
from random import Random
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

CF = runpy.run_path(str(Path(__file__).with_name("cyclic_frames.py")))
P = 1009
assert all(P % k for k in range(2, isqrt(P) + 1))
Z = next(x for x in range(2, P) if (x*x+x+1) % P == 0)


def patterns(engine):
    """Both assignments of the complementary frames. All nine choices each."""
    frames, rules = CF["frames_and_transfers"](list(CF["lift_ranks"](engine)))
    assert CF["local_tests"](frames, rules) == (34, 240)
    for (i, j), entries in rules.items():
        required = set()
        for k, l in permutations(sorted(set(range(4)) - {i, j})):
            for a, b in product(combinations(frames[k], 2), combinations(frames[l], 2)):
                required.add(tuple(sorted(Counter(frames[i] + frames[j] + a + 3*b).items())))
        assert required == entries and len(required) == 18


def inverse(g):
    v = eye = CF["perm"](range(len(g)))
    for _ in range(576):
        t = CF["mul"](g, v)
        if t == eye:
            return v
        v = t
    raise AssertionError("inverse missing")


def coefficients():
    """Four integral choices. Verify identities on the entire four-slot group."""
    group = CF["orbit4"]()
    labels = sorted({CF["canonical"](g)[0] for g in group})
    rows = [
        (0, 0, 0, -1), (0, 0, -1, 0), (0, 0, -1, 1), (-1, 1, 1, -1),
        (-1, 1, 1, 0), (-1, 0, 1, 0), (-1, 0, 1, -1), (0, -1, -1, 0),
        (0, -1, -1, 1), (0, -1, 0, 0), (1, 0, -1, 1), (-1, 0, 0, 0),
        (0, 1, 1, -1), (1, -1, -1, 0), (-1, 1, 2, -1), (0, 1, 1, 0),
        (1, 0, -1, 0), (1, -1, -1, 1), (1, -1, -2, 1), (1, 0, 0, 0),
        (0, 1, 0, 0), (0, 0, 1, -1), (0, 0, 1, 0), (0, 0, 0, 1),
    ]
    assert len(labels) == len(rows)
    c = {}
    for g in group:
        label, s = CF["canonical"](g)
        c[g] = tuple(s*x for x in rows[labels.index(label)])
    for g in group:
        assert c[CF["negate"](g)] == tuple(-v for v in c[g])
        a = CF["mul"](g, CF["A"])
        b = CF["mul"](a, CF["A"])
        assert all(sum(t) == 0 for t in zip(c[g], c[a], c[b], strict=True))
        for p in [(1, 0, 2, 3), (1, 2, 3, 0)]:
            assert c[CF["mul"](g, CF["perm"](p))] == tuple(-v for v in c[g])
    return c


def operators():
    """Signed G average and the four lifted deletions, up to scalar factors."""
    group, _ = CF["three"]()
    reps = {}
    for g, s in group.items():
        # tau*(a+b*z)/3 = ((a+b)+(2*b-a)*z)/3 gives an integral label.
        assert all((a+b) % 3 == (2*b-a) % 3 == 0 for row in g for a, b in row)
        key = tuple(sorted(map(CF["form"], CF["columns"](g))))
        reps[key] = (g, s)
    assert len(reps) == 4
    for g, s in reps.values():
        u = inverse(g)
        for p in permutations(range(3)):
            yield tuple(u[i] + (CF["O"],) for i in p), (s*CF["sign"](p), 0, 0, 0, 0)
    # Omit the negative partner. Odd degree and odd coefficients double each term.
    for g, c in coefficients().items():
        if g < CF["negate"](g):
            yield inverse(g)[:3], (0,) + c


@cache
def triples(n):
    return [(x, y, n-x-y) for x in range(n+1) for y in range(n+1-x)]


@cache
def monomials(weight, sub):
    """Record powers of x,y and degrees in each of the three slots."""
    i, j, k = weight
    a, b, c = i-j-sub, j-k-sub, k+sub
    by_phase = {}
    for x, y in product(triples(a), triples(b)):
        powers = tuple(zip(x, y, strict=True))
        degree = tuple(t+b-u+c for t, u in powers)
        by_phase.setdefault(tuple(v % 3 for v in degree), []).append((powers, degree))
    return by_phase


def generators(la, mu, s=0, t=0):
    """One representative for each nonzero signed orbit before the two relations."""
    alternating = (la[1] + mu[1]) % 2 == 0
    lhs = monomials(la, s)
    for phase, group in monomials(mu, t).items():
        for (x, a), (y, b) in product(lhs.get(phase, ()), group):
            if all(i+j for i, j in zip(a, b, strict=True)):
                row = tuple(v+w for v, w in zip(x, y, strict=True))
                if (row[0] < row[1] < row[2] if alternating else row[0] <= row[1] <= row[2]):
                    yield row


def dimension(la, mu):
    return sum((-1)**(s+t) * sum(1 for _ in generators(la, mu, s, t))
               for s, t in product(range(2), repeat=2))


def sectors(d):
    # Simultaneous conjugation exchanges the two weights.
    for i in range(d//2 + 1, d+1):
        if (2*i-d) % 3:
            continue
        for a, b in product(triples(i), triples(d-i)):
            if a[0] >= a[1] >= a[2] and b[0] >= b[1] >= b[2]:
                yield a, b


def reduce_matrix(g, root):
    return [[(a+b*root)*pow(3, -1, P) % P for a, b in row] for row in g]


def coordinates(g, columns):
    x, u, v = [[sum(map(mul, row, col)) % P for row in g] for col in columns]
    y = [(x[i-2]*u[i-1] - x[i-1]*u[i-2]) % P for i in range(3)]
    return (*x, *y, sum(map(mul, y, v)) % P)


def evaluations(n, degree):
    """The points only select minors. No inference from polynomial identity testing."""
    rng = Random(107114)
    ops, weights = zip(*operators(), strict=True)
    assert len(ops) == 24 + 288
    both = [(reduce_matrix(g, Z), reduce_matrix(g, Z*Z)) for g in ops]
    samples = []
    for _ in range(n):
        a, b = [[[rng.randrange(P) for _ in range(4)] for _ in range(3)] for _ in range(2)]
        samples.extend(coordinates(g, a) + coordinates(h, b) for g, h in both)
    powers = []
    for col in zip(*samples, strict=True):
        seq = [[1]*len(col)]
        for _ in range(degree):
            seq.append([x*y % P for x, y in zip(seq[-1], col, strict=True)])
        powers.append(seq)
    nonzero = [[(i, v) for i, v in enumerate(w) if v] for w in zip(*weights, strict=True)]
    return powers, nonzero, len(weights)


def rank(rows):
    pivots = {}
    for row in rows:
        for i, v in enumerate(row):
            if not v:
                continue
            if i not in pivots:
                h = pow(v, -1, P)
                pivots[i] = [h*x % P for x in row[i:]]
                break
            for j, x in enumerate(pivots[i], i):
                row[j] = (row[j] - v*x) % P
    return len(pivots)


def lower_bounds(la, mu, count, data):
    powers, weights, stride = data
    g_rows, t_rows = [], []
    for row in generators(la, mu):
        # powers index x+, y+, determinant+, x-, y-, determinant-
        indices = [(6, la[2]), (13, mu[2])]
        for slot, terms in enumerate(row):
            indices.extend((base + slot, power) for base, power in
                           zip((0, 3, 7, 10), terms, strict=True))
        factors = [powers[i][e] for i, e in indices if e]
        v = factors[0][:count*stride]
        for factor in factors[1:]:
            v = [x*y % P for x, y in zip(v, factor)]
        g_row, t_row = [], []
        for offset in range(0, count*stride, stride):
            a, *b = [sum(v[offset+i]*c for i, c in w) % P for w in weights]
            g_row.append(a)
            t_row.extend(b)
        g_rows.append(g_row)
        t_rows.append(t_row)
    return rank(g_rows), rank(t_rows)


def check(full=False, engine=None):
    patterns(engine)
    limit = 19 if full else 9
    cases = [(d, a, b, dimension(a, b)) for d in range(1, limit+1, 2) for a, b in sectors(d)]
    cap = max(n for _, _, _, n in cases)
    data = evaluations(cap+3, limit)
    totals = {}
    for d, a, b, n in cases:
        assert n >= 0
        if not n:
            continue
        r, s = lower_bounds(a, b, n//3+4, data)
        if r+s < n:
            r, s = lower_bounds(a, b, n+3, data)
        assert r+s == n, (d, a, b, n, r, s)
        prev = totals.get(d, (0, 0, 0, 0))
        totals[d] = tuple(i+j for i, j in zip(prev, (1, n, r, s), strict=True))
    return totals


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--engine", type=Path)
    args = ap.parse_args()
    print(check(args.full, CF["SF"]["engine"](args.engine) if args.engine else None))
