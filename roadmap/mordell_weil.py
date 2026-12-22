"""Phase 2: a Mordell-Weil alphabet for the genus-one prime p = x^2 - (y^3 + 17), searched backwards.

On E: x^2 = y^3 + 17, a secant x = u(y) through rational points P, Q meets E again at a rational
point R, so for the primitive line l = D (x - u) and its mirror l' = D (x + u)

    l l' = D^2 p - D^2 (y - y_P)(y - y_Q)(y - y_R),

and t = l l' / (D^2 p) is a symbol touching p. Two such symbols give an x-free solution
b = (U - 1)/(a - 1) whose complement needs the letters of u_1 - u_2 and u_1 + u_2. This script builds
the alphabet from the points (secant letters, their mirrors, every needed linear y-letter), seeds the
search with the secant symbols, runs the backward 22-term search of backward.py with encoder 2 and
evaluates the enlarged list with Encabulator ranks.

Every near-instance (a, b, c, U, V, W all symbols) fails in the same seven slots, each time because a
complement has one irreducible factor of degree 2 in x: a new non-split prime. When that prime has
genus 0 (a conic), its residue field has K4^(2) = 0, so the script adds it as a letter and keeps the
completed instance. Near-instances that need a prime of genus 1 or more are counted, not used.

Run from the repository root:  .venv/bin/python -B roadmap/mordell_weil.py [number of y-values] [--manifest FILE]
The integral points come from curves.py; --manifest writes the backward search's manifest (backward.py).
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import gcd, isqrt
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backward as B  # noqa: E402
import curves  # noqa: E402
import encoder2  # noqa: E402

N, P = B.N, B.P
x, y = P.x, P.y
PRIME = x**2 - y**3 - 17
# x-coordinates on y^2 = x^3 + 17 in the usual notation: -2, -1, 2, 4, 8, 43, 52
YS = [int(y) for y, x in curves.Curve(0, 17).integral_points(100) if x > 0]


def points(count):
    out = []
    for v in YS[:count]:
        s = isqrt(v**3 + 17)
        assert s * s == v**3 + 17
        out += [(Fraction(v), Fraction(s)), (Fraction(v), Fraction(-s))]
    return out


def line(m, k):
    """Primitive integer form of x - (m y + k) with positive x coefficient."""
    d = m.denominator * k.denominator // gcd(m.denominator, k.denominator)
    a, b, c = d, int(m * d), int(k * d)
    g = gcd(gcd(a, b), c)
    return (a // g) * x - (b // g) * y - (c // g)


def alphabet(count):
    pts = points(count)
    secants = {}
    for (y1, x1), (y2, x2) in combinations(pts, 2):
        if y1 != y2:
            m = (x2 - x1) / (y2 - y1)
            secants[(m, x1 - m * y1)] = (y1, y2, m * m - y1 - y2)
    letters, ylet = {str(PRIME): PRIME}, set()
    for (m, k), roots in secants.items():
        letters[str(line(m, k))] = line(m, k)
        ylet.update(roots)
    for (m1, k1), (m2, k2) in combinations(secants, 2):
        for s in (1, -1):
            if m1 + s * m2 != 0:
                ylet.add(-(k1 + s * k2) / (m1 + s * m2))
    for r in ylet:
        letters[str(r.denominator * y - r.numerator)] = r.denominator * y - r.numerator
    seeds = {}
    for (m, k) in secants:
        ell, mirror = line(m, k), line(-m, -k)
        d = ell.coeffs()[0]                                    # coefficient of x
        t = P.norm(ell * mirror, d * d * PRIME)
        seeds.update(B.orbit(t))
    return [letters[k] for k in sorted(letters)], secants, seeds


def genus(q):
    """Genus of q(x, y) = 0 for q of degree 2 in x, as a double cover of the y-line."""
    co = [0 * x, 0 * x, 0 * x]
    for (ex, ey, _), c in zip(q.monoms(), q.coeffs()):
        co[ex] += c * y**ey
    d = co[1] * co[1] - 4 * co[2] * co[0]
    odd = sum(f.total_degree() for f, e in d.factor()[1] if e % 2)
    return (odd + d.total_degree() % 2) // 2 - 1


def near(candidates, starts, L):
    """Near-instances and the primes outside the alphabet that each one needs."""
    out = []
    for a in starts:
        for u in candidates:
            b = B.solve(u, a)
            if b is None or not B.symbol(b, L):
                continue
            for v in candidates:
                c = B.solve(v, b)
                if c is None or not B.symbol(c, L):
                    continue
                w = P.other(c, a)
                if not w[0] or not B.symbol(w, L):
                    continue
                need = {}
                for _, t in P.rel22(a, b, c):
                    for poly in (t[0], t[1], t[1] - t[0]):
                        for f, _ in poly.factor()[1]:
                            if str(f) not in L and str(-f) not in L:
                                need[str(f if f.leading_coefficient() > 0 else -f)] = f
                out.append(need)
    return out


def setup(count, log=print):
    """Alphabet (with the completing conics), seed symbols, candidates and the 22-term instances at p."""
    P.divisor, B.CONTENT = encoder2.divisor, True
    letters, secants, seeds = alphabet(count)
    L = {str(f) for f in letters}
    bad = [P.name(t) for t in seeds.values() if not B.symbol(t, L)]
    assert not bad, bad[:3]
    t0 = time.time()
    # Round 1: x-free solutions b = (U - 1)/(a - 1) for pairs of secant symbols.
    candidates = dict(seeds)
    for a in seeds.values():
        for u in seeds.values():
            b = B.solve(u, a)
            if b is not None and B.symbol(b, L):
                candidates.update(B.orbit(b))
    # Round 2: near-instances with a a secant symbol (so every instance touches p), U and V from the
    # candidates. Round 3: add the genus-0 primes that complete them as letters, then search again.
    starts = list(seeds.values())
    needs = near(list(candidates.values()), starts, L)
    genera = {}
    for need in needs:
        for k, f in need.items():
            genera.setdefault(k, (genus(f), f))
    pattern = Counter(tuple(sorted(genera[k][0] for k in need)) for need in needs)
    conics = {k: f for k, (g, f) in genera.items() if g == 0}
    log(f"near-instances={len(needs)} by genus of the primes they need: {dict(pattern)} "
        f"conics added={len(conics)}")
    L |= set(conics)
    B._known.clear()                                          # factor verdicts depend on L
    pairs, found, hits, _ = B.search(candidates, L, PRIME, starts=starts)
    log(f"y-values={count} points={2 * count} secants={len(secants)} letters={len(L)} "
        f"seed symbols={len(seeds)} candidates={len(candidates)} solved_pairs={pairs} "
        f"instances={len(found)} touching_p={len(hits)} seconds={time.time() - t0:.0f}")
    alphabet_polys = letters + list(conics.values())
    return alphabet_polys, L, seeds, candidates, hits


def enlarge(base, instances):
    F = dict(base)
    for args in instances.values():
        for t in args:
            F.update(B.orbit(t))
    return F


def report(name, F):
    t0 = time.time()
    row = B.evaluate(F, PRIME)
    print(f"  {name}: " + " ".join(f"{k}={v}" for k, v in row.items()) +
          f" seconds={time.time() - t0:.0f}", flush=True)
    return row


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--manifest" in sys.argv:
        out = sys.argv[sys.argv.index("--manifest") + 1]
        args.remove(out)
    count = int(args[0]) if args else 4
    _, _, seeds, _, hits = setup(count, log=lambda m: print(m, flush=True))
    if "--manifest" in sys.argv:
        record = B.manifest(f"Mordell-Weil secants x^2-(y^3+17), {count} y-values", None, 2)
        Path(out).write_text(json.dumps(record, indent=1) + "\n")
        print(f"  manifest: {record['result']}; instances {record['instances']['sha256'][:12]}", flush=True)
    for args in list(hits.values())[:2]:
        print("  example:", ", ".join(P.name(t) for t in args)[:400])
    report("seeds", seeds)
    report("seeds + instances at p", enlarge(seeds, hits))


if __name__ == "__main__":
    main()
