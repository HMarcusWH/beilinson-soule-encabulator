"""Does a certified anti-invariant gap survive enlargement?

Reads a certificate written by odd_certify.py, rebuilds its list, and enlarges the list by near-instance
completion around the support of the certified vectors. It takes the 22-term triples (a, b, c) through
the support whose U, V, W are already in the list, and with at most `--near` arguments missing (pre-tested
by a divisor hash, then exactly). When those arguments are admissible symbols, it adds them, closed under
sigma and the anharmonic orbit. The enlarged list is then certified again (odd_certify.certify, FLINT
kernels with every identity verified over Q), and each earlier vector is tested for membership in the
span of the enlarged relations. With --iterate N this repeats up to N times, completing around each new
certified gap, until the gap is 0.

Every certificate is kept as a stage of an evidence file (--save FILE.json.gz; see evidence.py), and an evidence
file can be given as SOURCE to resume. --random-support N starts from N random pairs of the 22-term region at p
instead (a control); with --keep-going it draws fresh ones whenever the gap is 0.

Run from the repository root:
  .venv/bin/python -u -B roadmap/odd_enlarge.py SOURCE [list options as for odd_certify.py] --near 2
      [--iterate N] [--save FILE.json.gz] [--random-support N [--keep-going]]
"""
from fractions import Fraction
from pathlib import Path
import json
import random
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anti_invariant as AI  # noqa: E402
import evidence as EV  # noqa: E402
import odd_certify as OC  # noqa: E402
import odd_grow as G  # noqa: E402

B, P = G.B, G.P
MASK = (1 << 63) - 1


def complete(E, support, near, log):
    """Admissible missing arguments of 22-term near-instances through the support (keys of E)."""
    supp = {}
    for k in support:
        supp.update(B.orbit(E[k]))
    names = sorted(E)
    weight = {}
    def h(d):
        return sum(n * weight.setdefault(q, random.getrandbits(62)) for q, n in d.items() if n) & MASK
    hD, h1 = {}, {}
    for k in names:
        d, e = G.divisors(E[k])
        hD[k], h1[k] = h(d), h(e)
    present1, presentD = set(h1.values()), set(hD.values()) | {0}
    link, edge = {a: set() for a in names}, {}
    def connect(a, b):                                     # 1 + (a - 1) b in E, prefiltered by hash
        if (h1[a] + hD[b]) & MASK in present1:
            u = P.other(E[a], E[b])
            if u[0] and u[0] != u[1] and P.name(u) in E:
                link[a].add(b)
                edge[a, b] = P.name(u)
    for a in supp:
        for b in names:
            connect(a, b)
            connect(b, a)
    def missing(i, j, k):
        v = [hD[i], hD[j], hD[k]]
        u = [hD[edge[k, i]], hD[edge[i, j]], hD[edge[j, k]]]
        n = (v[0] + v[1] + v[2]) & MASK not in presentD
        for r in range(3):
            A, Bv, C, U, W = v[r], v[(r + 1) % 3], v[r - 1], u[r], u[r - 1]
            n += sum((t & MASK) not in presentD for t in (U - C - A, W - U - Bv, U - C, W + A - U, W - U - Bv - C))
        return n
    new, tried, done = {}, 0, 0
    for i in supp:
        for j in link[i]:
            for k in link[j]:
                if i not in link[k] or missing(i, j, k) > near:
                    continue
                tried += 1
                miss = {}
                for _, t in P.rel22(E[i], E[j], E[k]):
                    if t != P.unit and t[0] and t[0] != t[1] and P.name(t) not in E:
                        miss[P.name(t)] = t
                if 0 < len(miss) <= near and all(B.symbol(t, set()) for t in miss.values()):
                    done += 1
                    for t in miss.values():
                        new.update(B.orbit(t))
                        new.update(B.orbit(AI.sigma(t)))
    log(f"  completion: support {len(support)} keys ({len(supp)} symbols), {tried} candidate triples, "
        f"{done} completed, +{len(new)} symbols")
    return new


def main():
    """SOURCE is an evidence file (resume from its list and last certificate), a certificate from an older
    odd_certify.py (rebuild its list with the list options), or a curve name (with --random-support)."""
    src = sys.argv[1]
    arg = lambda name, d: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
    log = lambda m: print(m, flush=True)
    random.seed(20261222)
    old = json.loads(Path(src).read_text()) if src.endswith(".json") else None
    stages, pairs, vectors = [], [], []
    if src.endswith(".gz") or (old and "stages" in old):  # resume from an evidence file
        d, prime, symbols = EV.read(src)
        EV.setup(prime)
        curve, E, stages = d["curve"], EV.as_list(symbols), d["stages"]
        last = stages[-1]["vectors"] if stages else []
        pairs = sorted({(a, b) for v in last for a, b, _ in v})
        vectors = [EV.dense({pr: n for n, pr in enumerate(pairs)}, len(pairs), v) for v in last]
        log(f"loaded {len(E)} symbols and {len(stages)} stages; completing around {len(vectors)} vectors")
    else:
        curve = old["curve"] if old else src
        prime, lists = G.grow(curve, int(arg("--u", 4)), int(arg("--rounds", 2)), "--deg2" in sys.argv, 0,
                              lambda m: None, int(arg("--w", 0)), int(arg("--points", 0)), int(arg("--slopes", 2)),
                              "--twin" in sys.argv)
        E = dict(lists[-1][1])
        if old:
            pairs, vectors = [tuple(pr) for pr in old["pairs"]], [[Fraction(c) for c in v] for v in old["vectors"]]
            stages = [{"label": "start", "symbols": len(E), "gap": len(vectors),
                       "vectors": [EV.sparse(pairs, v) for v in vectors],
                       "functionals": [EV.sparse(pairs, [Fraction(c) for c in w]) for w in old["functionals"]],
                       "pairing": old["pairing"]}]
    near_list, rounds = [int(v) for v in str(arg("--near", "2")).split(",")], int(arg("--iterate", 1))
    if "--random-support" in sys.argv:                     # control: start from random pairs touching p
        s = OC.system(E, prime)                            # draw from pairs in 22-term relations at p
        pairs = s["pairs"]
        active = {k for kind, _, c in s["rels"] if kind == "twenty-two" for k in c}
        at_p = [j for j, (a, b) in enumerate(pairs) if a in s["touch"] and (a in active or b in active)]
        pick = random.Random(7).sample(at_p, min(len(at_p), int(arg("--random-support", 27))))
        vectors = [[Fraction(int(j == q)) for j in range(len(pairs))] for q in pick]
        log(f"control: random support of {len(pick)} pairs touching p in 22-term relations (of {len(at_p)})")
    targeted = "--random-support" not in sys.argv              # vectors come from a certificate
    n_random = int(arg("--random-support", 27))
    done = sum(st["label"].startswith("completion") for st in stages)
    for it in range(1, rounds + 1):
        support = {k for v in vectors for j, c in enumerate(v) if c for k in pairs[j]}
        t0 = time.time()
        near = near_list[min(it - 1, len(near_list) - 1)]
        new = complete(E, support, near, log)
        if not new:
            log(f"iteration {it}: no completion possible; stopping")
            break
        E.update(new)
        log(f"iteration {it}: list has {len(E)} symbols ({time.time() - t0:.0f} s)")
        res = OC.certify(E, prime, curve, extra=(pairs, vectors) if targeted else None)
        pairs, vectors = [tuple(pr) for pr in res["pairs"]], res["vectors"]
        stages.append(EV.stage(f"completion {done + it}" + ("" if targeted else " (random support)"), len(E), res))
        if "--save" in sys.argv:
            EV.save(arg("--save", None), curve, prime, E, stages, EV.command())
        if res["gap"] == 0:
            log(f"iteration {it}: gap 0, so every certified vector met so far is spanned exactly (it stays closed)")
            if "--keep-going" not in sys.argv or not res["active_p"]:
                break
            # Symmetric procedure: with no gap, complete around fresh random pairs of the 22-term region at p.
            pick = random.Random(7 + it).sample(res["active_p"], min(len(res["active_p"]), n_random))
            vectors = [[Fraction(int(j == q)) for j in range(len(pairs))] for q in pick]
            targeted = False
            log(f"iteration {it}: next support: {len(pick)} random pairs of {len(res['active_p'])} in 22-term relations at p")
        else:
            targeted = True


if __name__ == "__main__":
    main()
