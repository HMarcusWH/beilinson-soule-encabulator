"""Rank-free 22-term search at a genus-one prime p = x^2 - f(y) over Q(y)(x).

For any polynomial u(y),

    t_u = p / ((x - u)(x + u)),    1 - t_u = (f - u^2) / ((x - u)(x + u)),

is a symbol touching p: f - u^2 involves y only, so it is a constant of R = Q(y), whatever its
factorization. No rational point of E: x^2 = f(y) is needed (mordell_weil.py used secants through
rational points, which made f - u^2 split into linear factors).

A factor is harmless when it is free of x (a constant of R), linear in x (a split prime, residue field R),
p itself, or, with --conics, of degree 2 in x and genus 0 (residue field rational over a quadratic
extension of Q, so K4^(2) vanishes by transfer, Theorem 10.8 of KRS and Borel). Any other prime of
degree 2 in x and genus >= 1 is a new open prime and blocks the instance.

Search, as in mordell_weil.py: a ranges over the seed symbols t_u (and their orbits), b = (U - 1)/(a - 1)
and c = (V - 1)/(b - 1) are solved exactly for U, V in the candidate list (seeds and their x-free
quotients), and an instance is kept when all 22 arguments are harmless symbols. Near-instances (a, b, c,
W symbols) are classified by the primes that block them. Instances found are evaluated with Encabulator
ranks (backward.evaluate).

Run from the repository root:
  .venv/bin/python -B roadmap/rank_free.py CURVE [--conics] [--split] [--u N]
CURVE is one of: seven (x^2 = y^3 + 7, no affine rational points), torsion (x^2 = y^3 - y, rank 0),
seventeen (x^2 = y^3 + 17, rank 2).
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import encoder2  # noqa: E402
import mordell_weil as M  # noqa: E402

B, P, N = M.B, M.P, M.N
x, y = P.x, P.y
CURVES = {"seven": y**3 + 7, "torsion": y**3 - y, "seventeen": y**3 + 17,
          "line": y, "pointless": -y**2 - 1,                # genus-0 controls: K4^(2) of the residue field is 0
          "nodal": y**3 + y**2, "cusp": y**3}             # genus-0 cubics: same degree as E, rational points
U_GRID = [(0, 1), (0, 2), (1, 0), (1, 1), (1, -1), (-1, 1), (2, 1), (1, 2), (2, -1), (Fraction(1, 2), 1),
          (0, 3), (3, 1)]                                   # u = m y + k


def line(m, k):
    """Primitive integer form of x - (m y + k)."""
    m, k = Fraction(m), Fraction(k)
    d = m.denominator * k.denominator
    poly = d * x - int(m * d) * y - int(k * d)
    c = poly.content()
    return poly // c


class Admissible:
    """Factor test: x-free, linear in x, p, or (optionally) a genus-0 conic; cached by string."""

    def __init__(self, prime, conics, split, letters):
        self.prime, self.conics, self.split, self.letters = str(prime), conics, split, letters
        self.cache, self.blocked = {}, Counter()

    def factor_ok(self, f):
        s = str(f)
        if s not in self.cache:
            dx = f.degrees()[0]
            if dx == 0 or s == self.prime or s in self.letters or str(-f) in self.letters:
                kind = None
            elif dx == 1:
                kind = None if self.split else ("split", 1)
            elif dx == 2:
                g = M.genus(f)
                even = all(m[0] % 2 == 0 for m in f.monoms())          # sigma-stable: f = q(x^2), q linear
                kind = None if (g == 0 and self.conics) else ("x^2 even" if even else "x^2 swapped", g)
            else:
                kind = ("x^%d" % dx, None)
            self.cache[s] = kind
        return self.cache[s]

    def over(self, poly, _letters=None):
        s = str(poly)
        if s not in B._known:
            B._known[s] = all(self.factor_ok(f) is None for f, _ in poly.factor()[1])
        return B._known[s]

    def blockers(self, t):
        out = set()
        for poly in (t[0], t[1], t[1] - t[0]):
            for f, _ in poly.factor()[1]:
                k = self.factor_ok(f)
                if k is not None:
                    out.add((str(f), k))
        return out


def run(curve, conics, split, n_u, log=print):
    P.divisor, B.CONTENT = encoder2.divisor, True
    f = CURVES[curve]
    prime = x**2 - f
    M.PRIME = prime
    us = U_GRID[:n_u]
    letters = {str(line(m, k)) for m, k in us} | {str(line(-Fraction(m), -Fraction(k))) for m, k in us}
    adm = Admissible(prime, conics, split, letters)
    B.over = adm.over
    B._known.clear()
    seeds = {}
    for m, k in us:
        ell, mirror = line(m, k), line(-Fraction(m), -Fraction(k))
        d = ell.coeffs()[0]                                    # coefficient of x
        t = P.norm(d * d * prime, ell * mirror)
        assert B.symbol(t, letters), P.name(t)
        seeds.update(B.orbit(t))
    t0 = time.time()
    cand = dict(seeds)
    for a in seeds.values():
        for u in seeds.values():
            b = B.solve(u, a)
            if b is not None and B.symbol(b, letters):
                cand.update(B.orbit(b))
    starts = list(seeds.values())
    pairs, found, hits, _ = B.search(cand, letters, prime, starts=starts)
    # Near-instances: a, b, c, W symbols; classify what blocks the remaining arguments.
    near, kinds = 0, Counter()
    for a in starts:
        for u in cand.values():
            b = B.solve(u, a)
            if b is None or not B.symbol(b, letters):
                continue
            for v in cand.values():
                c = B.solve(v, b)
                if c is None or not B.symbol(c, letters):
                    continue
                w = P.other(c, a)
                if not w[0] or not B.symbol(w, letters):
                    continue
                block = set()
                for _, t in P.rel22(a, b, c):
                    if t != P.unit and t[0] and t[0] != t[1]:
                        block |= adm.blockers(t)
                if block:
                    near += 1
                    kinds[tuple(sorted(k for _, k in block))] += 1
    log(f"curve={curve} f={f} conics={conics} split={split} u-values={len(us)} seeds={len(seeds)} "
        f"candidates={len(cand)} instances={len(found)} touching_p={len(hits)} blocked near-instances={near} "
        f"seconds={time.time() - t0:.0f}")
    if kinds:
        log("  blocked by (kind, genus): " + ", ".join(f"{k}: {n}" for k, n in kinds.most_common(6)))
    return seeds, cand, found, hits


def main():
    curve = sys.argv[1]
    conics, split = "--conics" in sys.argv, "--split" in sys.argv
    n_u = int(sys.argv[sys.argv.index("--u") + 1]) if "--u" in sys.argv else 6
    seeds, _, _, hits = run(curve, conics, split, n_u, log=lambda m: print(m, flush=True))
    for args in list(hits.values())[:2]:
        print("  example:", ", ".join(P.name(s) for s in args)[:400])
    if hits:
        M.report("seeds + instances at p", M.enlarge(seeds, hits))


if __name__ == "__main__":
    main()
