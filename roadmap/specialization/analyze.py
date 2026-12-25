"""Parametrise each stratum's initial degeneration and test its specialised 22-term combination.

For each stratum: solve in_w(I) (h = 1) for three coordinates in terms of three free ones, giving
components of in_w(X).  On each component, form x = sum_{j in Z} eps_j [s_j y^{e_j}] - 3[1], then
  1. reduce formally (identify [f] with [1/f]),
  2. compute the symbol  sum n ((1-f) ^ f) (x) f  in Lambda^2 Q(params)^x (x) Q(params)^x, over Q,
  3. evaluate Zagier's single-valued trilogarithm at random complex points.
Writes analysis.json.
"""
import itertools
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent
a, b, c, u, v, w = SYMS = sp.symbols("a b c u v w")
NAMES = ["a", "b", "c", "u", "v", "w"]
mp.mp.dps = 40


def ideal_gens(strs):
    h = sp.Symbol("h")
    loc = {n: s for n, s in zip(NAMES, SYMS)}
    loc["h"] = h
    out = []
    for g in strs:
        p = sp.sympify(g.replace("^", "**"), locals=loc).subs(h, 1)
        p = sp.factor(p)
        # strip monomial factors (we live in the torus)
        num = sp.factor_list(sp.numer(sp.together(p)))
        keep = sp.Integer(1)
        for f, e in num[1]:
            if f.free_symbols and not (len(f.free_symbols) == 1 and sp.Poly(f).is_monomial):
                keep *= f ** e
        if keep == 1:
            return [sp.Integer(1)]     # a monomial generator: no points in the torus
        out.append(sp.expand(keep))
    return out


def components(gens):
    """Try free triples; return list of (free, solution dict) covering in_w(X) in the torus."""
    best = None
    for free in itertools.combinations(SYMS, 3):
        dep = [s for s in SYMS if s not in free]
        try:
            sols = sp.solve(gens, dep, dict=True)
        except Exception:
            continue
        if not sols:
            continue
        ok = []
        for sol in sols:
            if set(sol) != set(dep):
                break
            if any(sp.simplify(sol[d]) == 0 for d in dep):
                continue   # leaves the torus
            if any(e.has(sp.I) or any(isinstance(x, sp.Pow) and not x.exp.is_integer for x in sp.preorder_traversal(e)) for e in sol.values()):
                break
            # check every generator vanishes
            if all(sp.simplify(g.subs(sol)) == 0 for g in gens):
                ok.append(sol)
        else:
            if ok and (best is None or len(ok) < len(best[1])):
                best = (free, ok)
                if len(ok) == 1:
                    return [best]
    return [best] if best else []


def normal(expr):
    """Canonical rational function; returns (num, den) as factored sympy exprs with sign normalised."""
    return sp.factor(sp.cancel(sp.together(expr)))


def canon_key(f):
    """Key for [f] up to inversion: the srepr of the lexicographically smaller of f and 1/f."""
    f1 = sp.factor(sp.cancel(f))
    f2 = sp.factor(sp.cancel(1 / f))
    s1, s2 = sp.srepr(f1), sp.srepr(f2)
    return (f1, s1) if s1 <= s2 else (f2, s2)


def factor_vector(f):
    """Q-valued exponent vector of f over irreducible factors (constants: prime factorisation, sign dropped)."""
    vec = defaultdict(int)
    f = sp.cancel(sp.together(f))
    n, d = sp.fraction(f)
    for part, sgn in ((n, 1), (d, -1)):
        cst, facs = sp.factor_list(sp.expand(part))
        cst = sp.Rational(cst)
        for pr, e in sp.factorint(abs(cst.p)).items():
            vec[("p", pr)] += sgn * e
        for pr, e in sp.factorint(abs(cst.q)).items():
            vec[("p", pr)] -= sgn * e
        for g, e in facs:
            g = sp.Poly(g, *SYMS)
            # normalise sign: leading coefficient positive
            if g.LC() < 0:
                g = -g
            vec[("f", str(g.as_expr()))] += sgn * e
    return {k: v for k, v in vec.items() if v}


def symbol(terms):
    """sum n ((1-f) ^ f) (x) f as a dict over (x, y, z) basis triples with x < y (antisymmetrised)."""
    out = defaultdict(int)
    for n, f in terms:
        if f == 1:
            continue
        A = factor_vector(1 - f)
        B = factor_vector(f)
        for (p, x), (q, y), (r, z) in itertools.product(A.items(), B.items(), B.items()):
            if p == q:
                continue
            k = n * x * y * z
            if p < q:
                out[(p, q, r)] += k
            else:
                out[(q, p, r)] -= k
    return {k: v for k, v in out.items() if v}


def L3(z):
    z = mp.mpc(z)
    if z == 1:
        return mp.zeta(3)
    lz = mp.log(abs(z))
    return mp.re(mp.polylog(3, z) - lz * mp.polylog(2, z) + lz ** 2 / 3 * mp.polylog(1, z))


def numeric(terms, free, trials=4):
    worst = 0
    for _ in range(trials):
        pt = {s: sp.Rational(random.randint(-90, 90), random.randint(1, 30)) + sp.I * sp.Rational(random.randint(-90, 90), random.randint(1, 30)) for s in free}
        tot = mp.mpf(0)
        for n, f in terms:
            val = sp.N(f.subs(pt), 60)
            re_, im_ = sp.re(val), sp.im(val)
            if val == 0:
                return None
            tot += n * L3(mp.mpc(mp.mpf(str(re_)), mp.mpf(str(im_))))
        worst = max(worst, abs(tot))
    return float(worst)


def main():
    random.seed(20261225)
    data = json.loads((HERE / "strata.json").read_text())
    args = data["args"]
    results = []
    which = sys.argv[1:]
    for idx, st in enumerate(data["strata"]):
        if which and str(idx) not in which:
            continue
        gens = ideal_gens(st["initial"])
        comps = components(gens)
        entry = {"index": idx, "cone": st["cone"], "w": st["w"], "Z": st["Z"], "components": []}
        if not comps:
            entry["error"] = "no parametrisation"
            results.append(entry)
            print(idx, st["cone"], "NO PARAMETRISATION", gens, flush=True)
            continue
        free, sols = comps[0]
        for sol in sols:
            env = dict(sol)
            for s in free:
                env[s] = s
            terms = []
            for j in st["Z"]:
                coef, sgn, e = args[j]
                f = sgn * sp.Mul(*[env[SYMS[k]] ** e[k] for k in range(6)])
                terms.append((coef, sp.cancel(f)))
            terms.append((-3, sp.Integer(1)))
            # formal reduction up to inversion
            red = defaultdict(int)
            rep = {}
            for n, f in terms:
                f0, key = canon_key(f)
                red[key] += n
                rep[key] = f0
            reduced = [(n, rep[k]) for k, n in red.items() if n]
            sym = symbol(reduced)
            num = numeric(reduced, free) if reduced else 0.0
            entry["components"].append({
                "free": [str(s) for s in free],
                "solution": {str(k): str(sp.factor(v)) for k, v in sol.items()},
                "reduced": [[n, str(f)] for n, f in reduced],
                "symbol_zero": not sym,
                "L3": num,
            })
            print(idx, st["cone"], len(st["Z"]), "terms", len(reduced), "symbol0", not sym, "L3", num, flush=True)
        results.append(entry)
    out = HERE / ("analysis.json" if not which else "analysis-part.json")
    out.write_text(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
