"""Grow the anti-invariant lists at p = x^2 - f(y), with ranks from the Encabulator core.

The informative part of (G3) at p is anti-invariant under sigma: x -> -x (main document §25). This
script grows sigma-stable lists from the odd seeds s_{u,v} = p/((x - u)(x - v)) and measures:

    pairs      swapped pairs {g, sigma g}; the anti-invariant space has basis e_g - e_{sigma g}
    closed     dim ker J^- (anti-invariant closed directions)
    rels       rank of the anti-symmetrized relations (inversion, three-term, 22-term)
    gap        closed - rels
    need_p     closed directions needing p (closed minus closed on the pairs avoiding p)
    p3, pall   rank of three-term / all anti-symmetrized relations on the p-coordinates
    n22        22-term relations among the list (and how many touch p)

Scaling. Ranks are computed by `re2-srank`, which streams sparse rows into Encabulator 2's
integer-lattice SolutionModule with the swapped pairs as columns (at most 4,096). Memory is O(pairs^2).
Each rank is the larger of the ranks modulo 2^61 - 1 and 10^9 + 7, a lower bound on the rational rank.
Every relation column is checked exactly to lie in ker J. A reported gap of 0 is therefore exact; other
counts are exact with high probability. The 22-term graph {(a, b): 1 + (a - 1) b in the list} is found by
a random linear hash of divisors, D(1 - U) = D(1 - a) + D(b), and every hit is confirmed exactly.

Run from the repository root:
  .venv/bin/python -B roadmap/odd_grow.py CURVE --u N [--rounds R] [--deg2] [--mix] [--cap C]
"""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from pathlib import Path
import random
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anti_invariant as AI  # noqa: E402
import encoder2  # noqa: E402
import rank_free as RF  # noqa: E402

M, B, P, N = RF.M, RF.B, RF.P, RF.N
x, y = P.x, P.y
SRANK = Path(__file__).resolve().parent / "re2" / "target" / "release" / "re2-srank"
MODULI = (2**61 - 1, 10**9 + 7)
U_BASE = [0 * y, 0 * y + 1, 0 * y - 1, 0 * y + 2, y, y + 1, -y, y - 1, 2 * y + 1, 0 * y + 3]
U_DEG2 = [y**2, y**2 + 1, y**2 - y, y**2 + y + 1, 2 * y**2 - 1]
# Rational points (x, y) used for curve-specific seeds; one of each pair (x, y), (-x, y) suffices because the
# lists are closed under sigma. The genus-0 cubics are controls built the same way.
POINTS = {"seventeen": [(3, -2), (4, -1), (5, 2), (9, 4)], "torsion": [(0, 0), (0, 1), (0, -1)],
          "nodal": [(6, 3), (24, 8), (60, 15), (120, 24)], "cusp": [(1, 1), (8, 4), (27, 9), (64, 16)]}
SLOPES = [0, 1, -1, 2]


def point_pairs(curve, f, n_points, n_slopes, constants=(1, -1)):
    """Curve-specific seeds: for w = m (y - y_P) + x_P through a rational point P, every factorization
    w^2 - f = g h in Q[y] with g, h both NONconstant gives (u, v) = (w + c g, w + h / c). Then
    1 - s_{u,v} = (u + v)(w - x)/((x - u)(x - v)): the seed shares the letter x - w, a coincidence that
    holds only because P lies on the curve (it fails for an indeterminate f)."""
    out = []
    for xp, yp in POINTS.get(curve, [])[:n_points]:
        for m in SLOPES[:n_slopes]:
            w = m * (y - yp) + xp
            target = w * w - f
            _, facs = target.factor()
            divisors = [1 + 0 * y]
            for g, e in facs:
                divisors = [d * g**k for d in divisors for k in range(e + 1)]
            tdeg = target.degrees()[1]
            for d in divisors:
                if 0 < d.degrees()[1] < tdeg:
                    for c in constants:
                        q, r = divmod(target, c * d)
                        if r == 0:
                            out.append((w + c * d, w + q))
    return out


W_ADAPTED = [0 * y, 0 * y + 1, 0 * y - 1, y, -y, y + 1]
CONSTANTS = [1, -1, 2, -2]


def adapted_pairs(f, n_w):
    """(u, v) with (u - w)(v - w) = w^2 - f: then 1 - s_{u,v} = (u + v)(w - x)/((x - u)(x - v)).

    The divisors g of w^2 - f in Q[y] (times small constants) depend on how w^2 - f factors, i.e. on the
    curve: for w = 0 on x^2 = y^3 - y they are the 2-torsion points x = 0, y in {0, 1, -1}."""
    out = []
    for w in W_ADAPTED[:n_w]:
        target = w * w - f
        _, facs = target.factor()
        divisors = [1 + 0 * y]
        for g, e in facs:
            divisors = [d * g**k for d in divisors for k in range(e + 1)]
        for d in divisors:
            for c in CONSTANTS:
                g = c * d
                q, r = divmod(target, g)
                if r == 0:
                    out.append((w + g, w + q))
    return out


def srank(rows, ncols):
    """Rank of sparse rows (dicts column -> integer) from the Encabulator core, two moduli."""
    rows = [r for r in rows if any(r.values())]
    if not rows or not ncols:
        return 0
    body = "\n".join(f"{len(r)} " + " ".join(f"{c} {v}" for c, v in r.items()) for r in rows)
    best = 0
    for m in MODULI:
        out = subprocess.run([str(SRANK)], input=f"{len(rows)} {ncols} {m} 1\n{body}",
                             capture_output=True, text=True, check=True).stdout
        assert "sound=true" in out, out
        best = max(best, int(out.split("rank=")[1].split()[0]))
    return best


def divisors(t):
    p, q = t
    d = Counter(P.divisor(p))
    d.subtract(P.divisor(q))
    e = Counter(P.divisor(q - p))
    e.subtract(P.divisor(q))
    return d, e


def relations(E):
    """KRS three-term and 22-term relations among E (as pilot.relations), with a hashed 22-term graph."""
    result = {}
    for k, t in E.items():
        w = [t, P.turn(t), P.turn(P.inverse(t))]
        k3 = tuple(sorted(P.key(v) for v in w))
        result[k3] = ("three", [k], Counter(k3))
    names = sorted(E)
    weight = defaultdict(lambda: random.getrandbits(62))
    def h(d):
        return sum(n * weight[q] for q, n in d.items() if n) & ((1 << 63) - 1)
    hD, h1 = [], []
    for k in names:
        d, e = divisors(E[k])
        hD.append(h(d))
        h1.append(h(e))
    present = set(h1)
    mask = (1 << 63) - 1
    G = {k: set() for k in names}
    unit = P.name(P.unit)
    hits, edge = 0, {}
    hd = dict(zip(names, hD))
    hd[unit] = 0
    present_D = set(hD) | {0}
    for i, a in enumerate(names):
        ha = h1[i]
        for j in (j for j, hb in enumerate(hD) if (ha + hb) & mask in present):
            u = P.other(E[a], E[names[j]])
            if u[0] and P.name(u) in E:
                G[a].add(names[j])
                edge[a, names[j]] = P.name(u)
                hits += 1
        G[a].add(unit)                                     # 1 + (a - 1) * 1 = a
        edge[a, unit] = a
    G[unit] = set(names)                                   # 1 + 0 * b = 1
    for b in names:
        edge[unit, b] = unit

    def plausible(i, j, k):
        # Every argument of rel22 is a monomial in a, b, c, U, W: test its divisor hash first.
        v = [hd[i], hd[j], hd[k]]
        u = [hd[edge[k, i]], hd[edge[i, j]], hd[edge[j, k]]]
        if (v[0] + v[1] + v[2]) & mask not in present_D:
            return False
        for r in range(3):
            A, Bv, C, U, W = v[r], v[(r + 1) % 3], v[r - 1], u[r], u[r - 1]
            for h_ in (U - C - A, W - U - Bv, U - C, W + A - U, W - U - Bv - C):
                if h_ & mask not in present_D:
                    return False
        return True
    seq = dict(E)
    seq[unit] = P.unit
    n22 = 0
    for i in sorted(seq):
        for j in sorted(G[i]):
            if j < i:
                continue
            for k in sorted(G[j]):
                if k < i or i not in G[k] or not plausible(i, j, k):
                    continue
                V = Counter()
                for s, t in P.rel22(seq[i], seq[j], seq[k]):
                    if t == P.unit:
                        continue
                    if P.name(t) not in E:
                        break
                    V[P.key(t)] += s
                else:
                    K = tuple(sorted((u, n) for u, n in V.items() if n))
                    if K and K not in result:
                        result[K] = ("twenty-two", [i, j, k], Counter(dict(K)))
                        n22 += 1
    return list(result.values()), hits


def measure(E, prime, log):
    t0 = time.time()
    K = sorted({P.key(t) for t in E.values()})
    col = {k: j for j, k in enumerate(K)}
    image = {k: P.key(AI.sigma(E[k])) for k in K}
    assert all(s in col for s in image.values()), "list is not sigma-stable"
    pairs = sorted({tuple(sorted((k, image[k]))) for k in K if image[k] != k})
    pidx = {pr: n for n, pr in enumerate(pairs)}
    T = {k: {r: v for r, v in P.theta(E[k]).items() if v and any("x" in u for u in r)} for k in K}
    touch = {k for k in K if N.touches(E[k], prime)}
    rels, hits = relations(E)
    for kind, _, c in rels:                                # exact: every relation lies in ker J
        acc = Counter()
        for k, n in c.items():
            for r, v in T[k].items():
                acc[r] += n * v
        assert not any(acc.values()), ("relation not closed", kind)
    # J^- as rows over pair columns.
    rowsJ = defaultdict(dict)
    for n, (a, b) in enumerate(pairs):
        for r, v in T[a].items():
            rowsJ[r][n] = rowsJ[r].get(n, 0) + v
        for r, v in T[b].items():
            rowsJ[r][n] = rowsJ[r].get(n, 0) - v
    old = [n for n, (a, b) in enumerate(pairs) if a not in touch]
    oldi = {n: i for i, n in enumerate(old)}
    p_cols = [n for n, (a, b) in enumerate(pairs) if a in touch]
    pci = {n: i for i, n in enumerate(p_cols)}
    rJ = srank(rowsJ.values(), len(pairs))
    rJold = srank([{oldi[n]: v for n, v in r.items() if n in oldi} for r in rowsJ.values()], len(old))
    closed, closed_old = len(pairs) - rJ, len(old) - rJold
    anti, kinds, touches22 = [], [], 0
    for kind, _, c in rels:
        row = {}
        for k, n in c.items():
            if image[k] == k:
                continue
            pr = tuple(sorted((k, image[k])))
            row[pidx[pr]] = row.get(pidx[pr], 0) + (n if k == pr[0] else -n)
        row = {j: v for j, v in row.items() if v}
        if row:
            anti.append(row)
            kinds.append(kind)
        if kind == "twenty-two" and any(k in touch for k in c):
            touches22 += 1
    rS = srank(anti, len(pairs))
    def prank(want):
        return srank([{pci[j]: v for j, v in r.items() if j in pci}
                      for r, kd in zip(anti, kinds) if kd in want], len(p_cols))
    out = dict(keys=len(K), pairs=len(pairs), closed=closed, rels=rS, gap=closed - rS,
               need_p=closed - closed_old, p3=prank({"three"}), pall=prank({"three", "twenty-two"}),
               n22=sum(k == "twenty-two" for k, _, _ in rels), n22_p=touches22, graph_edges=hits)
    log("  " + " ".join(f"{a}={b}" for a, b in out.items()) + f" seconds={time.time() - t0:.0f}")
    return out


def grow(curve, n_u, rounds, deg2, cap, log, n_w=0, n_points=0, n_slopes=2, twin=False):
    """twin=True: the same (u, v) pairs, computed from the curve, but with the prime x^2 - z for an
    indeterminate z, so every coincidence that depends on f is broken (the generic twin)."""
    P.divisor, B.CONTENT = encoder2.divisor, True
    f_curve = RF.CURVES[curve]
    f = P.z if twin else f_curve
    prime = x**2 - f
    M.PRIME = prime
    adm = RF.Admissible(prime, False, True, set())
    B.over = adm.over
    B._known.clear()
    us = U_BASE[:n_u] + (U_DEG2 if deg2 else [])
    vals = []
    for u in us + [-w for w in us]:
        if all(str(u) != str(v) for v in vals):
            vals.append(u)
    seeds = {}
    uv = ([(u, v) for u, v in combinations_with_replacement(vals, 2)] + adapted_pairs(f_curve, n_w)
          + point_pairs(curve, f_curve, n_points, n_slopes))
    for u, v in uv:
        if u + v != 0:
            t = P.norm(prime, (x - u) * (x - v))
            assert B.symbol(t, set())
            seeds.update(B.orbit(t))
            seeds.update(B.orbit(AI.sigma(t)))
    E = dict(seeds)
    log(f"curve={curve} f={f} u-values={len(vals)} odd seeds={len(seeds)}")
    lists = [("seeds", dict(E))]
    frontier = dict(seeds)
    for r in range(1, rounds + 1):
        t0, new = time.time(), {}
        for a in list(seeds.values()):
            for w in list(frontier.values()):
                b = B.solve(w, a)
                if b is not None and B.symbol(b, set()) and P.name(b) not in E:
                    new.update(B.orbit(b))
                    new.update(B.orbit(AI.sigma(b)))
            if cap and len(new) > cap:
                break
        E.update(new)
        frontier = new
        log(f"round {r}: +{len(new)} symbols, total {len(E)} ({time.time() - t0:.0f} s)")
        lists.append((f"round {r}", dict(E)))
    return prime, lists


def main():
    curve = sys.argv[1]
    arg = lambda name, d: int(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else d
    log = lambda m: print(m, flush=True)
    random.seed(20261222)
    prime, lists = grow(curve, arg("--u", 4), arg("--rounds", 1), "--deg2" in sys.argv, arg("--cap", 0), log,
                        arg("--w", 0), arg("--points", 0), arg("--slopes", 2), "--twin" in sys.argv)
    if "--mix" in sys.argv:                                # union with the sigma-fixed Phase 2 list
        letters, L, seeds, _, hits = M.setup(3, log=log)
        F = M.enlarge(seeds, hits)
        lists.append(("last + Phase 2 list", {**lists[-1][1], **F}))
    for name, E in lists[1:] if "--last" in sys.argv else lists:
        if "--last" in sys.argv and name != lists[-1][0]:
            continue
        log(f"{name}: {len(E)} symbols")
        measure(E, prime, log)


if __name__ == "__main__":
    main()
