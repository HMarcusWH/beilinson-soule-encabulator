"""Does a certified anti-invariant gap survive enlargement?

Reads the certificate written by odd_certify.py, rebuilds the list, and enlarges it around the support
of the certified vectors: new symbols b = (w - 1)/(a - 1) with a, w in (seeds + support), at least one
in the support, closed under sigma and the anharmonic orbit (mode "support"); with --wide also every
w in the list for a in the support. On the enlarged list it reports the overall measurements
(odd_grow.measure) and, for each certified vector v, whether v lies in the span of the enlarged
anti-symmetrized relations: rank(S' + v) - rank(S'), with Encabulator ranks (0 = spanned).

Run from the repository root:
  .venv/bin/python -B roadmap/odd_enlarge.py CERT.json --u N --rounds R [--wide]
"""
from fractions import Fraction
from math import lcm
from pathlib import Path
import json
import random
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anti_invariant as AI  # noqa: E402
import odd_grow as G  # noqa: E402

B, P = G.B, G.P


def anti_rows(E, rels):
    K = sorted({P.key(t) for t in E.values()})
    image = {k: P.key(AI.sigma(E[k])) for k in K}
    pairs = sorted({tuple(sorted((k, image[k]))) for k in K if image[k] != k})
    pidx = {pr: n for n, pr in enumerate(pairs)}
    rows = []
    for _, _, c in rels:
        row = {}
        for k, n in c.items():
            if image[k] != k:
                pr = tuple(sorted((k, image[k])))
                row[pidx[pr]] = row.get(pidx[pr], 0) + (n if k == pr[0] else -n)
        row = {j: v for j, v in row.items() if v}
        if row:
            rows.append(row)
    return pairs, pidx, rows


def main():
    cert = json.loads(Path(sys.argv[1]).read_text())
    arg = lambda name, d: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
    log = lambda m: print(m, flush=True)
    random.seed(20261222)
    prime, lists = G.grow(cert["curve"], int(arg("--u", 4)), int(arg("--rounds", 2)), "--deg2" in sys.argv, 0,
                          lambda m: None)
    E = dict(lists[-1][1])
    seeds = lists[0][1]
    pairs0 = [tuple(pr) for pr in cert["pairs"]]
    vectors = [[Fraction(s) for s in v] for v in cert["vectors"]]
    support = set()
    for v in vectors:
        for j, c in enumerate(v):
            if c:
                support.update(pairs0[j])
    supp_syms = {}
    for k in support:                                     # keys are names of list members
        supp_syms.update(B.orbit(E[k]))
    pool = {**seeds, **supp_syms}
    t0, new = time.time(), {}
    near = int(arg("--near", 0))
    def add(b):
        if b is not None and B.symbol(b, set()) and P.name(b) not in E:
            new.update(B.orbit(b))
            new.update(B.orbit(AI.sigma(b)))
    if near:
        # Near-instance completion: triples through the support whose U, V, W are in the list and whose
        # missing arguments (at most `near`) are admissible symbols; add those arguments.
        names = sorted(E)
        G_ = {a: set() for a in names}
        for a in supp_syms:
            for b in names:
                u = P.other(E[a], E[b])
                if u[0] and u[0] != u[1] and P.name(u) in E:
                    G_[a].add(b)
                u = P.other(E[b], E[a])
                if u[0] and u[0] != u[1] and P.name(u) in E:
                    G_[b].add(a)
        tried = completed = 0
        for i in supp_syms:
            for j in G_[i]:
                for k in G_[j]:
                    if i not in G_[k]:
                        continue
                    tried += 1
                    missing = {}
                    for _, t in P.rel22(E[i], E[j], E[k]):
                        if t != P.unit and t[0] and t[0] != t[1] and P.name(t) not in E:
                            missing[P.name(t)] = t
                            if len(missing) > near:
                                break
                    if 0 < len(missing) <= near and all(B.symbol(t, set()) for t in missing.values()):
                        completed += 1
                        for t in missing.values():
                            new.update(B.orbit(t))
                            new.update(B.orbit(AI.sigma(t)))
        log(f"near-instance completion: {tried} triples through the support, {completed} completed")
    else:
        for an, a in pool.items():
            for wn, w in pool.items():
                if an in supp_syms or wn in supp_syms:
                    add(B.solve(w, a))
    if "--wide" in sys.argv:
        for a in supp_syms.values():
            for w in list(E.values()):
                add(B.solve(w, a))
    E.update(new)
    log(f"support: {len(support)} keys, {len(supp_syms)} symbols; enlargement +{len(new)} symbols, "
        f"total {len(E)} ({time.time() - t0:.0f} s)")
    G.measure(E, prime, log)
    rels, _ = G.relations(E)
    pairs, pidx, rows = anti_rows(E, rels)
    base = G.srank(rows, len(pairs))
    for i, v in enumerate(vectors):
        d = lcm(*[x.denominator for x in v if x])
        vec = {pidx[pairs0[j]]: int(x * d) for j, x in enumerate(v) if x}
        extra = G.srank(rows + [vec], len(pairs)) - base
        log(f"  certified vector {i + 1}: rank(S' + v) - rank(S') = {extra} "
            f"({'spanned by the enlarged relations' if extra == 0 else 'still unspanned'})")


if __name__ == "__main__":
    main()
