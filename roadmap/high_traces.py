"""Replay the pair reflection contraction for HIGH-TRACES.

    python3 -IB roadmap/high_traces.py --engine ../Riemann-Encabulator-2

Finite tests with all square boundary signs on interval products. Check
the double appearance of the reflection in a signed single projection.
The commuting-matrix comparison is proved separately in HIGH-TRACES.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from quartic_fibres import (add, clean, apply, path, shift, edge_d, square_d,
                            boundary, contract, load_engine)

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def reflect(cell, lengths, signs):
    v, *indices = cell
    w = tuple(t if signs[i] == 1 else lengths[i]-t-int(i in indices)
              for i, t in enumerate(v))
    s = 1
    for i in indices:
        s *= signs[i]
    return (w, *indices), s


def homotopy(edge, J, order):
    v, i = edge
    w = shift(v, i, v[i]+1)
    target, s = J(edge)
    cycle = Counter({target: s})
    cycle[edge] -= 1
    for u, t in [(v, 1), (w, -1)]:
        add(cycle, path(u, J((u,))[0][0], order), t)
    cycle = clean(cycle)
    assert not boundary(cycle, edge_d)
    answer = Counter()
    for u in (v, w):
        add(answer, contract(cycle, u, order), Fraction(1, 2))
    assert boundary(answer, square_d) == cycle
    return clean(answer)


def box(lengths, engine):
    axes = tuple(range(len(lengths)))
    vertices = list(product(*(range(d+1) for d in lengths)))
    edges = [(v, i) for v in vertices for i in axes if v[i] < lengths[i]]
    squares = [(v, i, j) for v, i in edges for j in axes if i < j and v[j] < lengths[j]]
    count = size = nontrivial = 0
    d = sum(lengths)
    # A finite set of coordinate orders. One order is used for all terms at a time.
    orders = list(permutations(axes)) if len(axes) <= 3 else [axes, axes[::-1]]
    for signs in product((-1, 1), repeat=len(axes)):
        def J(cell):
            return reflect(cell, lengths, signs)

        for order in orders:
            h = {edge: homotopy(edge, J, order) for edge in edges}
            assert all(len(value) <= 4*d*(d+1) for value in h.values())
            for cell in squares:
                # The input is the full oriented boundary of one square.
                # Contract independently so q need not be that original square.
                cycle = square_d(cell)
                q = contract(cycle, vertices[0], order)
                jq = Counter()
                for face, a in q.items():
                    dest, s = J(face)
                    jq[dest] += a*s
                total = Counter(q)
                add(total, jq, 1)
                # Reduce to signed inversion orbits. A fixed positive cell dies.
                projected = Counter()
                for face, a in total.items():
                    other, s = J(face)
                    if other == face and s == 1:
                        continue
                    projected[min(face, other)] += a if face <= other else -s*a
                assert not clean(projected)
                add(total, apply(h, cycle), -1)
                total = {face: Fraction(a, 2) for face, a in total.items() if a}
                assert boundary(total, square_d) == cycle
                nontrivial += int(total != {cell: 1})
                count += 1
                size = max(size, len(total))
    if engine:
        report = engine.coverage(edges, list(map(square_d, squares)),
                                 {f: edge_d(f) for f in edges})
        assert report["wanted"] == len(edges)-len(vertices)+1 and not report["missing"]
    return count, size, nontrivial


def comparison(engine):
    # Two boxes in a common single frame use the same normalized reflection.
    # A wrong reflected coordinate changes actual exterior square rows.
    lengths = (2, 1, 2)
    order = (2, 1, 0)
    signs = (-1, -1, -1)
    cols, glue, coeff = {}, {}, {}
    same, wrong = {}, {}
    for vertex in product(range(3), range(2), range(3)):
        for i in order:
            if vertex[i] == lengths[i]:
                continue
            edge = vertex, i
            for key, eps in [(same, signs), (wrong, (1, -1, -1))]:
                key[edge] = homotopy(edge, lambda u: reflect(u, lengths, eps), order)
    changed = {edge for edge in same if same[edge] != wrong[edge]}
    assert changed
    for e in same:
        if not same[e]:
            continue
        for side in (0, 1):
            cols[e, side] = {(e, side, f): a for f, a in same[e].items()}
            coeff[e, side] = 1
            for f in same[e]:
                glue[e, side, f] = {(e, f): (-1)**side}
    bad = dict(coeff)
    bad[next(iter(bad))] *= -1
    assert not apply(glue, apply(cols, coeff)) and apply(glue, apply(cols, bad))
    if engine:
        assert engine.joint_cancellation(cols, glue, coeff)["status"] == "joint_cancellation_only"
        assert engine.joint_cancellation(cols, glue, bad)["status"] == "failed_cycle"
    return len(same), len(changed), len(cols)//2


def check(engine=None):
    rows = [box(lengths, engine) for lengths in [(2, 1), (1, 1, 1), (2, 1, 2), (1, 1, 1, 2)]]
    return (sum(t[0] for t in rows), max(t[1] for t in rows), sum(t[2] for t in rows)), comparison(engine)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"chains_support_changed_comparisons={check(tool)} B9_B10={bool(tool)}")
