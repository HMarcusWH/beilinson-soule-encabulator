"""Phase 2: an independent closure test at the genus-one prime p = x^2 - (y^3 + 17).

mordell_weil.py builds its symbol list from the arguments of the 22-term instances it finds, so a gap
of 0 there could not have come out otherwise. This test builds symbols touching p without looking at
any relation and asks whether the same relations still span every closed combination.

Generator: for products A, C of at most k letters (p excluded, coprime), A = mu C modulo p exactly when
their normal forms in Q[E] = Q[x, y]/(p) are proportional. Then B = gamma A - alpha C is divisible by
p, and t = gamma A / B is a symbol when B / p factors over the alphabet (1 - t = -alpha C / B).
Normal forms are bucketed, so only colliding pairs are tried. Every symbol touching p has, up to
1/t and 1 - t, this shape with some k.

Lists, each evaluated with Encabulator ranks (backward.evaluate):
  T      the independent symbols and their anharmonic orbits;
  F      the seeds plus the arguments of the 22-term instances at p (mordell_weil.py);
  G      generic symbols without p: encoder 2's build2 at polynomial degree <= depth on the same
         alphabet, so that closed combinations can mix p-symbols with split and conic symbols;
  F + T, F + T + G  the unions. Directions that need T or G are the test.

Run from the repository root:  .venv/bin/python -B roadmap/closure_test.py [y-values] [k] [depth]
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import encoder2  # noqa: E402
import mordell_weil as M  # noqa: E402

B, P, PRIME, x, y = M.B, M.P, M.PRIME, M.x, M.y
CURVE = y**3 + 17                                   # x^2 = CURVE on p


def normal_form(poly):
    """The representative of poly modulo p of degree at most 1 in x."""
    out = 0 * x
    for (ex, ey, ez), c in zip(poly.monoms(), poly.coeffs()):
        out += c * y**ey * CURVE**(ex // 2) * x**(ex % 2)
    return out


def split(poly):
    """(primitive part with positive leading coefficient as a key, signed integer content)."""
    c = poly.content()
    pp = poly // c
    if pp.leading_coefficient() < 0:
        pp, c = -pp, -c
    return str(pp), int(c)


def independent(letters, L, k):
    base = [f for f in letters if str(f) != str(PRIME)]
    buckets = defaultdict(list)
    for size in range(k + 1):
        for combo in combinations_with_replacement(range(len(base)), size):
            A = 1 + 0 * x
            for i in combo:
                A *= base[i]
            key, alpha = split(normal_form(A))
            buckets[key].append((set(combo), A, alpha))
    out, tried = {}, 0
    for group in buckets.values():
        for (sa, A, alpha), (sc, C, gamma) in combinations(group, 2):
            if sa & sc:
                continue
            tried += 1
            t = P.norm(gamma * A, gamma * A - alpha * C)
            if B.symbol(t, L) and N_touches(t):
                out.update(B.orbit(t))
    return out, tried, sum(len(g) > 1 for g in buckets.values())


def N_touches(t):
    return M.N.touches(t, PRIME)


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    depth = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    letters, L, seeds, _, hits = M.setup(count, log=lambda m: print(m, flush=True))
    t0 = time.time()
    T, tried, collisions = independent(letters, L, k)
    F = M.enlarge(seeds, hits)
    fresh = {n: t for n, t in T.items() if n not in F}
    print(f"independent symbols: products of <= {k} letters, colliding buckets={collisions}, "
          f"pairs tried={tried}, symbols (orbits)={len(T)}, not in F={len(fresh)}, "
          f"seconds={time.time() - t0:.0f}", flush=True)
    for t in list(fresh.values())[:3]:
        print("  example:", P.name(t)[:200])
    M.report("T alone", T)
    M.report("F", F)
    M.report("F + T", {**F, **T})
    if depth:
        t0 = time.time()
        G = encoder2.build2(depth, [f for f in letters if str(f) != str(PRIME)])
        print(f"generic symbols without p, degree <= {depth}: {len(G)} (orbits), "
              f"seconds={time.time() - t0:.0f}", flush=True)
        M.report("F + T + G", {**F, **T, **G})


if __name__ == "__main__":
    main()
