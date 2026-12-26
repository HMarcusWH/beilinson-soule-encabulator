"""Verify CUBIC.md section 6 against the Campaign 22 encoder.

    .venv/bin/python -B roadmap/w3_quartic.py

All computations are polynomial identities in nine independent variables.
The three possible quartic terms are retained.
"""
from w3_cubic import pilot, fmpz_mpoly_ctx


def check():
    ctx = fmpz_mpoly_ctx.get(("x", "k", "p", "s", "a", "m", "b", "n", "r"), "lex")
    x, k, p, s, a, m, b, n, r = ctx.gens()
    o = x**0
    K, S, M, N = k*x+p, s*x+a, m*x+b, n*x+r
    A, B = S+x*(K-S), M+(x-o)*N
    C, L = M*S+K*N-K*M, M*S+x*K*N
    P, Q = K*B, M*A
    assert P-Q == (x-o)*C and x*P-Q == (x-o)*L
    I, H = K-S, N-M
    cols = [
        (A,S,-x*I), (A,K*x,(x-o)*S), (C,A*N,I*B), (A,K,(o-x)*I),
        (-C*x,M*A,L), (C*S,A*N*K,I*L), (x,o,o-x),
        (B,M,(o-x)*N), (B,x*N,H), (A*M,B*K,(x-o)*C), (B,M*x,(o-x)*H),
        (-A*N,S*B,L), (A*M,B*K*x,(x-o)*L), (N,M,-H),
        (C,M*S,-K*H), (C,N*K,M*I), (B*S,C*x,H*A), (C,N*S,-I*H),
        (-B*K,C,L), (B*M*S,C*x*N,H*L), (K,S,-I), (-x*N*K,M*S,L), (o,o,o-o)]
    signs = [1, 1, 1, -1, 1, -1, 1]*3 + [1, -3]
    old = pilot.one, pilot.unit
    try:
        pilot.one, pilot.unit = o, (o, o)
        ref = list(pilot.rel22((x, o), (N, M), (K, S)))
    finally:
        pilot.one, pilot.unit = old
    for j, ((u, v, w), (sgn, (g, h))) in enumerate(zip(cols, ref, strict=True)):
        assert v-u == w and sgn == signs[j] and u*h == v*g, j
        assert max(u.degrees()[0], v.degrees()[0]) <= (4 if j in (5, 12, 19) else 3), j


def three_pairs():
    """MIXED section 3. Only six cubic terms remain when K=M."""
    ctx = fmpz_mpoly_ctx.get(("x", "s", "a", "m", "b", "n", "r"), "lex")
    x, s, a, m, b, n, r = ctx.gens()
    o = x**0
    S, M, N = s*x+a, m*x+b, n*x+r
    A, B = S+x*(M-S), M+(x-o)*N
    T, L = N+S-M, S+x*N
    special = {
        12: (-1, x*B, A, (o-x)*L),
        11: (1, -B*S, A*N, M*L),
        2: (1, M*T, A*N, (M-S)*B),
        16: (1, B*S, M*T*x, (N-M)*A),
        19: (-1, B*S, T*x*N, (N-M)*L),
        5: (-1, A*N, T*S, (S-M)*L),
    }
    old = pilot.one, pilot.unit
    try:
        pilot.one, pilot.unit = o, (o, o)
        ref = list(pilot.rel22((x, o), (N, M), (M, S)))
    finally:
        pilot.one, pilot.unit = old
    assert len(ref) == 23
    for j, (sign, (g, h)) in enumerate(ref):
        if j in special:
            expected, u, v, w = special[j]
            assert sign == expected and v-u == w, j
            assert u*h == v*g or u*g == v*h, j
        else:
            common = g.gcd(h)
            assert max((g//common).degrees()[0], (h//common).degrees()[0]) <= 2, j


if __name__ == "__main__":
    check()
    three_pairs()
    print("OK: quartic relation with all three leading terms")
