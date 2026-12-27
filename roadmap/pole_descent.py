"""Sharp genus-one pole bound for a 30-row rational example.

    python3 -IB roadmap/pole_descent.py --engine ../Riemann-Encabulator-2

The lifts are defined over Q. Nonvanishing of minors and resultants is
certified modulo 1021. Signed chains, multiplication and ranks are rational.
See SIMULTANEOUS-DESCENT sections 5-6 for the lower bound against all
deletions, as well as the separate all-weight target-reduction theorem.
"""
import argparse
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_loops import apply, load_engine, rank
from projective_symbols import P, add, coprime, independent_count, mul, poly, rem, split, value

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


POINTS = [(x, s*y) for x, y in ((-2, 3), (2, 5), (4, 9)) for s in (1, -1)]
C = ((18, 11, 5, 11, 5, 10),
     (14, 9, 19, 2, 17, 9),
     (12, 19, 4, 12, 1, 17),
     (1, 4, 16, 12, 1, 11),
     (16, 2, 1, 8, 11, 3),
     (6, 11, 6, 19, 3, 16))
H = split((-2, 2, 4))
CURVE = (17, 0, 0, 1)


def derivative(t):
    return poly(i*t[i] for i in range(1, len(t)))


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b)) % P


def inverse(matrix):
    n = len(matrix)
    rows = [list(r)+[int(i == j) for j in range(n)] for i, r in enumerate(matrix)]
    for i in range(n):
        k = next(k for k in range(i, n) if rows[k][i] % P)
        rows[i], rows[k] = rows[k], rows[i]
        rows[i] = [x*pow(rows[i][i], -1, P) % P for x in rows[i]]
        for k in range(n):
            if k != i:
                rows[k] = [(x-rows[k][i]*y) % P for x, y in zip(rows[k], rows[i])]
    assert all(r[j] == int(i == j) for i, r in enumerate(rows) for j in range(n))
    return [r[n:] for r in rows]


def lifts(matrix=C):
    # The first five evaluation rows are invertible. On all six the
    # relation has coefficients 1/(2 y h'(x)). Use row j of C^{-1}.
    basis = [(1, x, x*x, y, x*y) for x, y in POINTS]
    interp = inverse(basis[:5])
    denom = [2*y*value(derivative(H), x) for x, y in POINTS]
    weights = [pow(z, -1, P) for z in denom]
    assert all(not dot(w, weights) for w in zip(*basis))
    assert all(all(row) for row in matrix)
    groups = []
    for j, dual in enumerate(inverse(matrix)):
        u = [x*y % P for x, y in zip(dual, denom)]
        assert all(u)
        group = []
        for i, v in enumerate(zip(*matrix)):
            vals = [x*y % P for x, y in zip(u, v)]
            assert dot(weights, vals) == int(i == j)
            if i == j:
                continue
            t = [dot(r, vals[:5]) for r in interp]
            assert [dot(r, t) for r in basis] == vals
            assert t[-1]
            group.append((poly(t[:3]), poly(t[3:])))
        assert len(group) == 5
        groups.append(group)
    return groups


def norm(pair):
    a, b = pair
    return add(mul(a, a), mul(CURVE, mul(b, b)), -1)


def check_flags(s, others):
    a, b = s
    modulus = norm(s)
    assert len(modulus) == 6 and coprime(modulus, derivative(modulus))
    assert coprime(b, modulus) and coprime(H, modulus)
    # In the zero algebra of s, substitute y=-a/b. Multiply every
    # column by the same unit b, so no inverse in this algebra is needed.
    cols = [rem(add(mul(c, b), mul(d, a), -1), modulus)
            for c, d in [(H, ())]+others]
    assert all(coprime(v, modulus) for v in cols)
    assert independent_count(modulus, cols) == 5
    pairs = 0
    for j, k in permutations(range(5), 2):
        test = [mul(cols[0], cols[j]), mul(cols[1], cols[j]), mul(cols[0], cols[k])]
        assert independent_count(modulus, test) == (2 if (j, k) == (0, 1) else 3)
        pairs += (j, k) != (0, 1)
    return pairs


def example(matrix=C):
    assert all(P % k for k in range(2, 32)) and P == 1021
    assert all(y*y == x**3+17 for x, y in POINTS)
    assert len(set(POINTS)) == 6 and all(not value(H, x) for x, _ in POINTS)
    groups = lifts(matrix)
    prev, pairs = H, 0
    for group in groups:
        for i, s in enumerate(group):
            f = norm(s)
            assert coprime(f, prev)
            prev = mul(prev, f)
            pairs += check_flags(s, group[:i]+group[i+1:])
    assert pairs == 30*19
    return groups


def check(root=None):
    engine = load_engine(root) if root else None
    groups = example()
    # Orient high rows by surviving column order, low rows by h first.
    # Row labels are injective by the disjointness and unique-lift checks.
    deletion = {("high", j): (-1)**j for j in range(6)}
    target = {("low", j, i): (-1)**(j+i+1) for j in range(6) for i in range(5)}
    moves = []
    for j, group in enumerate(groups):
        col = {("high", j): 1}
        for i in range(len(group)):
            col[("low", j, i)] = (-1)**(i+1)
        moves.append(col)
    moves.append(deletion)
    coeff = {j: (-1)**j for j in range(6)}
    coeff[6] = -1
    assert apply(dict(enumerate(moves)), coeff) == target
    assert rank(moves) == rank(moves+[target]) == 7
    bad = [*moves[:-1], {**deletion, ("high", 0): -1}]
    assert rank(bad+[target]) == 8
    for i in range(8):
        cols = moves[:i]+moves[i+1:]
        hit = int(i == 7)
        assert rank(cols+[target])-rank(cols) == 1-hit
        if engine:
            result = engine.coverage(sorted(target), cols, {k: {} for k in target | deletion})
            assert result["wanted"] == 30 and result["covered"] == hit
            assert result["rank_out"] == 6 and result["outside"] == 6
    return len(target), len(deletion), len(moves)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    print("degree five, degree six, moves", check(parser.parse_args().engine))
