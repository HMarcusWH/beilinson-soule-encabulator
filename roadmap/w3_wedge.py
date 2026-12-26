"""One universal unit-interval witness on Z x Z^3.

    .venv/bin/python -B roadmap/w3_wedge.py

Construct the rational column combination by the two terminating reductions.
Replay every column, retaining all terms. Check the primitive alternating
moment on each interval, including all intervals where it vanishes.
"""
from collections import Counter
from fractions import Fraction as Q

from w3_rank import Group, V, axpy, column, differential, e_points, eps, reduce_high, span, valid, width
from w3_skew import reduce_two


def det(a, b, h):
    return sum(a[i]*(b[(i+1) % 3]*h[(i+2) % 3] - b[(i+2) % 3]*h[(i+1) % 3])
               for i in range(3))


def alternating(B, remainder):
    """Sum a wedge b wedge h on each unit interval."""
    result = {}
    for (X, Y), c in remainder.items():
        if width(X) == width(Y) == 1:
            a, b = X[0][1:], X[1][1:]
            h = B.sub(Y[0][1:], a)
            axpy(result, {X[0][0]: det(a, b, h)}, c)
    return result


def universal_witness():
    """Return all valid tuples and the resulting combination of spans zero and one."""
    B, A = Group([0, 0, 0]), Group([0, 0, 0, 0])
    e, f, g = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    q = column(0, (1, 1, 0, 3), (e, f, B.zero(), g))
    assert valid(A, *q)
    high, first = reduce_high(A, eps(A, q))
    low, second = reduce_two(A, high)
    witness = {q: Q(1)}
    axpy(witness, first, -1)
    axpy(witness, second, -1)
    replay = {}
    for p, c in witness.items():
        assert valid(A, *p), p
        assert all(0 <= z[0] <= 3 for z in e_points(A, *p).values())
        axpy(replay, eps(A, p), c)
    assert replay == low and not differential(replay)
    assert all(span(e) <= 1 for e in replay)
    assert alternating(B, replay) == {2: 2}
    return witness, replay


def triangle_witness():
    """The hand calculation, oriented to give +2 at [2,3]."""
    B, A = Group([0, 0, 0]), Group([0, 0, 0, 0])
    o, e, f, g = B.zero(), (1, 0, 0), (0, 1, 0), (0, 0, 1)

    def transfer(a, b):
        return column(0, (3, 2, 3, 2), (a, B.sub(B.add(a, b), g), B.sub(a, g), g))

    witness, high = {}, {}
    for a, b in ((o, f), (f, e), (e, o)):
        d = det(a, b, g)
        for q, sign, factors in (
            (V(B, 0, 3, o, a, b, g), 1, (1, -1)),
            (V(B, 0, 3, o, a, b, o), -1, (0, 0)),
            (transfer(a, b), 1, (-1, -1)),
            (transfer(a, a), -1, (0, 0)),
        ):
            assert valid(A, *q)
            col = eps(A, q)
            assert alternating(B, col) == {j: d*c for j, c in enumerate(factors, 1) if d*c}
            axpy(witness, {q: sign})
            axpy(high, col, sign)
    assert all(width(X) <= 1 and width(Y) <= 2 for X, Y in high)
    assert alternating(B, high) == {2: 2}

    low, cleanup = reduce_two(A, high)
    for q in cleanup:
        assert not alternating(B, eps(A, q))
    axpy(witness, cleanup, -1)
    replay = {}
    for q, c in witness.items():
        assert valid(A, *q)
        assert all(0 <= z[0] <= 3 for z in e_points(A, *q).values())
        axpy(replay, eps(A, q), c)
    assert replay == low and not differential(replay)
    assert all(span(e) <= 1 for e in replay)
    assert alternating(B, replay) == {2: 2}
    return witness, replay


if __name__ == "__main__":
    triangle, check = triangle_witness()
    print("Triangle certificate", len(triangle), "valid tuples", dict(sorted(Counter(
        (X[0][0], X[1][0]) for X, Y in check).items())))
    witness, replay = universal_witness()
    counts = Counter((X[0][0], X[1][0]) for X, Y in replay)
    print("valid tuples", len(witness), "support", dict(sorted(counts.items())))
    print("alternating unit moments", alternating(Group([0, 0, 0]), replay))
