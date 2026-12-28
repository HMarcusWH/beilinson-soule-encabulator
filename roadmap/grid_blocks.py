"""Exact order-six block splitting and overlapping elliptic grids.

    python3 -IB roadmap/grid_blocks.py --engine ../Riemann-Encabulator-2

Use actual Pluecker coordinates on y^2=x^3+17. Compute all changes of
pivot and column operations before taking projective labels. Only open
conditions are tested by reduction. See GRID-BLOCKS.md.
"""
import argparse
from collections import Counter
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import strict_grids as sg
from strict_grids import N, PIVOT, apply, dl, load_engine, norm, parity, pl, rt, scale

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def grid(x):
    return {i: sg.divide(sg.divide(a)) for i, a in sg.minors(x).items()}


def label_test(m):
    labels = {i: norm(a) for i, a in m.items()}
    assert len(set(labels.values())) == 20
    # The pivot is even in y and has two points above each of three roots.
    f = norm(PIVOT)
    for t in labels.values():
        if t != f:
            rt.norm(t)
    for i, j in combinations(labels, 2):
        if len(set(i) & set(j)) == 2:
            a, b = labels[i], labels[j]
            if f in (a, b):
                assert rt.coprime(rt.norm(b if a == f else a), PIVOT[0])
            else:
                assert rt.disjoint(a, b)
    return labels


def top(m):
    return {i: norm(a) for i, a in m.items() if pl.degree(a) == 6}


def leading(a):
    assert pl.degree(a) <= 6
    return a[0][3] if len(a[0]) == 4 else 0


def exchange(i, old, new):
    seq = tuple(new if j == old else j for j in i)
    return tuple(sorted(seq)), parity(seq)


def shear(m, pivot, row, col):
    # Subtract the leading replacement coefficient times the pivot slot.
    # This acts on every Pluecker coordinate using col and not row.
    idx, sign = exchange(pivot, row, col)
    a, b = leading(m[pivot]), sign*leading(m[idx])
    d = gcd(a, b)
    a, b = a//d, b//d
    assert a and b
    out = dict(m)
    for i, t in m.items():
        if col not in i:
            continue
        out[i] = scale(t, a)
        if row not in i:
            j, s = exchange(i, col, row)
            out[i] = pl.combine(out[i], m[j], -s*b)
    assert leading(out[idx]) == 0
    return out


def masks(t):
    for i in range(len(t)+1):
        for subset in combinations(t, i):
            yield set(subset)


def lower_blocks(m):
    # Use the least label separately in *each* subset. A mask keeps all
    # basis exchanges supported inside the indicated row and column sets.
    high = top(m)
    seen = set()
    for pivot, f in high.items():
        pairs = [(r, c) for r in pivot for c in N if c not in pivot
                 and exchange(pivot, r, c)[0] in high]
        for rows, cols in product(masks(pivot), masks([c for c in N if c not in pivot])):
            basis = set(pivot)
            keep = frozenset(t for i, t in high.items()
                             if basis-set(i) <= rows and set(i)-basis <= cols)
            if len(keep) == len(high) or min(keep) != f or keep in seen:
                continue
            seen.add(keep)
            u = m
            for r, c in pairs:
                if r not in rows or c not in cols:
                    u = shear(u, pivot, r, c)
            assert frozenset(top(u).values()) == keep
            yield u


def corrected(m, sign, depth=0):
    # Triangular inverse. Do not combine paths until after pivot changes.
    yield m, sign, depth
    for u in lower_blocks(m):
        yield from corrected(u, -sign, depth+1)


def family(a, b, core):
    p, q = len(core), len(core[0]) if core else 0
    free = tuple(range(p, 6-q))
    for rows in combinations(free, 3-p):
        cols = tuple(i for i in free if i not in rows)
        x = []
        for i in (*range(p), *rows):
            line = []
            for j in (*range(6-q, 6), *cols):
                z = sg.entry(a[i], b[j])
                if i < p and j >= 6-q:
                    z = pl.combine(z, PIVOT, core[i][j+q-6])
                line.append(z)
            x.append(line)
        yield grid(x), parity(rows+cols)


def triangle(a, b):
    # Three lines in the orthogonal complement of the first four rows.
    v = b[4:]+[[x+2*y for x, y in zip(*b[4:])]]
    for i in range(4):
        for j in range(3):
            cols = [b[i]]+[w for k, w in enumerate(v) if k != j]
            yield grid([[sg.entry(u, w) for w in cols]
                        for r, u in enumerate(a[:4]) if r != i]), (-1)**(i+j)


def four(a, b):
    # Actual six-slot grids only. The seven-slot extension is not used.
    v = b[3:] + [[x+2*y+4*z for x, y, z in zip(*b[3:])]]
    for i in range(4):
        yield grid([[sg.entry(u, w) for j, w in enumerate(v) if i != j]
                    for u in a[:3]]), (-1)**i


def blocks(engine):
    a, b = sg.inverse_data()
    results = []
    for core in (four, triangle, ((1,),), ((1, 2),), ((1, 0), (0, 1)), ((1, 2), (3, 5))):
        seeds = list(core(a, b) if callable(core) else family(a, b, core))
        size = len(top(seeds[0][0]))
        cols, coeff, part = {}, Counter(), Counter()
        for m, s in seeds:
            assert len(top(m)) == size
            for u, t, depth in corrected(m, s):
                col = sg.signed_column(label_test(u))
                key = tuple(sorted(col.items()))
                assert key
                k = cols.setdefault(key, len(cols))
                coeff[k] += t
                if depth == 0:
                    part[k] += t
        matrix = {i: dict(key) for key, i in cols.items()}
        exterior = set().union(*matrix.values())
        target = apply(matrix, dl.clean(coeff))
        before = apply(matrix, part)
        assert all(max(map(pl.degree, r)) in (5, 6) for r in exterior)
        high = {r for r in exterior if max(map(pl.degree, r)) == 6}
        assert not high.intersection(target) and target
        counts = {sum(pl.degree(z) == 6 for z in r) for r in high.intersection(before)}
        assert all(0 < n < size for n in counts)
        assert bool(counts) == (size > 1)
        assert all(dl.span(r) == 5 for r in target)
        if engine:
            total, upper = engine._ranks(list(matrix.values()), exterior-high)
            sol = engine._solve(list(matrix.values()), target)
            assert sol and apply(matrix, sol) == target
        else:
            total = sg.rank(matrix.values())
            upper = sg.rank([{r: v for r, v in col.items() if r in high}
                             for col in matrix.values()])
        results.append((size, len(seeds), len(high.intersection(before)),
                        len(matrix), len(high), len(target), total, upper))
    return results


def overlaps(engine):
    a0, b0 = sg.inverse_data()
    cols, rels = {}, []
    for h in product((0, 2, 3), repeat=3):
        a, b = list(a0), list(b0)
        for i, c in zip((0, 2, 4), h):
            a[i] = [x+c*y for x, y in zip(a[i], a[i+1])]
            b[i+1] = [x-c*y for x, y in zip(b[i+1], b[i])]
        rel = {}
        for m, sign in family(a, b, ()):
            col = sg.signed_column(label_test(m))
            s = col[min(col)]
            assert abs(s) == 1
            key = tuple(sorted((r, c*s) for r, c in col.items()))
            k = cols.setdefault(key, len(cols))
            assert k not in rel
            rel[k] = sign*s
        assert len(rel) == 20
        rels.append(rel)
    matrix = {i: dict(key) for key, i in cols.items()}
    rows = set().union(*matrix.values())
    high = {r for r in rows if any(pl.degree(f) == 6 for f in r)}
    low = rows-high
    images = [apply(matrix, rel) for rel in rels]
    assert all(len(y) == 1680 and set(y) <= low for y in images)
    assert all(dl.span(r) >= 4 and any(pl.degree(f) == 5 for f in r) for r in high)
    assert all(dl.span(r) == 5 for r in low)
    total, upper = engine._ranks(list(matrix.values()), low)
    assert total == len(matrix)
    assert total-upper == engine.rank(images) == engine.rank(rels) == len(rels)
    return len(matrix), len(high), len(low), total, upper, len(rels)


def five_entries():
    # A vertical pair and the intersections with the secant y = 7x-19.
    td = rt.td
    pts = ((-2, 3), (-2, -3), (2, -5), (4, 9), (43, 282))
    assert all(y*y == x**3+17 for x, y in pts)
    basis = [(1, x, x*x, y) for x, y in pts]
    deriv = [2*y*(y-7*x+19)+(x+2)*(3*x*x-14*y) for x, y in pts]
    inv = td.inverse(basis[:4])
    a = [r[:5] for r in sg.inverse_data()[0][:5]]
    b = list(zip(*td.inverse(a)))
    vectors = b[2:]
    data = []
    for i, u in enumerate(a[:3]):
        line = []
        for j, v in enumerate(vectors, 2):
            if i == j:
                line.append([0]*4)
                continue
            vals = [d*x*y for d, x, y in zip(deriv, u, v)]
            assert all(vals)
            z = [td.dot(r, vals[:4]) for r in inv]
            assert [td.dot(r, z) for r in basis] == vals
            line.append(z)
        data.append(line)
    den = lcm(*(x.denominator for line in data for z in line for x in z))
    return [[(tuple(int(den*c) for c in z[:3]), (int(den*z[3]),)) for z in line]
            for line in data]


def five_grid(y, core):
    f = rt.times(((2, 1), ()), ((19, -7), (1,)))
    multiplier = ((-19, 7), (1,))
    den = rt.times(f, multiplier)
    assert not den[1] and den[0][-1] == 1

    def divide(t):
        result = []
        for line in rt.times(t, multiplier):
            x = list(line)
            q = [0]*max(0, len(x)-4)
            for i in reversed(range(len(q))):
                q[i] = x[i+4]
                for j, c in enumerate(den[0]):
                    x[i+j] -= c*q[i]
            assert not any(x)
            result.append(pl.trim(q))
        assert rt.times(f, result) == t
        return tuple(result)

    x = [list(r) for r in y]
    for i, row in enumerate(core):
        for j, c in enumerate(row):
            x[i][j] = pl.combine(x[i][j], f, c)
    m = {i: divide(divide(t)) for i, t in sg.minors(x, f).items()}
    labels = {i: norm(t) for i, t in m.items()}
    assert len(set(labels.values())) == 20
    for i, j in combinations(labels, 2):
        if len(set(i) & set(j)) == 2:
            p, q = labels[i], labels[j]
            if norm(f) in (p, q):
                assert rt.coprime(rt.norm(q if p == norm(f) else p), den[0])
            else:
                assert rt.disjoint(p, q)
    assert max(map(pl.degree, labels.values())) == 5
    high = {i for i, z in labels.items() if pl.degree(z) == 5}
    return high, sg.signed_column(labels), labels


def five():
    y = five_entries()
    dep = [[b, c, pl.combine(c, b, 3)] for _, b, c in y]
    out = []
    for core in (((1, 0), (0, 1)), ((1, 2), (3, 0)), ((1, 2), (3, 6)), ((1, 2), (3, 5))):
        high, col, _ = five_grid(dep, core)
        assert set.intersection(*map(set, high)) == {2}
        assert set.union(*map(set, high)) == set(N)-{5}
        large = {r for r in col if sum(pl.degree(z) == 5 for z in r) >= 4}
        assert len(large) == 4 and all(abs(col[r]) == 1 and dl.span(r) == 5 for r in large)
        assert all(sum(pl.degree(z) == 5 for z in r) == len(high) for r in large)
        out.append((len(high), len(large), len(col)-len(large)))
    # Keep both active columns fixed while changing the last one.
    rows = y[:2]+[[pl.combine(a, b, 4) for a, b in zip(*y[:2])]]
    changed = [[a, b, pl.combine(c, b, 3)] for a, b, c in rows]
    parallel = ((1, 1), (2, 2))
    _, one, m = five_grid(rows, parallel)
    _, two, n = five_grid(changed, parallel)
    three = five_grid(dep, ((1,), (2,)))[1]
    trial = apply([one, two], {0: 1, 1: -1})
    final = apply([trial, three], {0: 1, 1: -1})

    # The two signed terms projecting slot 2 and deleting slot 4.
    expected = Counter()
    for labels, sign in ((m, -1), (n, 1)):
        slots = (0, 1, 3, 5)
        word = tuple(labels[tuple(sorted((2, slots[i], slots[j])))] for i, j in dl.EDGES)
        dl.signed_word(expected, word, sign)
        dl.signed_word(expected, word[::-1], -sign)
    assert {r: c for r, c in final.items() if sum(pl.degree(z) == 5 for z in r) >= 3} == expected

    def count(c):
        return dict(sorted(Counter(sum(pl.degree(z) == 5 for z in r) for r in c).items()))
    assert out == [(4, 4, 116), (5, 4, 116), (5, 4, 116), (6, 4, 116)]
    assert count(trial) == {0: 72, 1: 32, 2: 80, 3: 16}
    assert count(final) == {0: 124, 1: 68, 2: 104, 3: 8}
    return out, count(trial), count(final)


def symbols():
    # Keep row-factor inverses and column factors in disjoint alphabets.
    # All shuffles preserve that order. Compare before torus coinvariants.
    def face(chain, side):
        out = Counter()
        for pair, c in chain.items():
            items = pair[side]
            for i in range(len(items)):
                a = list(pair)
                a[side] = items[:i]+items[i+1:]
                out[tuple(a)] += c*(-1)**i
        return dl.clean(out)

    def left(chain):
        return face(chain, 0)

    def right(chain):
        return face(chain, 1)

    def eta(chain):
        out = Counter()
        for (u, v), c in chain.items():
            out[u+v, ()] += c
        return dl.clean(out)

    def sums(n, p):
        out = {}
        for i in combinations(range(n), p):
            j = tuple(k for k in range(n) if k not in i)
            out[i, tuple(t+n for t in j)] = parity(i+j)
        return out

    for n in range(2, 7):
        for p in range(1, n+1):
            assert left(sums(n, p)) == {t: c*(-1)**(p-1)
                                        for t, c in right(sums(n, p-1)).items()}
    b = sums(5, 2)
    w = left(sums(5, 3))
    assert w == right(b) and not left(w) and not right(w)
    r = dl.combine(eta(w), left(eta(b)), -1)
    assert r == {t: -c for t, c in eta(left(b)).items()}
    assert r == dl.combine(left(eta(sums(5, 0))), left(eta(sums(5, 1))), -1)
    a = right({((0, 1, 2), (3, 4, 5)): 1})
    t = left(a)
    assert not left(t) and not right(t) and eta(t) == left(eta(a))
    # Weighted dual basis at the five actual points of five_entries().
    matrix = [row[:5] for row in sg.inverse_data()[0][:5]]
    inv = list(zip(*rt.td.inverse(matrix)))
    from fractions import Fraction
    weights = [Fraction(1, d) for d in (6*36, -6*30, 4*82, 6*(-78), 45*1599)]
    assert not sum(weights)
    for i, u in enumerate(matrix):
        axes = [tuple(Fraction(1, x) for x in u)]
        axes += [tuple(y/d for y, d in zip(row, weights)) for j, row in enumerate(inv) if j != i]
        assert all(all(v) for v in axes)
        assert sg.rank([dict(enumerate(v)) for v in axes]) == 4
    return len(w), len(t), len(r)


def check(root=None):
    engine = load_engine(root) if root else None
    small = five(), symbols()
    assert small[1] == (30, 9, 20)
    if not engine:
        return small
    result = blocks(engine)
    assert result == [(1, 4, 0, 4, 72, 240, 4, 3),
                      (1, 12, 0, 12, 216, 432, 12, 11),
                      (2, 6, 240, 18, 384, 576, 18, 17),
                      (3, 3, 180, 30, 552, 648, 30, 29),
                      (4, 2, 160, 18, 388, 72, 18, 17),
                      (6, 2, 160, 142, 2076, 1448, 142, 141)]
    shared = overlaps(engine)
    assert shared == (280, 3096, 16992, 280, 253, 27)
    return small, result, shared


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print("order five, block inversion and overlaps", check(parser.parse_args().engine))
