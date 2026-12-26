"""Direct reduction on complete triples. See FIBRE-ENERGY.md.

    .venv/bin/python -B roadmap/elliptic_energy.py
    .venv/bin/python -B roadmap/elliptic_energy.py --engine

The replay uses integer arithmetic on entire cones, not sampling. The
optional native calculation checks the ranks on every nonempty box.
"""
import argparse
from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat

import encabulator
from elliptic_marked import ZERO, coordinates, orbit
from elliptic_switch import Label

AXES = tuple(Label(int(i == j) for j in range(6)) for i in range(6))
PAIRS = tuple(combinations(range(6), 2))


def chamber(v):
    """Three times the centered grades of the six starting entries."""
    h, e, a, b, c, f = v
    d = h+a
    p, q = d+2*e, a+2*b
    return (p-3*e-3*d, p-3*e, q-3*a-3*b, q-3*b,
            2*(3*f+p+q)+3*c, -3*f-p-q-3*c)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def centered(q, slots=None):
    """Give integer linear forms on the six rays of the cone."""
    total = sum(q[0], ZERO)

    def form(x):
        coeff = x+x+x-total
        vals = [dot(coeff, chamber(v)) for v in AXES]
        assert all(t % 3 == 0 for t in vals)
        return tuple(t//3 for t in vals)

    if slots is not None:
        return tuple(map(form, slots))
    return tuple(tuple(map(form, row)) for row in q)


def widths(q):
    result = []
    for row in centered(q):
        # The same two positions must work on every ray.
        hi, lo = max(row), min(row)
        assert all(a <= b <= c for v in row for a, b, c in zip(lo, v, hi))
        assert all((c-a) % 3 == 0 for a, c in zip(lo, hi))
        result.append(tuple((c-a)//3 for a, c in zip(lo, hi)))
    return result


def energies(rows, x, u):
    """Actual six mixed and three remaining margins before rounding.

    u = 3t - m. Mixed margins are scaled by 18, others by 36.
    """
    assert sum(x) % 3 == 0
    s = sum(x)//3
    F = [dot(r, r) for r in rows]
    G = [v+6*s*(s-y) for v, y in zip(F, x)]
    assert sum(F) == sum(G)
    a = [2*v-3*u*u for v in F]
    b = [2*v-3*(u+s)**2 for v in G]
    other = []
    for i in range(3):
        j, k = i-1, i-2
        other.append(4*(F[j]+F[k])+8*x[j]*x[k]+24*s*x[i]-54*s*s
                     +(8*x[i]-12*s)*u-4*u*u)
    return a, b, other


def margins(rows, slots, side, v):
    X = [dot(t, v) for t in slots]
    Y = [[dot(t, v) for t in row] for row in rows]
    u = -side*(sum(X)//3)
    a, b, h = energies(Y, X, u)
    f = (a, b)[1-side]
    # The chosen end is automatic. At the other end the linear
    # coefficient of the nearest-integer rounding is -6 times u or u+s.
    linear = [-6*(u+(1-side)*(sum(X)//3))]*3
    linear.extend(8*x-4*sum(X)-8*u for x in X)
    return f+h, linear


def polynomials(q, x, side):
    rows, slots = centered(q), centered(q, x)
    axis = [margins(rows, slots, side, v) for v in AXES]
    diag = [a for a, _ in axis]
    cross = []
    for i, j in PAIRS:
        together, _ = margins(rows, slots, side, AXES[i]+AXES[j])
        cross.append([t-a-b for t, a, b in zip(together, diag[i], diag[j])])
    if min(map(min, diag+cross)) < 0:
        return None
    return tuple(zip(*(diag+cross))), tuple(zip(*(b for _, b in axis)))


def valid(poly, box, products, free):
    quad, linear = poly
    for i, (p, l) in enumerate(zip(quad, linear)):
        if dot(p, products) <= abs(dot(l, box))+(12 if i < 3 else 40):
            return False
        for j in free:
            derivative = 2*p[j]*box[j]
            if derivative < abs(l[j]):
                derivative += sum(p[6+a]*box[y if x == j else x]
                                  for a, (x, y) in enumerate(PAIRS) if j in (x, y))
                if derivative < abs(l[j]):
                    return False
    return True


def boxes():
    for box in product(range(3), repeat=6):
        if 2 not in (box[0], box[1], box[3]) and (box[0]+2*box[1]-2*box[3]) % 3:
            continue
        yield box


def connected(active, candidates, box):
    parent = {i: i for i in active}
    products = tuple(v*v for v in box)+tuple(box[x]*box[y] for x, y in PAIRS)
    free = [j for j, v in enumerate(box) if v == 2]
    selected = []
    for j, (a, b), options in candidates:
        if a not in parent or b not in parent or parent[a] == parent[b]:
            continue
        if not any(valid(p, box, products, free) for p in options):
            continue
        start, end = parent[a], parent[b]
        parent = {u: start if v == end else v for u, v in parent.items()}
        selected.append(j)
        if len(selected) == len(active)-1:
            break
    assert len(selected) == max(0, len(active)-1), ("disconnected", box)
    return selected


def independence(engine=False):
    basis, index, matrix = coordinates(orbit())
    assert len(basis) == 40 and fmpz_mat(matrix).rank() == 39
    if engine:
        assert encabulator.rank(matrix, 540)["rank"] == 39
    endpoints = []
    for col in zip(*matrix):
        ends = tuple(i for i, v in enumerate(col) if v)
        assert len(ends) == 2 and sum(map(abs, col)) == 2
        endpoints.append(ends)
    forms = [widths(q) for q in basis]
    edges = {}
    for (q, x), (column, _) in index.items():
        edges.setdefault(column, (q, x))
    choices = []
    for j, (q, x) in sorted(edges.items()):
        ok = [p for side in range(2) if (p := polynomials(q, x, side)) is not None]
        if ok:
            choices.append((j, endpoints[j], ok))
    counts = Counter()
    for box in boxes():
        active = [i for i, rows in enumerate(forms)
                  if all(dot(w, box) > 1 for w in rows)]
        tree = connected(active, choices, box)
        counts[len(active)] += 1
        if engine and tree:
            d = [[matrix[i][j] for j in tree] for i in active]
            assert encabulator.rank(d, len(tree))["rank"] == len(active)-1
    print("candidate edges", len(choices), "choices", sum(len(t) for _, _, t in choices))
    print("regular vertices and box counts", sorted(counts.items()))
    return counts


def anchors(engine=False):
    """Select just the switches that fix both extreme entries."""
    basis, index, matrix = coordinates(orbit())
    v = (0, 0, -1, -1, 1, 1)
    ideal = sorted([[-2, 1, 1], [-1, -1, 2], [0, 0, 0]])
    chosen = set()
    for (q, x), (column, _) in index.items():
        m = dot(sum(q[0], ZERO), v)
        assert m % 3 == 0
        rows = [sorted(dot(z, v)-m//3 for z in row) for row in q]
        assert sorted(rows) == ideal
        if sorted(dot(z, v)-m//3 for z in x) == [-1, 0, 1]:
            chosen.add(column)
    d = [[row[j] for j in sorted(chosen)] for row in matrix]
    assert len(basis) == 40 and len(chosen) == 240
    assert fmpz_mat(d).rank() == 39
    if engine:
        assert encabulator.rank(d, len(chosen))["rank"] == 39
    print("extreme points fixed: 240 columns, rank 39")
    return d


def split(total):
    return total//2, total-total//2


def energy(rows):
    assert len(set(map(sum, rows))) == 1
    return sum(dot(r, r) for r in rows)-sum(rows[0])**2


def replay(q, x, t):
    """Rebuild each completed triple from the five pair sums."""
    m = sum(q[0])
    S = sum(x)-m
    n = m-S
    pairs = [list(r) for r in q]
    for r, a in zip(pairs, x):
        r.remove(a)
    pairs.extend([split(m-t), split(n-t)])
    M = m+n-t
    assert sum(map(sum, pairs)) == 2*M
    a, b, h = energies([[3*z-m for z in r] for r in q], [3*z-m for z in x], 3*t-m)
    old = energy(q)
    for i, j in combinations(range(5), 2):
        actual = []
        for end in (i, j):
            param = M-sum(pairs[end])
            rows = [list(r)+[param-sum(r)] for k, r in enumerate(pairs) if k not in (i, j)]
            actual.append(old-energy(rows))
        assert actual[0] == actual[1]
        if i == 3:
            assert actual[0] == 0
        elif j == 4:
            assert 18*actual[0] == a[i]-9*((m-t) % 2)
        elif j == 3:
            assert 18*actual[0] == b[i]-9*((n-t) % 2)
        else:
            assert 36*actual[0] == h[3-i-j]-18*((m-t) % 2+(n-t) % 2)
    return old


def ties():
    """Check all three partitions, a sign error and the actual opposite ends."""
    # Columns xy, xz, xv, yz, yv, zv in (6).
    r = [(0, 1, -1, -1, 1, 0), (1, 0, -1, 1, 0, 1), (1, -1, 0, 0, 1, -1)]
    assert [b+c-a for a, b, c in zip(*r)] == [2, -2, 0, 2, 0, 0]
    assert [b+c+a for a, b, c in zip(*r)] != [2, -2, 0, 2, 0, 0]
    for m in (0, 1):
        for A, B, a, b in [((10, -6, m-4), (-3, 5, m-2), 10, -3),
                           ((10, -6, m-4), (m, 4, -4), 10, m),
                           ((10, -6, m-4), (0, 0, m), 10, 0)]:
            q = [(0, 0, m), A, B]
            replay(q, (0, a, b), 0)
            rows = [[3*z-m for z in row] for row in q]
            first, second, last = energies(rows, [-m, 3*a-m, 3*b-m], -m)
            d = []
            for row, mark in zip((A, B), (a, b)):
                pair = list(row)
                pair.remove(mark)
                d.append((pair[0]-pair[1])**2)
            P = (a+b) % 2
            X = 2*a*(m-b)+b*b-m-P+d[0]
            Y = 2*b*(m-a)+a*a-m-P+d[1]
            Z = (a+b)**2-P
            H = -2*a*b+2*m*(a+b)-2*m+sum(d)-P
            assert min(X, Y, Z, H) > 0
            assert second == [9*(v+P) for v in (Z, X, Y)]
            assert last == [18*(v+m+P) for v in (H, Y, X)]
            for i, v in enumerate(first):
                if v == 9*m:
                    # Replacing a minimum at the first pencil ties.
                    marks = [0, a, b]
                    assert marks[i] == 0
                    moved = []
                    for row, mark in zip(q, marks):
                        pair = list(row)
                        pair.remove(mark)
                        moved.append(sorted(pair+[mark+m-a-b]))
                    assert moved[i] == sorted([0, m, m-a-b])
                    assert all(row[-1]-row[0] > 1 for row in moved)
                else:
                    assert v > 9*m


def examples():
    total = 0
    for m in (-1, 0, 1):
        for d in (1, 5, 4100):
            q = [(0, 0, m), (-d, -d, m+2*d), (d, d+1, m-2*d-1)]
            for x in product(*q):
                for t in (-d, 0, 1):
                    replay(q, x, t)
                    total += 1
    ties()
    # In the ideal anchor case the other seven terms have energies
    # 6 or 2 in units of D^2. Use 11 as a loose upper bound.
    q = [(0, 0, 0), (-2, -2, 4), (2, 2, -4)]
    assert replay(q, (0, -2, 2), 0) == 48
    m = energies([[3*z for z in row] for row in q], [0, -6, 6], 0)
    assert m == ([0, 432, 432], [0, 432, 432], [1440, 864, 864])
    assert 10**10*12+100 < 2*10**11
    assert 332**2 > 11*100**2 and 346**2 < 12*100**2
    assert (346-332)*10**5 > 100*3*2000
    assert (346*10**3)**2 < 12*10**10-100
    print("direct energy replays", total)
    return total


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    args = parser.parse_args()
    independence(args.engine)
    anchors(args.engine)
    examples()
