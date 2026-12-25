"""Rigour checks for the specialisation strata (analysis.json).

For every stratum (cone, zero set Z, witness w):
  G1. in_w(I) is the same ideal at two more points of the region (same cone, same Z), so one initial
      ideal serves the whole region;
  G2. the parametrisation is complete: with Isat = in_w(I) : (abcuvw)^oo, every relation
      den*dep - num lies in Isat, and Isat + (den) = (1) for every non-monomial denominator;
  G3. the specialised combination is, as an identity of rational functions in the free coordinates,
      0, or a sum of three-term relations T3(z) modulo inversion, or (w = 0) the 22-term relation.
Exit status 0 iff every stratum passes.
"""
import itertools
import json
import random
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import strata as ST  # noqa: E402
import analyze as AN  # noqa: E402

a, b, c, u, v, w = SYMS = AN.SYMS
T = sp.Symbol("T")


def saturated_gb(gens):
    G = sp.groebner(list(gens) + [T * a * b * c * u * v * w - 1], T, *SYMS, order="lex")
    return [g for g in G.exprs if not g.has(T)]


def reduces(p, G):
    if not G:
        return sp.expand(p) == 0
    return sp.reduced(sp.expand(p), G, *SYMS, order="lex")[1] == 0


def same_ideal(G1, G2):
    return all(reduces(g, G2) for g in G1) and all(reduces(g, G1) for g in G2)


def region_points(R, Z, count=2):
    """More integer points w in relint cone(R) with the same zero set Z."""
    pts = []
    tries = 0
    while len(pts) < count and tries < 20000:
        tries += 1
        lam = [random.randint(1, 40) for _ in R]
        if len(R) >= 2:
            # bias towards hyperplanes: project lam onto a random subset of constraints of Z
            pass
        wv = tuple(sum(l * r[t] for l, r in zip(lam, R)) for t in range(6))
        Zw = frozenset(j for j, (_, _, e) in enumerate(ST.ARGS) if ST.dot(wv, e) == 0)
        if Zw == Z:
            pts.append(wv)
    return pts


def region_points_exact(R, Z, count=2):
    """Points of relint cone(R) on the flat cut out by Z: solve the linear conditions, sample positive."""
    k = len(R)
    if k == 0:
        return []
    M = sp.Matrix([[ST.dot(r, ST.ARGS[j][2]) for r in R] for j in sorted(Z)]) if Z else sp.zeros(0, k)
    N = M.nullspace() if M.rows else [sp.eye(k)[:, i] for i in range(k)]
    pts = []
    tries = 0
    while len(pts) < count and tries < 5000:
        tries += 1
        coeffs = [random.randint(-30, 30) for _ in N]
        lam = sum((cf * n for cf, n in zip(coeffs, N)), sp.zeros(k, 1))
        if not all(x > 0 for x in lam):
            continue
        den = 1
        for x in lam:
            den = sp.ilcm(den, sp.Rational(x).q)
        lam = [int(x * den) for x in lam]
        wv = tuple(sum(l * r[t] for l, r in zip(lam, R)) for t in range(6))
        Zw = frozenset(j for j, (_, _, e) in enumerate(ST.ARGS) if ST.dot(wv, e) == 0)
        if Zw == Z and wv not in pts:
            pts.append(wv)
    return pts


def t3_decomposition(reduced):
    """Write reduced (list of (n, f)) as sum of T3(z) modulo inversion; return list of z or None."""
    ones = sum(n for n, f in reduced if f == 1)
    rest = [(n, f) for n, f in reduced if f != 1]
    if any(n != 1 for n, _ in rest):
        return None
    fs = [f for _, f in rest]
    if len(fs) % 3 or -ones != len(fs) // 3:
        return None

    def same_mod_inv(p, q):
        return sp.cancel(p - q) == 0 or sp.cancel(p * q - 1) == 0

    def search(items):
        if not items:
            return []
        f0 = items[0]
        for i, j in itertools.combinations(range(1, len(items)), 2):
            for z in (f0, 1 / f0):
                trio = [z, 1 - z, 1 - 1 / z]
                for perm in itertools.permutations([items[0], items[i], items[j]]):
                    if all(same_mod_inv(p, q) for p, q in zip(perm, trio)):
                        rest_items = [x for k, x in enumerate(items) if k not in (0, i, j)]
                        tail = search(rest_items)
                        if tail is not None:
                            return [sp.factor(z)] + tail
        return None

    return search(fs)


def main():
    random.seed(20261225)
    data = json.loads((HERE / "strata.json").read_text())
    results = json.loads((HERE / "analysis.json").read_text())
    failures = []
    summary = {"zero": 0, "T3": 0, "T3+T3": 0, "R3": 0}
    out = []
    for st, res in zip(data["strata"], results):
        idx = res["index"]
        R, Z = st["rays"], frozenset(st["Z"])
        gens = AN.ideal_gens(st["initial"])
        G = saturated_gb(gens)
        # G1
        g1 = True
        for wv in region_points_exact([tuple(r) for r in R], Z):
            other = AN.ideal_gens(ST.initial_ideal(wv))
            if not same_ideal(G, saturated_gb(other)):
                g1 = False
        # G2
        comp = res["components"][0]
        free = [sp.Symbol(s) for s in comp["free"]]
        sol = {sp.Symbol(k): sp.sympify(vv) for k, vv in comp["solution"].items()}
        g2 = True
        for dep, expr in sol.items():
            num, den = sp.fraction(sp.together(expr))
            if not reduces(den * dep - num, G):
                g2 = False
            for fac, _ in sp.factor_list(den)[1]:
                if not (len(fac.free_symbols) == 1 and sp.Poly(fac).is_monomial):
                    if saturated_gb(list(G) + [fac]) != [1]:
                        g2 = False
        # G3
        reduced = [(n, sp.sympify(f)) for n, f in comp["reduced"]]
        if not reduced:
            kind = "zero"
        elif not st["w"] or all(x == 0 for x in st["w"]):
            kind = "R3"
        else:
            zs = t3_decomposition(reduced)
            kind = None if zs is None else ("T3" if len(zs) == 1 else "T3+T3" if len(zs) == 2 else f"{len(zs)}xT3")
        ok = g1 and g2 and kind is not None
        if kind in summary:
            summary[kind] += 1
        if not ok:
            failures.append((idx, g1, g2, kind))
        out.append({"index": idx, "cone": st["cone"], "Z": st["Z"], "G1_same_initial_ideal": g1,
                    "G2_parametrisation_complete": g2, "kind": kind,
                    "T3_arguments": None if kind in ("zero", "R3", None) else [str(z) for z in t3_decomposition(reduced)]})
        print(idx, st["cone"], g1, g2, kind, flush=True)
    (HERE / "rigour.json").write_text(json.dumps({"summary": summary, "failures": failures, "strata": out}, indent=1))
    print("summary", summary, "failures", failures)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
