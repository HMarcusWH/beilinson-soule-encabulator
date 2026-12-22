"""The anti-invariant test at a genus-one prime p = x^2 - f(y), with odd seeds and no rational points.

Every Phase 2 list (mordell_weil.py, closure_test.py) consists of symbols fixed by sigma: x -> -x, so it
lives in R(x^2), where p is a split prime (anti_invariant.py measures zero anti-invariant directions).
Odd seeds fix this. For u, v in R with u + v != 0,

    s_{u,v} = p / ((x - u)(x - v)),    1 - s_{u,v} = (f + uv - (u + v) x) / ((x - u)(x - v)),

so s_{u,v} touches p, its complement has only a split prime besides lines, and sigma(s_{u,v}) = s_{-u,-v}
is a different symbol. No rational point of E is used.

The list: odd seeds for u, v from a small set of polynomials, closed under sigma and the anharmonic
orbit, then enlarged by the 22-term instances the backward search finds (a from the seeds, U, V from the
candidates), keeping only harmless factors (x-free, linear in x, p, and with --conics genus-0 conics).
Reported with Encabulator ranks: the total gap, and the anti-invariant closed directions needing p
with the rank of the anti-symmetrized three-term and all relations on the p-rows.

Run from the repository root:  .venv/bin/python -B roadmap/odd_test.py CURVE [--u N] [--conics]
"""
from itertools import combinations
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anti_invariant as AI  # noqa: E402
import closure_test as CT  # noqa: E402
import encoder2  # noqa: E402
import rank_free as RF  # noqa: E402

M, B, P = RF.M, RF.B, RF.P
x, y = P.x, P.y
U_VALUES = [0 * y, 0 * y + 1, 0 * y - 1, 0 * y + 2, y, y + 1, -y, y - 1, 2 * y + 1, 0 * y + 3]


def main():
    curve = sys.argv[1]
    n_u = int(sys.argv[sys.argv.index("--u") + 1]) if "--u" in sys.argv else 5
    conics = "--conics" in sys.argv
    P.divisor, B.CONTENT = encoder2.divisor, True
    f = RF.CURVES[curve]
    prime = x**2 - f
    M.PRIME = prime
    us = U_VALUES[:n_u]
    adm = RF.Admissible(prime, conics, True, set())
    B.over = adm.over
    B._known.clear()
    seeds = {}
    for u, v in combinations(us + [-w for w in us if w != 0], 2):
        if u + v == 0:
            continue
        t = P.norm(prime, (x - u) * (x - v))
        assert B.symbol(t, set()), P.name(t)
        seeds.update(B.orbit(t))
    t0 = time.time()
    cand = dict(seeds)
    for a in list(seeds.values()):
        for w in list(seeds.values()):
            b = B.solve(w, a)
            if b is not None and B.symbol(b, set()):
                cand.update(B.orbit(b))
    if "--search" in sys.argv:
        pairs, found, hits, _ = B.search(cand, set(), prime, starts=list(seeds.values()))
    else:
        found, hits = {}, {}
    print(f"curve={curve} f={f} u-values={len(us)} odd seeds={len(seeds)} candidates={len(cand)} "
          f"instances={len(found)} touching_p={len(hits)} seconds={time.time() - t0:.0f}", flush=True)
    lists = [("seeds", {}), ("seeds + instances at p", hits)]
    if "--k" in sys.argv:                          # odd independent symbols: products of <= k letters
        k = int(sys.argv[sys.argv.index("--k") + 1])
        CT.CURVE, CT.PRIME = f, prime
        base = []
        for u in us + [-w for w in us]:
            if all(str(x - u) != str(g) for g in base):
                base.append(x - u)
        base += [y, y + 1, y - 1]
        t1 = time.time()
        T, tried, coll = CT.independent(base, set(), k)
        print(f"  independent (k={k}, {len(base)} letters): symbols={len(T)} pairs tried={tried} "
              f"seconds={time.time() - t1:.0f}", flush=True)
        lists.append((f"seeds + independent k={k}", T))
    if "--cand" in sys.argv:                       # round-1 solved symbols b = (U - 1)/(a - 1)
        lists.append(("seeds + round-1 candidates", {"_flat": cand}))
    for name, extra in lists:
        if "_flat" in extra:
            E = dict(extra["_flat"])
        elif name.startswith("seeds + independent"):
            E = {**seeds, **extra}
        else:
            E = M.enlarge(seeds, extra)
        for t in list(E.values()):
            E.update(B.orbit(AI.sigma(t)))
        t0 = time.time()
        odd = AI.split(E, prime)
        print(f"  {name}: " + " ".join(f"{a}={b}" for a, b in odd.items()) + f" seconds={time.time() - t0:.0f}",
              flush=True)


if __name__ == "__main__":
    main()
