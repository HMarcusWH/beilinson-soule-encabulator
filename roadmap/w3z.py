"""Statement (L) of W3.md for A = Z: a constructive proof, and the checks that it rests on.

The P-local problem for A = Z, in the edge model of W3.md section 7.
- A point on the line L_c is a pair X = {a, c - a} of integers. Its radius is r(X) = |c - 2a|.
- An edge e = (X, Y) is an ordered pair of distinct points on one line. Modulo three-term relations,
  the P-local symbols are free on the edges: e is the symbol <{P, X}; Y>.
- The boundary of an edge is d(e) = (1_Y - 1_X) (x) 1_X in Q[Z] (x) Q[Z], where 1_X = e_a + e_{c-a}.
- K is the kernel of d. R is spanned by the P-local parts eps(q) of the valid instances of E.

The type of an edge is (max(rX, rY), rX, rY), ordered lexicographically. These types are well ordered.

Theorem. K = R.

The proof reduces the top type of any element of K, using four lemmas that this script checks.
1. K = Delta~ * Lambda_Z (the rank-one theorem). Here Lambda_Z has the basis b(alpha, beta) d^m.
2. The basis element Delta~ b(alpha, beta) has exactly one edge of top type, namely
   - (beta, alpha + 4) when alpha >= beta;
   - (beta + 2, alpha + 2) when alpha < beta.
   These types make up T = {rY >= rX + 4} u {rX >= rY + 2 >= 4}.
3. Every type in T other than (0, 4) is the unique top type of a single valid instance of E:
   - F(r, k) = (0, -(r+k+1), -(r+k), k) gives (r, r+2k+2), for r, k >= 1;
   - G(k) = (0, -k, 1, -k) gives (0, 2k+2), for k >= 2;
   - J(s, j) = (0, -(s+j), -s, -(j+1)) gives (s+2j+1, s+1), for s, j >= 1.
4. 2 Delta~ = -[eps(-1,1,0,1) + eps(-1,2,0,0) + eps(0,3,2,-1)], which covers the type (0, 4).

    .venv/bin/python -B roadmap/w3z.py check [N]   # lemmas 2-4 up to N, then reduce random kernel elements
    .venv/bin/python -B roadmap/w3z.py window N    # reduce a basis of ker d on the window |t| <= N to E-instances
"""
from collections import Counter
from fractions import Fraction
import random
import sys

from flint import fmpz_mat

from w3local import E_LOCAL

# ----------------------------------------------------------------------------------------------
# Edges and the boundary map


def point(a, b):
    return (a, b) if a <= b else (b, a)


def line(X):
    return X[0] + X[1]


def radius(X):
    return X[1] - X[0]


def etype(e):
    rX, rY = radius(e[0]), radius(e[1])
    return (max(rX, rY), rX, rY)


def mult(X):
    return 2 if X[0] == X[1] else 1


def boundary(f):
    """d(sum n_e e) in Q[Z^2]: the term (u, v) comes from 1_Y(u) - 1_X(u) and 1_X(v)."""
    out = Counter()
    for (X, Y), n in f.items():
        for v in X:
            for u in Y:
                out[(u, v)] += n
            for u in X:
                out[(u, v)] -= n
    return {k: v for k, v in out.items() if v}


def clean(f):
    return {e: n for e, n in f.items() if n}


def add_into(f, g, s=1):
    for e, n in g.items():
        f[e] = f.get(e, 0) + s * n
        if not f[e]:
            del f[e]


# ----------------------------------------------------------------------------------------------
# The P-local part of E at A = Z


def valid(q):
    pi, p0, p1, q5 = q
    return len({pi, p0, p1}) == 3 and q5 != pi and p1 + q5 != 2 * pi and p1 + q5 != pi + p0


def eps(q):
    """Edge form of the P-local part of E(q), q = (p_inf, p0, p1, q5), written additively."""
    pi, p0, p1, q5 = q
    t = dict(pi=pi, p0=p0, p1=p1, q5=q5, q1=p1 + q5 - pi, q2=p0 + pi - p1, q3=2 * p0 - p1,
             q4=p0 + q5 - pi)
    col = Counter()
    for s, *roles in E_LOCAL:
        vs = ["P" if r == "P" else point(t[r[0]], t[r[1]]) for r in roles]
        if len(set(vs)) < 3:
            continue                      # the triangle collapses to a constant symbol
        zz, pp, oo = vs
        if oo == "P":                     # <{z, p}; P> = -s(z, p) - s(p, z)
            col[(zz, pp)] -= s
            col[(pp, zz)] -= s
        else:
            col[(pp if zz == "P" else zz, oo)] += s
    return clean(col)


def translate(q, g):
    return tuple(x + g for x in q)


# ----------------------------------------------------------------------------------------------
# Delta~ and the basis of K


def polymul(f, g):
    out = Counter()
    for a, m in f.items():
        for b, n in g.items():
            out[tuple(x + y for x, y in zip(a, b))] += m * n
    return {k: v for k, v in out.items() if v}


def delta_tilde_fn():
    """Delta~ = y z^2 (x-1)^2 (z-1)(xz-1)(yz-1)(xyz-1), as exponents (u, v, c) -> coefficient."""
    f = {(0, 1, 2): 1}
    for m in [(1, 0, 0), (1, 0, 0), (0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1)]:
        f = polymul(f, {m: 1, (0, 0, 0): -1})
    return f


DELTA_FN = delta_tilde_fn()


def fn_to_edges(f):
    """A G-invariant function f(u, v, c) in K, in the edge basis: e = (X, Y) with v in X, u in Y."""
    out = {}
    for (u, v, c), n in f.items():
        X, Y = point(v, c - v), point(u, c - u)
        if X == Y:
            continue
        out[(X, Y)] = Fraction(n, mult(X) * mult(Y))
    return out


def kbasis(alpha, beta, m=0):
    """Delta~ * b(alpha, beta) * d^m, where b is the orbit sum of x^a y^b z^rho with
    |2a - rho| = alpha, |2b - rho| = beta, rho = alpha mod 2, and d = x y z^2."""
    rho = alpha % 2
    xs = {(rho + alpha) // 2, (rho - alpha) // 2}
    ys = {(rho + beta) // 2, (rho - beta) // 2}
    b = {(a + m, bb + m, rho + 2 * m): 1 for a in xs for bb in ys}
    return fn_to_edges(polymul(DELTA_FN, b))


def top(f):
    t = max(etype(e) for e in f)
    return t, [e for e in f if etype(e) == t]


def predicted_top(alpha, beta):
    return (beta, alpha + 4) if alpha >= beta else (beta + 2, alpha + 2)


def in_T(rX, rY):
    return (rX - rY) % 2 == 0 and (rY >= rX + 4 or rX >= rY + 2 >= 4)


# ----------------------------------------------------------------------------------------------
# Elements of R with a single edge of each top type


LEMMA4 = [(-1, (-1, 1, 0, 1)), (-1, (-1, 2, 0, 0)), (-1, (0, 3, 2, -1))]     # sum = 2 Delta~


def family(rX, rY):
    """A valid q whose eps(q) has the single top edge of type (rX, rY), or None for (0, 4)."""
    assert in_T(rX, rY), (rX, rY)
    if rY >= rX + 4:
        if rX >= 1:
            r, k = rX, (rY - rX - 2) // 2
            return (0, -(r + k + 1), -(r + k), k)                       # F(r, k)
        if rY >= 6:
            k = (rY - 2) // 2
            return (0, -k, 1, -k)                                       # G(k)
        return None                                                     # (0, 4): lemma 4
    s, j = rY - 1, (rX - rY) // 2
    return (0, -(s + j), -s, -(j + 1))                                  # J(s, j)


def reducer(rX, rY):
    """(combination of (coefficient, q), top edge, its coefficient) for the type (rX, rY)."""
    q = family(rX, rY)
    if q is not None:
        comb = [(1, q)]
    else:
        comb = [(Fraction(c, 2), q) for c, q in LEMMA4]                 # = Delta~
    f = {}
    for c, q in comb:
        add_into(f, eps(q), c)
    t, es = top(f)
    assert t == (max(rX, rY), rX, rY) and len(es) == 1, (rX, rY, t, es)
    return comb, es[0], f[es[0]]


def reduce_to_E(f):
    """Write f in K as sum c * eps(q). Returns the list of (c, q), and checks the result."""
    f = dict(f)
    out = []
    cache = {}
    while f:
        t, es = top(f)
        rX, rY = t[1], t[2]
        if (rX, rY) not in cache:
            cache[(rX, rY)] = reducer(rX, rY)
        comb, e0, n0 = cache[(rX, rY)]
        for e in es:
            g, rem = divmod(line(e[0]) - line(e0[0]), 2)
            assert rem == 0
            c = Fraction(f[e]) / n0
            for cc, q in comb:
                qq = translate(q, g)
                assert valid(qq)
                out.append((c * cc, qq))
                add_into(f, eps(qq), -c * cc)
        assert all(etype(e) < t for e in f), "top type did not drop"
    return out


# ----------------------------------------------------------------------------------------------
# Checks


def check_lemma2(N):
    for alpha in range(N + 1):
        for beta in range(alpha % 2, N + 1, 2):
            f = kbasis(alpha, beta)
            assert not boundary(f), "basis element not in K"
            t, es = top(f)
            assert t[1:] == predicted_top(alpha, beta) and len(es) == 1, (alpha, beta, t, es)
    return True


def check_lemma3(N):
    n = 0
    for rY in range(N + 1):
        for rX in range(N + 1):
            if in_T(rX, rY) and (rX, rY) != (0, 4):
                q = family(rX, rY)
                assert valid(q)
                f = eps(q)
                assert not boundary(f)
                t, es = top(f)
                assert t == (max(rX, rY), rX, rY) and len(es) == 1 and abs(f[es[0]]) == 1
                n += 1
    return n


def check_lemma4():
    f = {}
    for c, q in LEMMA4:
        assert valid(q)
        add_into(f, eps(q), c)
    target = {e: 2 * n for e, n in fn_to_edges(DELTA_FN).items()}
    assert clean(f) == clean(target), (f, target)
    return True


def check_random(trials, size, seed=1):
    rng = random.Random(seed)
    for _ in range(trials):
        f = {}
        for _ in range(rng.randint(1, 4)):
            alpha = rng.randint(0, size)
            beta = rng.choice([b for b in range(size + 1) if (b - alpha) % 2 == 0])
            add_into(f, kbasis(alpha, beta, rng.randint(-size, size)), rng.randint(-3, 3))
        if not f:
            continue
        comb = reduce_to_E(f)
        g = {}
        for c, q in comb:
            add_into(g, eps(q), c)
        assert clean(g) == clean(f)
    return True


def window_kernel(N):
    """A basis of ker d on the edges with all t-values in [-N, N], computed independently."""
    edges = []
    for c in range(-2 * N, 2 * N + 1):
        pts = [point(a, c - a) for a in range(-N, N + 1) if a <= c - a and -N <= c - a <= N]
        edges += [(X, Y) for X in pts for Y in pts if X != Y]
    rows = sorted({k for e in edges for k in boundary({e: 1})})
    ri = {k: i for i, k in enumerate(rows)}
    M = fmpz_mat(len(rows), len(edges))
    for j, e in enumerate(edges):
        for k, v in boundary({e: 1}).items():
            M[ri[k], j] = v
    X, nullity = M.nullspace()
    basis = []
    for col in range(nullity):
        f = {edges[j]: Fraction(int(X[j, col])) for j in range(len(edges)) if X[j, col] != 0}
        basis.append(f)
    return edges, basis


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "check"
    if cmd == "check":
        N = int(argv[2]) if len(argv) > 2 else 24
        check_lemma2(N)
        print(f"lemma 2: top edges of Delta~ b(alpha, beta) as predicted, alpha, beta <= {N}")
        print(f"lemma 3: {check_lemma3(N)} types of T with rX, rY <= {N} have a single-instance reducer")
        check_lemma4()
        print("lemma 4: 2 Delta~ = -[eps(-1,1,0,1) + eps(-1,2,0,0) + eps(0,3,2,-1)]")
        check_random(40, 8)
        print("reduction: 40 random elements of Delta~ Lambda_Z written as combinations of instances of E")
        print("ok")
    elif cmd == "window":
        N = int(argv[2])
        edges, basis = window_kernel(N)
        total = 0
        for f in basis:
            comb = reduce_to_E(f)
            total += len(comb)
        print(f"window |t| <= {N}: {len(edges)} edges, dim ker d = {len(basis)}; every basis vector "
              f"reduced to instances of E ({total} instances in all)")
        print("ok")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
