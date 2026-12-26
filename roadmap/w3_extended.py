"""Check EXTENDED.md §§4,6 against the general 22-term encoder and over Q(i).

Run .venv/bin/python -B roadmap/w3_extended.py from the repository root.
The symbolic comparison is before specialization. It uses no numerical roots.
"""
from pathlib import Path
import sys

from flint import fmpq, fmpq_poly, fmpz_mpoly_ctx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "campaign22" / "pilot"))
import pilot  # noqa: E402


def check_table():
    ctx = fmpz_mpoly_ctx.get(("x", "m", "n", "s", "r", "k", "q"), "lex")
    x, m, n, s, r, k, q = ctx.gens()
    one = x**0
    M, S, K = m*x + n, s*x + r, k*x + q
    B = M + (x-one)*S
    A = (one-x)*S + x*K
    C = M*S + K*S - K*M
    H, I, J = S-M, K-S, A+B
    assert (x-one)*C == K*B - M*A
    assert J == M + x*K
    # Encoder order, including the constant. Tuples specify sign, numerator,
    # denominator and difference. The table in the paper inverts some arguments.
    selected = {
        2: (1, C, A*S, I*B),
        9: (1, M*A, B*K, (x-one)*C),
        16: (1, B*S, C*x, H*A),
        4: (1, -C*x, M*A, S*J),
        18: (1, -B*K, C, S*J),
        5: (-1, C, A*K, I*J),
        19: (-1, B*M, C*x, H*J),
        12: (-1, M*A, x*K*B, (x-one)*S*J),
    }
    old = pilot.one, pilot.unit
    try:
        pilot.one, pilot.unit = one, (one, one)
        ref = list(pilot.rel22((x, one), (S, M), (K, S)))
    finally:
        pilot.one, pilot.unit = old
    assert len(ref) == 23
    for i, (sign, (a, d)) in enumerate(ref):
        if i in selected:
            expect, P, Q, diff = selected[i]
            assert sign == expect and a*Q == d*P and Q-P == diff, (i, sign, a, d)
        else:
            g = a.gcd(d)
            assert max((a//g).degrees()[0], (d//g).degrees()[0]) <= 2, (i, sign, a, d)


def check_example():
    t = fmpq_poly([0, 1])
    B = t*t + 1
    P, O = t**0, t**0
    for c, u in zip((2, 3, 4, fmpq(-7, 9)), (1+t, (1-t)/2, (1-t)/2, 1+t)):
        P *= t+c
        O *= (u*(t+c)) % B
    assert O == (t+fmpq(1, 3))*(t-2)*(t-fmpq(5, 3))*(t-8)
    assert P-O == fmpq(88, 9)*B*(2*t-1)
    assert P.gcd(O).degree() == 0


if __name__ == "__main__":
    check_table()
    check_example()
    print("OK: matched quartic table and rational example")
