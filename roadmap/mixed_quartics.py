"""Local and signed controls for MIXED-QUARTICS.

    python3 -IB roadmap/mixed_quartics.py --engine ../Riemann-Encabulator-2

Check the low-degree trace cut, the shared endpoint test, and the two
ways of filling the paired directions with their inversion signs.
These checks do not prove a bound on representatives of general classes.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from low_commutators import tr, mul, inv
from quartic_fibres import correction, square_d, apply, load_engine, clean

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def det(u):
    return u[0]*u[3]-u[1]*u[2]


def lifts():
    # Use B_b or U_z B_b. At z=0 the scaled commutator is still invertible.
    n = 0
    for b, z in product(range(-4, 5), range(-3, 4)):
        u = 1, z, 0, 1
        v = 0, -1, 1, b
        j = 1, b, 0, -1
        assert tuple(a-c for a, c in zip(mul(u, v), mul(v, u))) == tuple(z*a for a in j)
        assert det(j) == -1
        for s, w in [(v, j), (mul(u, v), mul(u, j))]:
            assert mul(w, s) == mul(inv(s), w)
            assert s[2] == 1
            if z == 0:
                assert tr(s) == b
                # e_1 is the only fixed direction of U_1, and B_b moves it.
                assert mul((1, 1, 0, 1), v)[0] == 1
            n += 1
    # In a common edge frame two unscaled commutators multiply to zero
    # on the residue space, including the product-label variant.
    counts = 0
    for a, b, c, d in product((1, 2, 3), repeat=4):
        g, h = (a, b, 0, Fraction(1, a)), (c, d, 0, Fraction(1, c))
        j = tuple(x-y for x, y in zip(mul(g, h), mul(h, g)))
        for v in [j, mul(g, j)]:
            assert v[0] == v[2] == v[3] == 0
            counts += 1
    return n, counts


def degrees():
    # Normalizing the commuting matrix at infinity, for both determinant parities.
    tested = 0
    for N in range(3, 33):
        for d in (0, 3, 4, 7):
            for v in range(-2*N, 2*N+1):
                a, b = min(((v+i*N, -d-v-i*N) for i in range(-5, 6)),
                           key=lambda p: abs(p[0]-p[1]))
                assert a+b == -d and abs(a-b) <= N
                assert N+min(a, b) >= (N-d+1)//2
                if d == 0 and N+min(a, b) <= 2:
                    assert N in (3, 4) and 1 <= abs(a) <= 2
                    assert N-abs(abs(a)-N) >= 1
                tested += 1
    # Reverse a strictly descending sequence from the constant-trace stop.
    triples = set()
    for N in range(3, 9):
        layer = {(0, N, N)}
        for _ in range(9):
            assert all(all(x == N or x >= 2*N for x in t if x) for t in layer)
            triples.update(layer)
            layer = {tuple(sorted((b, c, b+c))) for t in layer
                     for a, b, c in permutations(t) if a < b+c and b and c}
    return tested, len(triples)


def endpoint_test(engine):
    # The centre is zero and each surviving signed edge has its own outer row.
    # Killing or identifying outer vertices makes exactly the false cycles at issue.
    cases = 0
    for signs in product((-1, 1), repeat=4):
        nxt = {i: {i: a} for i, a in enumerate(signs)}
        bad = [{**nxt, 0: {}}, {**nxt, 0: {1: signs[0]}}]
        if engine:
            assert engine.coverage(range(4), [], nxt)["wanted"] == 0
            for wrong in bad:
                assert engine.coverage(range(4), [], wrong)["missing"] == 1
        for wrong in bad:
            v = {0: signs[0], 1: -signs[1]} if wrong[0] else {0: signs[0]}
            assert apply(nxt, v) and not apply(wrong, v)
        cases += 1
    return cases


def paired_squares(engine):
    # Link the edge homotopy on the even pair to the square on the other
    # pair. They agree only after switching axes with the orientation sign.
    swap = (1, 0)
    cols, glue, coeff = {}, {}, {}
    for order in permutations(swap):
        for i, j in product(range(2), repeat=2):
            cell = (i, j), 0, 1
            h = {edge: correction(edge, swap, order, True) for edge in square_d(cell)}
            lhs = apply(h, square_d(cell))
            rhs = Counter({cell: -1})
            rhs[(j, i), 0, 1] -= 1
            assert lhs == clean(rhs)
            # Distinct row copies per test keep the negative control local.
            for side, chain in enumerate((lhs, rhs)):
                key = order, i, j, side
                cols[key] = {(key, k): a for k, a in chain.items()}
                coeff[key] = 1
                for k in chain:
                    glue[key, k] = {(order, i, j, k): (-1)**side}
    bad = dict(coeff)
    bad[next(iter(bad))] *= -1
    assert not apply(glue, apply(cols, coeff)) and apply(glue, apply(cols, bad))
    if engine:
        assert engine.joint_cancellation(cols, glue, coeff)["status"] == "joint_cancellation_only"
        assert engine.joint_cancellation(cols, glue, bad)["status"] == "failed_cycle"
    return len(cols)//2, len(glue)


def check(engine=None):
    return lifts(), degrees(), endpoint_test(engine), paired_squares(engine)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"lifts_degrees_endpoints_squares={check(tool)} B9_B10={bool(tool)}")
