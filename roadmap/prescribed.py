"""Phase 2: the 22-term search at p = x^2 - (y^3 + 17) with 1 + abc prescribed, and no conic letters.

mordell_weil.py found that every near-instance fails only because 1 + abc has a new prime factor of
degree 2 in x, and it repaired the genus-0 cases by adding conics to the alphabet. Here the factor is
prescribed instead: pick a symbol t over the original alphabet and set c = -t/(ab), so that
1 + abc = 1 - t factors by construction. An instance is kept when U = 1 + (a - 1) b, V = 1 + (b - 1) c,
W = 1 + (c - 1) a, c and all 22 arguments are symbols over the original alphabet.

a ranges over the secant symbols (so every instance touches p); b and t range over the secant
symbols, their x-free quotients (mordell_weil round 1) and the independent symbols of closure_test.py
(products of at most k letters). The instances found are evaluated with Encabulator ranks as before.

Run from the repository root:  .venv/bin/python -B roadmap/prescribed.py [y-values] [k]
"""
from collections import Counter
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import closure_test as CT  # noqa: E402
import encoder2  # noqa: E402
import mordell_weil as M  # noqa: E402

B, P, PRIME = M.B, M.P, M.PRIME


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    P.divisor, B.CONTENT = encoder2.divisor, True
    letters, _, seeds = M.alphabet(count)
    L = {str(f) for f in letters}
    t0 = time.time()
    pool = dict(seeds)
    for a in seeds.values():
        for u in seeds.values():
            b = B.solve(u, a)
            if b is not None and B.symbol(b, L):
                pool.update(B.orbit(b))
    T, _, _ = CT.independent(letters, L, k)
    pool.update(T)
    syms = list(pool.values())
    pairs = [(a, b) for a in seeds.values() for b in syms
             if (u := P.other(a, b))[0] and B.symbol(u, L)]
    print(f"y-values={count} letters={len(L)} (no conics) pool={len(syms)} (a, b) pairs with U a symbol="
          f"{len(pairs)} seconds={time.time() - t0:.0f}", flush=True)
    found, stats, missing, blockers = {}, dict(c=0, degenerate=0, v=0, w=0, complete=0), {}, {}
    for a, b in pairs:
        ab0, ab1 = a[0] * b[0], a[1] * b[1]
        for t in syms:
            c = P.norm(-t[0] * ab1, t[1] * ab0)
            if not c[0] or c[0] == c[1] or not B.symbol(c, L):
                continue
            stats["c"] += 1
            v = P.other(b, c)
            if not v[0] or not B.symbol(v, L):
                continue
            w = P.other(c, a)
            if not w[0]:                      # c = 1 - 1/a: then 1 + abc = U and W = 0 (degenerate)
                stats["degenerate"] += 1
                continue
            stats["v"] += 1
            if not w[0] or not B.symbol(w, L):
                for poly in (w[0], w[1], w[1] - w[0]):
                    for f, _ in poly.factor()[1]:
                        if str(f) not in L and str(-f) not in L:
                            missing.setdefault(str(f), f)
                            blockers[str(f)] = blockers.get(str(f), 0) + 1
                continue
            stats["w"] += 1
            args = [s for _, s in P.rel22(a, b, c) if s != P.unit]
            if all(B.symbol(s, L) for s in args):
                stats["complete"] += 1
                found[P.name(a), P.name(b), P.name(c)] = args
    print(f"survivors: c symbol={stats['c']} degenerate (c = 1 - 1/a)={stats['degenerate']} "
          f"V={stats['v']} W={stats['w']} complete={stats['complete']} "
          f"distinct instances={len(found)} seconds={time.time() - t0:.0f}", flush=True)
    if missing:
        kinds = Counter((f.degrees()[0], M.genus(f) if f.degrees()[0] == 2 else None)
                        for f in missing.values())
        print(f"primes blocking W: {len(missing)}; (degree in x, genus) -> count: {dict(kinds)}; "
              f"blocked V-survivors: {sum(blockers.values())}", flush=True)
    for args in list(found.values())[:2]:
        print("  example:", ", ".join(P.name(s) for s in args)[:400])
    if found:
        M.report("seeds + prescribed instances", M.enlarge(seeds, found))


if __name__ == "__main__":
    main()
