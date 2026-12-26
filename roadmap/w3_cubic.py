"""Split cubic descent in the KRS presentation. See CUBIC.md.

    .venv/bin/python -B roadmap/w3_cubic.py

Compare the substitution with campaign22/pilot/pilot.py over a rational
function field. Check every normalized split cubic, with ordered extra poles,
over the stated finite fields. Include roots at infinity with multiplicities.
"""
import argparse
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

from flint import fmpz_mpoly_ctx, fq_default_ctx, fq_default_poly_ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "campaign22" / "pilot"))
import pilot  # noqa: E402


def table(x, e, M, N):
    """Terms of R_3(x,N/M,e), in cyclic-block order. Each is (sign,A,D,D-A)."""
    o = x**0
    U, B = o + (e-o)*x, M + (x-o)*N
    C, H, L = (o-e)*M + e*N, N-M, M+e*x*N
    if not all((e, M, N, U, B, C)):
        raise ValueError("inadmissible parameters")
    cols = [
        (1, U, o, (o-e)*x), (1, U, e*x, x-o), (1, C, U*N, (e-o)*B),
        (-1, U, e, (o-e)*(x-o)), (1, -C*x, M*U, L), (-1, C, U*N*e, (e-o)*L),
        (1, x, o, o-x),
        (1, B, M, (o-x)*N), (1, B, x*N, H), (1, U*M, e*B, (x-o)*C),
        (-1, B, M*x, (o-x)*H), (1, -U*N, B, L), (-1, U*M, B*e*x, (x-o)*L),
        (1, N, M, -H),
        (1, C, M, -e*H), (1, C, e*N, (e-o)*M), (1, B, C*x, H*U),
        (-1, C, N, (o-e)*H), (1, -B*e, C, L), (-1, B*M, C*x*N, H*L),
        (1, e, o, o-e), (1, -x*N*e, M, L), (-3, o, o, o-o),
    ]
    assert all(A and D and D-A == E for _, A, D, E in cols)
    return cols


def symbolic():
    ctx = fmpz_mpoly_ctx.get(("x", "e", "m", "n", "r", "s"), "lex")
    x, e, m, n, r, s = ctx.gens()
    M, N, o = m*x+n, r*x+s, x**0
    cols = table(x, e, M, N)
    # The encoder uses two unit globals in its original three-variable ring.
    old = pilot.one, pilot.unit
    try:
        pilot.one, pilot.unit = o, (o, o)
        ref = list(pilot.rel22((x,o), (N,M), (e,o)))
    finally:
        pilot.one, pilot.unit = old
    assert len(cols) == len(ref) == 23
    for i, ((sgn,A,D,_), (sgn2,(a,d))) in enumerate(zip(cols, ref)):
        assert sgn == sgn2 and A*d == D*a
        assert max(A.degrees()[0], D.degrees()[0]) <= (3 if i in (12,19) else 2)


def finite(p, degree=1, mixed=False):
    """Input and output maps are ordered triples of multisets of roots."""
    field = fq_default_ctx(p, degree)
    inf, x = None, fq_default_poly_ctx(field).gen()
    zero, one = field.zero(), field.one()
    elements = [field(list(v)) for v in product(range(p),repeat=degree)]
    order = {a: i for i,a in enumerate(elements+[inf])}

    def sort(points):
        return tuple(sorted(points, key=order.get))

    o = x**0
    counts = Counter()

    def div(a,b):
        return a / b if b != 0 else inf

    def roots(a, n):
        out = [r for r,m in a.roots() for _ in range(m)]
        assert len(out) == a.degree() <= n
        return sort(out+[inf]*(n-len(out)))

    def fibres(a,b):
        h = a.gcd(b)
        a,b = a//h, b//h
        n = max(a.degree(), b.degree())
        return tuple(roots(z,n) for z in (a,b,b-a)) if n else ((),(),())

    def normalized(a,b,q,y):
        # x(z)=0, x(pole)=infinity, x(u)=1.
        e = (1-div(one,q))*o if q != inf else o
        M = x-y if y != inf else o
        U = o+(e-o)*x
        B = (x-a)*(x-b)*div(M(1),(1-a)*(1-b))
        N, rem = divmod(B-M,x-o)
        assert not rem and N.degree() == 1
        L, H = M+e*x*N, N-M
        if sum(int(k) for _, k in L.roots()) != 2:
            return None
        cols = table(x,e,M,N)
        fs = [fibres(A,D) for _,A,D,_ in cols]
        assert all(len(t[0]) <= 2 for i,t in enumerate(fs) if i not in (12,19))
        F = fibres(e*x*B,U*M)
        assert fs[12] == (F[1],F[0],F[2])
        assert F[0] == sort((zero,a,b)) and F[1] == sort((inf,q,y))
        assert F[2] == sort((one,)+roots(L,2))
        G = fs[19]
        if a*b == 0:
            assert len(G[0]) <= 2
            return F,G,None
        m,n = M[1], M[0]
        I = lambda r: div(a*b*(m*r+n),(m*(a+b)+n)*r-m*a*b) if r != inf else div(a*b*m,m*(a+b)+n)
        assert (I(0),I(y),I(a),I(b)) == (y,0,b,a)
        v = I(1)
        assert roots(H,1) == (v,)
        assert G[0] == sort((a,b,y)) and 0 in G[1]
        assert G[2] == sort((v,)+roots(L,2))
        return F,G,v

    def move(F,z,y,u):
        Z,P,O = map(list,F)
        Z.remove(z)
        P.remove(y)
        O.remove(u)
        j,q = P
        # The normalized coordinate is ((t-z)/(t-j))*((u-j)/(u-z)).
        a,b = (one,-z) if z != inf else (zero,one)
        c,d = (one,-j) if j != inf else (zero,one)
        k = div(c*u+d,a*u+b) if u != inf else div(c,a)
        a,b = k*a,k*b
        def forward(r):
            return div(a*r+b,c*r+d) if r != inf else div(a,c)
        def backward(r):
            return div(d*r-b,-c*r+a) if r != inf else div(d,-c)
        def undo(data):
            return tuple(sort(map(backward, line)) for line in data)
        assert (forward(z),forward(j),forward(u)) == (0,inf,1)
        f,g,v = normalized(*map(forward, Z),forward(q),forward(y))
        assert undo(f) == F
        return undo(g), backward(v)

    if mixed:
        # Keep the parameters in F_p, read the residual one-pair in F_{p^2}.
        assert degree == 2
        elements = [r for r in elements if r**p == r]
        assert len(elements) == p
    for a,b in combinations_with_replacement([v for v in elements if v != one],2):
        poles = [r for r in elements+[inf] if r not in (zero,one,a,b)]
        for q,y in product(poles,repeat=2):
            out = normalized(a,b,q,y)
            if out is None:
                continue
            F,G,v = out
            if mixed and all(r in elements or r == inf for r in F[2]):
                continue
            counts["normalized"] += 1
            if len(set(F[2])) < 3:
                counts["repeated_one"] += 1
            if a == zero:
                counts["direct"] += 1
                continue
            if a == b:
                # The repeated point is not at zero. Renormalize by x -> (x-a)/(1-a).
                h = lambda r: div(r-a,1-a) if r != inf else inf
                F2,G2,_ = normalized(zero,h(zero),h(q),h(y))
                assert F2 == tuple(sort(map(h,line)) for line in F)
                assert len(G2[0]) <= 2
                counts["direct"] += 1
                continue
            A,v2 = move(F,a,y,one)
            B,v3 = move(G,a,zero,v)
            assert A == B and v2 == v3
            if mixed:
                assert all(r == inf or r in elements for r in (*A[0], *A[1], v, v2))
            counts["triangle"] += 1
            if y == inf:
                counts["distinguished_pole_infinite"] += 1
            if v == inf:
                counts["new_one_infinite"] += 1
            if v in roots_of_remaining(F[2],1):
                counts["new_one_repeated"] += 1
    return dict(counts)


def roots_of_remaining(roots,point):
    points = list(roots)
    points.remove(point)
    return points


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="also check fields of order 11 and 13")
    args = parser.parse_args()
    symbolic()
    fields = [(2,1,0),(3,1,1),(5,1,16),(7,1,119),(2,3,252),(3,2,478)]
    if args.full:
        fields.extend([(11,1,1357),(13,1,3116)])
    for prime, degree, expected in fields:
        result = finite(prime,degree)
        assert result.get("normalized",0) == expected
        print(prime**degree, result, flush=True)
    for prime in (5, 7):
        result = finite(prime, 2, mixed=True)
        assert result["normalized"] == result["direct"] + result.get("triangle", 0)
        print("nonsplit one-pair", prime, result, flush=True)
    print("OK: split cubic move, auxiliary fibres and triangle of moves")
