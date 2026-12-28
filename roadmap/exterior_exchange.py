"""Check the rank-five cuts and the three changes in EXTERIOR-EXCHANGE.md.

    .venv/bin/python -IB roadmap/exterior_exchange.py --engine ../Riemann-Encabulator-2

Symbolic determinants, rational incidence and fibre checks. No global
comparison between a flag sum and the local cuts is assumed.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_loops import apply, load_engine, rank
from pole_descent import POINTS

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


VERTICES = tuple(range(5))
EDGES = tuple(combinations(VERTICES, 2))


def sign(word):
    return (-1)**sum(a > b for a, b in combinations(word, 2))


def cuts():
    counts = Counter()
    for omitted in combinations(EDGES, 3):
        part = {0}
        for _ in VERTICES:
            for a, b in omitted:
                if a in part or b in part:
                    part.update((a, b))
        if len(set().union(*omitted)) == 3:
            counts["triangle"] += 1
            continue
        cross = [e for e in EDGES if (e[0] in part) != (e[1] in part)]
        counts[len(cross)] += 1
        for marked in combinations(cross, 5):
            yield omitted, marked
    assert counts == {"triangle": 10, 4: 80, 6: 30}


def relabel(p, edges):
    return tuple(tuple(sorted((p[i], p[j]))) for i, j in edges)


def alternate(omitted, marked):
    # The tree is an unordered tag. Only the marked list is oriented.
    kept, projected = Counter(), Counter()
    for p in permutations(VERTICES):
        tree = tuple(sorted(relabel(p, omitted)))
        live = relabel(p, marked)
        key = tuple(sorted(live))
        coefficient = sign(p)*sign(live)
        kept[tree, key] += coefficient
        projected[key] += coefficient
    assert all(v == 0 for v in projected.values())
    return {i: x for i, x in kept.items() if x}


def exchanges(rank_of):
    data = list(cuts())
    assert len(set(data)) == len(data) == 180
    sums = [alternate(*z) for z in data]
    assert Counter(map(len, sums)) == {120: 120, 0: 60}
    assert rank_of(sums) == 1
    target = next(x for x in sums if x)
    groups = defaultdict(list)
    for tree, marked in data:
        groups[marked].append(tree)
    swaps, orders = [], []
    for marked, trees in groups.items():
        assert len(trees) == 3
        first, second = [tree for tree in trees if (tree, marked) in target]
        weight = target[first, marked]
        assert abs(weight) == 1 and target[second, marked] == -weight
        swaps.append({(first, marked): weight, (second, marked): -weight})
        degree = Counter(j for edge in marked for j in edge)
        small, = (edge for edge in first if sum(degree[j] for j in edge) == 5)
        big = tuple(i for i in VERTICES if i not in small)
        old, = set(combinations(big, 2))-set(first)
        new, = set(combinations(big, 2))-set(second)
        a, = set(old) & set(new)
        b, = set(old)-{a}
        c, = set(new)-{a}
        orders.append(small+(a, b, c))
    assert len(swaps) == rank_of(swaps) == 60
    assert apply(swaps, dict.fromkeys(range(60), 1)) == target
    assert all(rank_of(swaps[:i]+swaps[i+1:]+[target]) == 60 for i in range(60))
    return orders


def prefix_bound():
    """Relax the slots to independent positive increments. See section 5."""
    maximum = [0]*6
    for steps in combinations_with_replacement(range(1, 5), 5):
        counts = [1]+[0]*5
        for step in steps:
            for i in range(5, step-1, -1):
                counts[i] += counts[i-step]
        maximum = list(map(max, maximum, counts))
    assert maximum == [1, 5, 10, 10, 10, 6]
    return max(5+maximum[5], 1+max(maximum[:5]))


def formal_frames():
    r, h, t, s, f, alpha, beta, x, y = variables = sp.symbols("r h t s f alpha beta x y")
    d, e, a, b, w = [sp.eye(5).col(i) for i in VERTICES]
    c = r*d+h*e+t*a+s*b+f*w

    def wedge(i, j):
        return sp.Matrix([i[k]*j[l]-j[k]*i[l] for k, l in EDGES])

    cross = [wedge(i, j) for i in (d, e) for j in (a, b, c)]
    u, p, q = wedge(a, b), wedge(a, w), wedge(b, w)
    ell, v = wedge(d, alpha*e+beta*w), wedge(a, c)
    stages = [[u, p, q, ell], [u-x*ell, p, q, ell],
              [u-x*ell, p-y*ell, q, ell], [u-x*ell, p-y*ell, q, v]]
    frames = [sp.Matrix.hstack(*(cross+z)) for z in stages]
    base = -f*(alpha*f-beta*h)
    for mat, want in zip(frames, [base, base, base, base*(s*x+f*y)]):
        assert sp.expand(mat.det(method="domain-ge") - want) == 0
    assert sp.expand(v-s*stages[2][0]-f*stages[2][1]+r*cross[0]+h*cross[3]
                     -(s*x+f*y)*ell) == sp.zeros(10, 1)
    # Evaluate in column order. All inputs to these polynomial functions are rational.
    return [sp.lambdify(variables, list(mat.T), "math") for mat in frames]


X = sp.Symbol("X")
F = (X*X-4)*(X-4)


def interpolate(values):
    """Return A(X),B(X) for A(X)+yB(X) with specified values on the divisor."""
    return tuple(sp.interpolate([
        (x, (values[2*i]+(-1)**j*values[2*i+1])/(2*y**j))
        for i, (x, y) in enumerate(POINTS[::2])], X).expand() for j in range(2))


def evaluate(pair, i):
    x, y = POINTS[i]
    return Fraction(pair[0].subs(X, x)+y*pair[1].subs(X, x))


def bezout(a, b):
    """Compute (1-ab)/F in the curve ring and require exact division."""
    terms = [1-a[0]*b[0]-(X**3+17)*a[1]*b[1], -a[0]*b[1]-a[1]*b[0]]
    out = []
    for term in terms:
        quotient, remainder = sp.div(term.expand(), F, X)
        assert not remainder
        out.append(quotient)
    return out


@lru_cache(None)
def prepare(order):
    values = []
    for i, (x, y) in enumerate(POINTS):
        assert y*y == x**3+17 and y and F.subs(X, x) == 0 and F.diff().subs(X, x)
        z = [j**i for j in (2, 3, 5, 7, 1)]
        values.append(tuple(Fraction(-z[j], z[order[4]]) for j in order[:4]))
    assert len({row[3] for row in values}) == 6
    functions = tuple(map(interpolate, zip(*values)))
    x = interpolate([1/row[3] for row in values])
    minus_beta = interpolate([1/row[1] for row in values])
    y = bezout(functions[3], x)
    alpha = bezout(functions[1], minus_beta)
    rows = []
    for i, row in enumerate(values):
        assert tuple(evaluate(o, i) for o in functions) == row
        rows.append(row+(0, evaluate(alpha, i), -evaluate(minus_beta, i),
                         evaluate(x, i), evaluate(y, i)))
    return rows


def check(root=None):
    rank_of = load_engine(root).rank if root else rank
    assert prefix_bound() == 11
    orders = exchanges(rank_of)
    frames = formal_frames()
    assert len(set(orders)) == 30
    tests = 0
    for order in orders:
        for values in prepare(order):
            r, h, t, s = values[:4]
            rel = dict(enumerate((r*t, r*s, -r, h*t, h*s, -h)))
            for mat in frames:
                flat = mat(*values)
                cols = [{k: b for k, b in enumerate(flat[10*j:10*j+10]) if b}
                        for j in range(10)]
                assert rank_of(cols) == 9 and not apply(cols, rel)
                assert all(rank_of(cols[:j]+cols[j+1:]) == 9 for j in range(6))
                tests += 1
    return len(orders), len(set(orders)), tests


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    result = check(parser.parse_args().engine)
    assert result == (60, 30, 1440)
    print("tree exchanges, ratio tests, fibre stages", result)
