"""Rung W2 of the plan (roadmap/PLAN.md §3, §6 Phase 2): the weight-two analogue of (G3).

For a field k and t transcendental, let D: k(t)^x -> k(t)^x / k^x (x) Q, and for a symbol [f] put

    J2[f] = D f ^ D(1 - f)  in  Lambda^2 D.

(G2) states  ker J2 = V0 + R2  inside Q[k(t)^x], where V0 is spanned by the constant symbols and R2 by the
five-term relations.  (G2) is true: if J2(x) = 0 then delta(x) lies in Lambda^2 k^x + k^x ^ D, the tame
symbols of delta(x) vanish, which kills the k^x ^ D part, and Suslin's theorem (exactness of
0 -> B2(k) -> B2(k(t)) -> Lambda^2 k(t)^x / Lambda^2 k^x in Rudenko 2021, Cor. 4.2) finishes.  So every
finite gap must close once the symbol list is large enough.  The point of W2 is to see HOW it closes:
whether five-term relations alone close it by a degree-lowering induction.

This module reuses the Campaign 22 alphabets (campaign22/pilot/pilot.py) with t = x and k = Q(y).  The
symbols are the f = p/q whose p, q and q - p factor over the alphabet.  Columns of S:
  * five-term relations  [f] - [g] + [g/f] - [(1 - 1/f)/(1 - 1/g)] + [(1 - f)/(1 - g)]
    with all five arguments in the list;
  * a unit column for every symbol free of x (the space V0).
Symbols are reduced modulo the two-term relations [f] = -[1/f] = -[1 - f] (standard consequences of the
five-term relation over Q), so each basis element is an orbit of six arguments.

    .venv/bin/python -B roadmap/weight2.py LABEL [--certify DIR]          a Campaign 22 set (SETS)
    .venv/bin/python -B roadmap/weight2.py arm N DEGREE [--certify DIR]   nonsplit.ARMS[N] at DEGREE

prints  symbols, rank J2, five-term instances, rank S, gap.  Every column of S is checked exactly to
vanish under the FULL symbol  sum n (1 - f) ^ f  in Lambda^2 Q(x,y)^x, not only under J2.
"""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT / "campaign22/pilot")]
import pilot as P  # noqa: E402
import nonsplit  # noqa: E402

from flint import fmpz_mat  # noqa: E402

SETS = {"base": (2, P.basic), "wide2": (2, P.wide), "wide3": (3, P.wide), "wide4": (4, P.wide),
        "basic3": (3, P.basic), "basic4": (4, P.basic), "basic5": (5, P.basic), "basic6": (6, P.basic)}


def orbit(t):
    """The six arguments of the two-term orbit of t, with the sign [g] = sign * [t]."""
    inv, turn = P.inverse, P.turn
    return [(t, 1), (inv(t), -1), (turn(t), -1), (inv(turn(t)), 1), (turn(inv(t)), 1), (inv(turn(inv(t))), -1)]


def key2(t):
    """(canonical name, sign) with [t] = sign * [canonical]."""
    best = min(orbit(t), key=lambda gs: P.name(gs[0]))
    return P.name(best[0]), best[1]


def divisor(t):
    return P.difference(*t)


def wedge(f, g, keep=lambda a: True):
    out = Counter()
    for a in f:
        for b in g:
            if a == b or not (keep(a) and keep(b)):
                continue
            n = f[a] * g[b]
            if a < b:
                out[a, b] += n
            else:
                out[b, a] -= n
    return out


def symbol2(t, keep=lambda a: True):
    """(1 - f) ^ f restricted to factors passing keep (all: full symbol; x-factors: -J2)."""
    return wedge(divisor(P.turn(t)), divisor(t), keep)


def five(f, g):
    """The five arguments with signs, or None if f == g."""
    if P.name(f) == P.name(g):
        return None
    a = P.mul(g, P.inverse(f))                                  # g/f
    one_minus_inv = lambda s: P.turn(P.inverse(s))             # 1 - 1/s
    b = P.mul(one_minus_inv(f), P.inverse(one_minus_inv(g)))   # (1 - 1/f)/(1 - 1/g)
    c = P.mul(P.turn(f), P.inverse(P.turn(g)))                 # (1 - f)/(1 - g)
    return [(1, f), (-1, g), (1, a), (-1, b), (1, c)]


def design(depth, letters, var="x"):
    E = P.build(depth, letters)
    K = sorted({key2(t)[0] for t in E.values()})
    index = {k: i for i, k in enumerate(K)}
    rep = {}
    for t in E.values():
        k, s = key2(t)
        if s == 1 and P.name(t) == k:
            rep[k] = t
    assert len(rep) == len(K)
    xpart = lambda a: var in a
    rows = sorted(set().union(*[symbol2(rep[k], xpart) for k in K]))
    rindex = {r: i for i, r in enumerate(rows)}
    J = [[0] * len(K) for _ in rows]
    for j, k in enumerate(K):
        for r, n in symbol2(rep[k], xpart).items():
            J[rindex[r]][j] = -n          # J2[f] = Df ^ D(1-f) = -(D(1-f) ^ Df)
    cols, seen = [], set()
    names = list(E)
    for i, ni in enumerate(names):
        for nj in names[i + 1:]:
            for f, g in ((E[ni], E[nj]), (E[nj], E[ni])):
                terms = five(f, g)
                if terms is None:
                    continue
                col = Counter()
                full = Counter()
                for s, t in terms:
                    if P.name(t) not in E:
                        break
                    k, sg = key2(t)
                    col[index[k]] += s * sg
                    for r, n in symbol2(t).items():
                        full[r] += s * n
                else:
                    assert not +full and not -full, ("five-term column fails the full symbol", P.name(f), P.name(g))
                    sig = tuple(sorted((i, n) for i, n in col.items() if n))
                    if sig and sig not in seen:
                        seen.add(sig)
                        cols.append(dict(sig))
    nfive = len(cols)
    base = [j for j, k in enumerate(K) if var not in k]
    for j in base:
        cols.append({j: 1})
    S = [[col.get(i, 0) for col in cols] for i in range(len(K))]
    # J S = 0 exactly
    for col in cols:
        acc = Counter()
        for j, n in col.items():
            for r in range(len(rows)):
                if J[r][j]:
                    acc[r] += J[r][j] * n
        assert not +acc and not -acc, "J2 S != 0"
    return dict(E=E, K=K, rows=rows, J=J, S=S, nfive=nfive, base=base, rep=rep)


def xdegree(t, var="x"):
    """deg_t f = max(deg p, deg q) in the variable, for f = p/q."""
    return max(t[0].degrees()[P.ctx.names().index(var)] if t[0] != 0 else 0,
               t[1].degrees()[P.ctx.names().index(var)])


def filtered(D, var="x"):
    """For each degree d: dim(ker J2 on symbols of degree <= d) - rank(five-term instances whose five
    arguments all have degree <= d, plus constants).  Zero at every d means the list closes degree by
    degree, with no temporary higher-degree arguments."""
    K, J, rep = D["K"], D["J"], D["rep"]
    deg = [xdegree(rep[k], var) for k in K]
    cols = [dict((i, row[j]) for i, row in enumerate(D["S"]) if row[j]) for j in range(len(D["S"][0]))]
    out = []
    for d in range(0, max(deg) + 1):
        idx = [j for j in range(len(K)) if deg[j] <= d]
        sub = [[J[r][j] for j in idx] for r in range(len(J))]
        rJ = rank(sub, len(idx))
        keep = [cdict for cdict in cols if all(deg[i] <= d for i in cdict)]
        pos = {j: n for n, j in enumerate(idx)}
        Sd = [[cdict.get(j, 0) for cdict in keep] for j in idx]
        rS = rank(Sd, len(keep))
        out.append(dict(degree=d, symbols=len(idx), kernel=len(idx) - rJ, relations=len(keep), rank_S=rS,
                        gap=len(idx) - rJ - rS))
    return out


def rank(M, ncols):
    if not M or not ncols:
        return 0
    return fmpz_mat(M).rank()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("label", help="a name in SETS, or 'arm'")
    ap.add_argument("arm", nargs="*", type=int, help="with 'arm': N DEGREE")
    ap.add_argument("--certify", metavar="DIR")
    ap.add_argument("--filtered", action="store_true", help="also report the gap degree by degree")
    a = ap.parse_args()
    prime = None
    if a.label == "arm":
        n, depth = a.arm
        label, letters, prime = nonsplit.ARMS[n]
        label = f"{label} d={depth}"
    else:
        depth, letters = SETS[a.label]
        label = a.label
    D = design(depth, letters)
    K, J, S = D["K"], D["J"], D["S"]
    rJ = rank(J, len(K))
    rS = rank(S, len(S[0]) if S else 0)
    line = dict(label=label, symbols=len(K), rank_J2=rJ, kernel=len(K) - rJ, five_term=D["nfive"],
                base=len(D["base"]), rank_S=rS, gap=len(K) - rJ - rS)
    old = None
    if prime is not None:
        old = [j for j, k in enumerate(K) if not nonsplit.touches(D["rep"][k], prime)]
        line["symbols_touching_p"] = len(K) - len(old)
    if a.certify:
        import encabulator
        out = Path(a.certify)
        out.mkdir(parents=True, exist_ok=True)
        reply = encabulator.gap(J, S, len(K), old=old, folder=out, out=out / "gap.json")
        line["engine"] = {k: v for k, v in reply.items() if k in
                          ("gap", "inherited_gap", "new_gap", "rank_J", "rank_S", "kernel_dimension", "checked")}
        (out / "symbols.json").write_text(json.dumps(K, indent=0))
    if a.filtered:
        line["by_degree"] = [(r["degree"], r["symbols"], r["kernel"], r["rank_S"], r["gap"]) for r in filtered(D)]
    print(json.dumps(line), flush=True)


if __name__ == "__main__":
    main()
