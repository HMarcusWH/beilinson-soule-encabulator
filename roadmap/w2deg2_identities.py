"""The parametric identities behind W2 at t-degree <= 2, checked over Q(parameters).

For each identity: the closed forms claimed in roadmap/W2.md are checked by exact rational-function
algebra (SymPy); the full symbol  sum n (1 - f) ^ f  in Lambda^2 Q(params)(t)^x (x) Q  is computed by
factoring every argument over Q and is checked to vanish (Abel relations) or to have no
t-dependent part (identities that hold modulo constants); and the Bloch-Wigner function is checked to
satisfy the identity at random complex t and random rational parameters (constants are real there,
so their Bloch-Wigner values vanish).

  M2      split reduction: f = g h with g = r(t; z1, w1, u), h = r(t; z2, w2, u)
  MIX     mixed relation: x = P/(l_a l_b), y = l_a/l_d, P = t^2 - D
  PENCIL  the five-term relation in simplex form, pulled back along a degree-2 pencil
  COCYCLE beta(a,b) + beta(a*b,d) - beta(b,d) - beta(a,b*d) = -[S] - [y] - [H]  mod constants

    .venv/bin/python -B roadmap/w2deg2_identities.py
"""
from collections import Counter
from fractions import Fraction
import json
import random

import mpmath as mp
import sympy as sp

t, D, a, b, d, z1, z2, w1, w2, u = sp.symbols("t D a b d z1 z2 w1 w2 u")
GENS = (t, D, a, b, d, z1, z2, w1, w2, u)
random.seed(20261225)
mp.mp.dps = 40


def star(x, y):
    """The torus law on P^1(k) = k_P^x / k^x for P = t^2 - D: (t-x)(t-y) = P - (x+y)(t - x*y)."""
    return (D + x * y) / (x + y)


def ell(c):
    return t - c


def r(z, w, one):
    """The degree-1 function with zero z, pole w and value 1 at `one`."""
    return (t - z) * (one - w) / ((t - w) * (one - z))


def cross(x1, x2, x3, x4):
    return (x1 - x3) * (x2 - x4) / ((x1 - x4) * (x2 - x3))


# ---------- full symbol ----------

def factors(expr):
    """Counter of irreducible factors (and rational primes) of a nonzero rational function; signs dropped."""
    num, den = sp.fraction(sp.together(sp.expand(expr)))
    out = Counter()
    for part, sgn in ((num, 1), (den, -1)):
        coeff, facs = sp.factor_list(sp.expand(part), *GENS)
        for fac, e in facs:
            poly = sp.Poly(fac, *GENS)
            content, prim = poly.primitive()
            coeff *= content ** e
            if prim.LC() < 0:
                prim = -prim
                coeff *= (-1) ** e
            if prim.total_degree() == 0:
                coeff *= prim.as_expr() ** e
                continue
            out[str(prim.as_expr())] += sgn * e
        q = sp.Rational(coeff)
        for prime, e in {**sp.factorint(abs(q.p))}.items():
            out[str(prime)] += sgn * e
        for prime, e in {**sp.factorint(q.q)}.items():
            out[str(prime)] -= sgn * e
    return Counter({k: v for k, v in out.items() if v})


def wedge(f, g):
    out = Counter()
    for x, m in f.items():
        for y, n in g.items():
            if x == y:
                continue
            if x < y:
                out[x, y] += m * n
            else:
                out[y, x] -= m * n
    return out


def full_symbol(terms):
    total = Counter()
    for n, f in terms:
        for k, v in wedge(factors(1 - f), factors(f)).items():
            total[k] += n * v
    return {k: v for k, v in total.items() if v}


def t_part(symbol):
    return {k: v for k, v in symbol.items() if "t" in k[0] or "t" in k[1]}


# ---------- Bloch-Wigner ----------

def bw(z):
    z = mp.mpc(z)
    return mp.im(mp.polylog(2, z)) + mp.arg(1 - z) * mp.log(abs(z))


def bw_sum(terms, values, tries=4):
    worst = 0
    for _ in range(tries):
        sub = dict(values)
        sub[t] = mp.mpc(random.uniform(-3, 3), random.uniform(-3, 3))
        acc = mp.mpf(0)
        for n, f in terms:
            fn = sp.lambdify(list(sub), f, "mpmath")
            acc += n * bw(fn(*sub.values()))
        worst = max(worst, abs(acc))
    return worst


_used = set()


def rand_q():
    """A random rational, distinct from every earlier one (so generic points never collide)."""
    while True:
        q = Fraction(random.randint(-99, 99), random.randint(1, 17))
        if q not in _used:
            _used.add(q)
            return mp.mpf(q.numerator) / q.denominator


def degree_in_t(f):
    num, den = sp.fraction(sp.cancel(sp.together(f)))
    return max(sp.degree(num, t), sp.degree(den, t))


def check(name, ok, detail=""):
    print(json.dumps({"identity": name, "ok": bool(ok), **({"detail": detail} if detail else {})}), flush=True)
    assert ok, name


def abel(x, y):
    xy = x * y
    return [(1, x), (1, y), (1, 1 - xy), (1, (1 - x) / (1 - xy)), (1, (1 - y) / (1 - xy))]


def main():
    # M2: split reduction
    g, h = r(z1, w1, u), r(z2, w2, u)
    f = sp.cancel(g * h)
    A = (1 - g) / (1 - f)
    B = (1 - h) / (1 - f)
    check("M2: f(u) = 1 and f has zeros z1, z2 and poles w1, w2",
          sp.simplify(f.subs(t, u) - 1) == 0 and degree_in_t(f) == 2)
    check("M2: (1-g)/(1-f) and (1-h)/(1-f) have degree 1",
          degree_in_t(A) == 1 and degree_in_t(B) == 1)
    terms = abel(g, h)
    check("M2: full symbol vanishes", not full_symbol(terms))
    vals = {s: rand_q() for s in (z1, z2, w1, w2, u)}
    check("M2: Bloch-Wigner", bw_sum(terms, {**{k: v for k, v in vals.items()}, D: 0, a: 0, b: 0, d: 0}) < 1e-30)

    # MIX: x = P/(l_a l_b), y = l_a/l_d
    P = t ** 2 - D
    x = P / (ell(a) * ell(b))
    y = ell(a) / ell(d)
    G = (1 - x) / (1 - x * y)
    H = (1 - y) / (1 - x * y)
    ab, bd = star(a, b), star(b, d)
    abd = star(ab, d)
    check("torus: (t-a)(t-b) - P = -(a+b)(t - a*b)",
          sp.simplify(ell(a) * ell(b) - P + (a + b) * ell(ab)) == 0)
    check("torus: associativity", sp.simplify(star(ab, d) - star(a, bd)) == 0)
    G_claim = (a + b) * ell(ab) * ell(d) / ((b + d) * ell(a) * ell(bd))
    check("MIX: (1-x)/(1-xy) = (a+b) l_ab l_d / ((b+d) l_a l_bd)", sp.simplify(G - G_claim) == 0)
    check("MIX: 1 - (1-x)/(1-xy) = (d-a) P / ((b+d) l_a l_bd)",
          sp.simplify(1 - G - (d - a) * P / ((b + d) * ell(a) * ell(bd))) == 0)
    check("MIX: (1-y)/(1-xy) has degree 1", degree_in_t(H) == 1)
    terms = abel(x, y)
    check("MIX: full symbol vanishes", not full_symbol(terms))
    vals = {D: rand_q(), a: rand_q(), b: rand_q(), d: rand_q()}
    base = {**vals, z1: 0, z2: 0, w1: 0, w2: 0, u: 0}
    check("MIX: Bloch-Wigner", bw_sum(terms, base) < 1e-30)

    # PENCIL: simplex form of the five-term relation, x0 = z(t) of degree 2
    z = (t ** 2 + 3 * t - 1) / (2 * t ** 2 - t + 5)
    q = [sp.Rational(1, 3), -2, 5, sp.Rational(7, 2)]
    xs = [z, *q]
    terms = [((-1) ** i, cross(*[xs[j] for j in range(5) if j != i])) for i in range(5)]
    check("PENCIL: full symbol vanishes", not full_symbol(terms))
    check("PENCIL: Bloch-Wigner", bw_sum(terms, {s: 0 for s in GENS if s != t}) < 1e-30)
    Z, x1, x2, x3 = sp.symbols("Z x1 x2 x3")
    tri = cross(Z, x1, x2, x3)
    check("PENCIL: cross(Z, x1, x2, x3) has a zero at Z = x2, a pole at Z = x3 and the value 1 at Z = x1",
          tri.subs(Z, x2) == 0 and sp.simplify(1 / tri).subs(Z, x3) == 0 and sp.simplify(tri.subs(Z, x1)) == 1)

    # COCYCLE, generic and on the three degenerate strata (the identity of the torus is None)
    strata = [("generic", {}), ("a*b = identity", {b: -a}), ("b*d = identity", {d: -b}),
              ("a*b*d = identity", {d: -star(a, b)})]
    for label, sub in strata:
        av, bv, dv = a, b.subs(sub), d.subs(sub)
        terms = cocycle_terms(av, bv, dv)
        sym = full_symbol(terms)
        check(f"COCYCLE ({label}): no t-dependent part in the full symbol", not t_part(sym),
              detail=f"{len(terms)} terms, {len(sym)} constant terms")
        vals = {D: rand_q(), a: rand_q(), b: rand_q(), d: rand_q()}
        check(f"COCYCLE ({label}): Bloch-Wigner", bw_sum(terms, {**vals, z1: 0, z2: 0, w1: 0, w2: 0, u: 0}) < 1e-30)


def star2(x, y):
    """The torus law with the identity element written None."""
    if x is None:
        return y
    if y is None:
        return x
    s = sp.simplify(x + y)
    return None if s == 0 else sp.simplify((D + x * y) / s)


def ell2(c):
    return sp.Integer(1) if c is None else t - c


def cocycle_terms(av, bv, dv):
    """beta(a,b) + beta(a*b,d) - beta(b,d) - beta(a,b*d) + [S] + [y] + [H], with beta(identity, .) = 0 and
    S = the split triangle (o, X, Y) on the line through P and l_{a*b*d}, omitted when it degenerates."""
    P = t ** 2 - D
    x = P / (ell2(av) * ell2(bv))
    y = ell2(av) / ell2(dv)
    H = (1 - y) / (1 - x * y)
    ab, bd = star2(av, bv), star2(bv, dv)
    abd = star2(ab, dv)

    def beta(c, e):
        return None if c is None or e is None else P / (ell2(c) * ell2(e))
    terms = [(1, beta(av, bv)), (1, beta(ab, dv)), (-1, beta(bv, dv)), (-1, beta(av, bd))]
    if ab is not None and bd is not None:
        X, Y, o = ell2(ab) * ell2(dv), ell2(av) * ell2(bd), ell2(abd)
        lam, mu = sp.symbols("lam mu")
        sol = sp.solve(sp.Poly(sp.expand(sp.numer(sp.together(X - lam * o - mu * Y))), t).coeffs(), [lam, mu],
                       dict=True)[0]
        S = sp.cancel(sol[lam] * o / X)
        assert degree_in_t(S) == 2
        terms.append((1, S))
    terms += [(1, y), (1, H)]
    return [(n, f) for n, f in terms if f is not None]


if __name__ == "__main__":
    main()
