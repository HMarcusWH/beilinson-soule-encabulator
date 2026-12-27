"""Replay the elliptic two-fibre homotopy and the sharp branch budget.

    python3 -IB roadmap/quartic_fibres.py --engine ../Riemann-Encabulator-2

These finite controls use intervals and a marked quartic example. The
conjugator and ramified-place arguments are proved in QUARTIC-FIBRES.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from low_commutators import tr, mul, inv
from stable_flags import apply, load_engine


def clean(c):
    return {f: a for f, a in c.items() if a}


def add(c, chain, scale=1):
    for f, a in chain.items():
        c[f] += a*scale


def example():
    # The finite differences attain the Fibonacci upper bound from word length.
    vals = []
    for x in map(Fraction, range(16)):
        g = (2, 0, 0, Fraction(1, 2))
        h = (x, 1, x*(x-1)-1, x-1)
        assert tr(h) == 2*x-1
        for _ in range(6):
            assert tr(mul(mul(g, h), mul(inv(g), inv(h))))-2 == -9*(x*x-x-1)/4
            z = tr(mul(g, h))
            assert z*z+tr(g)**2+tr(h)**2-tr(g)*tr(h)*z-4 == -9*(x*x-x-1)/4
            g, h = h, mul(g, h)
        vals.append(z)
    for _ in range(13):
        vals = [v-u for u, v in zip(vals, vals[1:])]
    assert len(set(vals)) == 1 and vals[0]
    # At a root of x^2-x-1 the cubic x^3+17 becomes 2x+18.
    assert (-9)**2-(-9)-1 != 0


def shift(v, i, t):
    return v[:i]+(t,)+v[i+1:]


def path(v, w, order):
    """Oriented edges use a lower corner and an axis."""
    c = Counter()
    for i in order:
        sign = 1 if v[i] < w[i] else -1
        for t in range(v[i], w[i], sign):
            c[shift(v, i, min(t, t+sign)), i] += sign
        v = shift(v, i, w[i])
    assert v == w
    return clean(c)


def edge_d(e):
    v, i = e
    return {v: -1, shift(v, i, v[i]+1): 1}


def square_d(cell):
    v, i, j = cell
    assert i < j
    return {(v, i): 1, (shift(v, i, v[i]+1), j): 1,
            (v, j): -1, (shift(v, j, v[j]+1), i): -1}


def boundary(chain, incidence):
    return apply({f: incidence(f) for f in chain}, chain)


def contract(cycle, base, order):
    squares = Counter()
    for i in order:
        collapsed = Counter()
        for (v, j), a in cycle.items():
            if i == j:
                continue
            w = shift(v, i, base[i])
            collapsed[w, j] += a
            for (p, _), b in path(w, v, [i]).items():
                squares[p, min(i, j), max(i, j)] += a*b*(1 if i < j else -1)
        cycle = clean(collapsed)
    assert not cycle
    return clean(squares)


def correction(edge, swap, order, check=False):
    v, i = edge
    w = shift(v, i, v[i]+1)
    z = Counter({(tuple(v[k] for k in swap), swap[i]): 1})
    z[edge] -= 1
    for end, s in ((v, 1), (w, -1)):
        add(z, path(end, tuple(end[k] for k in swap), order), s)
    z = clean(z)
    c = Counter()
    for end in (v, w):
        add(c, contract(z, end, order), Fraction(1, 2))
    ans = clean(c)
    if check:
        assert boundary(ans, square_d) == z
        assert len(ans) <= 80
    return ans


def boxes(engine):
    n, size = 0, 0
    for lengths, swap in [((1, 1, 1, 1), (1, 0, 3, 2)), ((2, 2), (1, 0)),
                          ((1, 1, 2), (1, 0, 2)), ((2, 2), (0, 1)),
                          ((1, 1), (1, 0)), ((2,), (0,))]:
        axes = tuple(range(len(lengths)))
        vertices = list(product(*(range(d+1) for d in lengths)))
        edges = [(v, i) for v in vertices for i in axes if v[i] < lengths[i]]
        squares = [(v, i, j) for v, i in edges for j in axes if j > i and v[j] < lengths[j]]
        for order in permutations(axes):
            h = {e: correction(e, swap, order, True) for e in edges}
            n += len(edges)
            size = max(size, max(map(len, h.values())))
            assert set().union(*h.values()) <= set(squares)
            for cell in squares:
                c = square_d(cell)
                expected = Counter()
                for (v, i), a in c.items():
                    expected[tuple(v[k] for k in swap), swap[i]] += a
                    expected[v, i] -= a
                assert boundary(apply(h, c), square_d) == clean(expected)
        if engine:
            nxt = {e: edge_d(e) for e in edges}
            report = engine.coverage(edges, list(map(square_d, squares)), nxt)
            assert report["wanted"] == len(edges)-len(vertices)+1 and not report["missing"]
    return n, size


def shared(engine):
    # Twin axes agree up to translation and a simultaneous orientation reversal.
    # Check every square label in the target frame, including outside faces.
    swap = (1, 0, 3, 2)
    order = (0, 2, 1, 3)
    signs, offsets = (-1, -1, 1, 1), (2, 2, -3, -3)

    def transport(cell):
        v, *axes = cell
        sign = 1
        w = [s*t+b for s, t, b in zip(signs, v, offsets)]
        for i in axes:
            sign *= signs[i]
            w[i] -= int(signs[i] < 0)
        return (tuple(w), *axes), sign

    cols, glue, coeff = {}, {}, {}
    for v in product(range(2), repeat=4):
        for i in range(4):
            if v[i]:
                continue
            e = v, i
            f, s = transport(e)
            c, d = (correction(x, swap, order) for x in (e, f))
            assert {transport(k)[0]: a*transport(k)[1] for k, a in c.items()} == {
                k: s*a for k, a in d.items()}
            if not c:
                continue
            for j, chain in enumerate((c, d)):
                # The second symbol carries an inverse sign.
                cols[e, j] = {(j, k): a for k, a in chain.items()}
                coeff[e, j] = s if j else 1
                for k in chain:
                    glue[j, k] = {k: -1} if j else {transport(k)[0]: transport(k)[1]}
    rows = apply(cols, coeff)
    assert rows and not apply(glue, rows)
    bad = dict(coeff)
    bad[next(iter(bad))] *= -1
    assert apply(glue, apply(cols, bad))
    if engine:
        assert engine.joint_cancellation(cols, glue, coeff)["status"] == "joint_cancellation_only"
        assert engine.joint_cancellation(cols, glue, bad)["status"] == "failed_cycle"
    return len(cols)//2, len(rows)


def budget():
    # Each branch annotation is extended, intermediate, or an active edge
    # matched either end-to-end or with endpoints exchanged.
    equality = 0
    for branches in product(range(5), repeat=3):
        if sum(b >= 3 for b in branches) > 1:
            continue
        paid = sum((0, 2, 1, 1, 1)[b] for b in branches)
        # 0 both extended, 1 both intermediate, 2 different, 3 matched, 4 exchanged
        lost = {i for i, b in enumerate(branches) if b in (1, 2, 4)}
        for moved in range(1, 4-paid):
            assert moved <= 3-len(lost)
            if moved == 3-len(lost):
                assert all(branches[i] in (2, 4) for i in lost)
                equality += 1
    return equality


def check(engine=None):
    example()
    return boxes(engine), shared(engine), budget()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"edges_max_shared_budget={check(tool)} B9_B10={bool(tool)}")
