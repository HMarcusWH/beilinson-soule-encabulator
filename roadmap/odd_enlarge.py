"""Does a certified anti-invariant gap survive enlargement?

Reads a certificate written by odd_certify.py, rebuilds its list, and enlarges the list by near-instance
completion around the support of the certified vectors. It takes the 22-term triples (a, b, c) through
the support whose U, V, W are already in the list, and with at most `--near` arguments missing (pre-tested
by a divisor hash, then exactly). When those arguments are admissible symbols, it adds them, closed under
sigma and the anharmonic orbit. The enlarged list is then certified again (odd_certify.certify, FLINT
kernels with every identity verified over Q), and each earlier vector is tested for membership in the
span of the enlarged relations. With --iterate N this repeats up to N times, completing around each new
certified gap, until the gap is 0.

Run from the repository root:
  .venv/bin/python -u -B roadmap/odd_enlarge.py CERT.json [list options as for odd_certify.py] --near 2 [--iterate N]
"""
from fractions import Fraction
from pathlib import Path
import json
import random
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anti_invariant as AI  # noqa: E402
import odd_certify as OC  # noqa: E402
import odd_grow as G  # noqa: E402

B, P = G.B, G.P
MASK = (1 << 63) - 1


def dump(E, prime, curve, pairs, vectors, path):
    """Save a list and its current certificate (polynomials as exponent dictionaries)."""
    enc = lambda q: [[[int(e) for e in m], int(c)] for m, c in q.to_dict().items()]
    Path(path).write_text(json.dumps({
        "curve": curve, "prime": enc(prime), "symbols": [[enc(t[0]), enc(t[1])] for t in E.values()],
        "pairs": [list(pr) for pr in pairs], "vectors": [[str(c) for c in v] for v in vectors]}))


def load(path):
    d = json.loads(Path(path).read_text())
    dec = lambda q: P.ctx.from_dict({tuple(m): c for m, c in q})
    E = {}
    for a, b in d["symbols"]:
        t = (dec(a), dec(b))
        E[P.name(t)] = t
    return d, dec(d["prime"]), E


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
    cert = json.loads(Path(sys.argv[1]).read_text()) if sys.argv[1].endswith(".json") else \
        {"curve": sys.argv[1], "pairs": [], "vectors": []}
    arg = lambda name, d: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
    log = lambda m: print(m, flush=True)
    random.seed(20261222)
    if "--load" in sys.argv:                               # resume from a saved list and certificate
        cert, prime, E0 = load(arg("--load", None))
        G.M.PRIME = prime
        adm = G.RF.Admissible(prime, False, True, set())
        G.B.over = adm.over
        G.B._known.clear()
        P.divisor, G.B.CONTENT = G.encoder2.divisor, True
        lists = [("loaded", E0)]
    else:
        prime, lists = G.grow(cert["curve"], int(arg("--u", 4)), int(arg("--rounds", 2)), "--deg2" in sys.argv, 0,
                              lambda m: None, int(arg("--w", 0)), int(arg("--points", 0)), int(arg("--slopes", 2)),
                              "--twin" in sys.argv)
    E = dict(lists[-1][1])
    near_list, rounds = [int(v) for v in str(arg("--near", "2")).split(",")], int(arg("--iterate", 1))
    pairs, vectors = [tuple(pr) for pr in cert["pairs"]], [[Fraction(s) for s in v] for v in cert["vectors"]]
    if "--random-support" in sys.argv:                     # control: start from random pairs touching p
        K = sorted({P.key(t) for t in E.values()})
        image = {k: P.key(AI.sigma(E[k])) for k in K}
        pairs = sorted({tuple(sorted((k, image[k]))) for k in K if image[k] != k})
        rels, _ = G.relations(E)                            # draw from pairs in 22-term relations at p
        active = {k for kind, _, c in rels if kind == "twenty-two" for k in c}
        at_p = [j for j, (a, b) in enumerate(pairs) if G.N.touches(E[a], prime) and (a in active or b in active)]
        pick = random.Random(7).sample(at_p, min(len(at_p), int(arg("--random-support", 27))))
        vectors = [[Fraction(int(j == q)) for j in range(len(pairs))] for q in pick]
        log(f"control: random support of {len(pick)} pairs touching p in 22-term relations (of {len(at_p)})")
    targeted = "--random-support" not in sys.argv              # vectors come from a certificate
    n_random = int(arg("--random-support", 27))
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
        res = OC.certify(E, prime, cert["curve"], extra=(pairs, vectors) if targeted else None)
        pairs, vectors = [tuple(pr) for pr in res["pairs"]], res["vectors"]
        if "--save" in sys.argv:
            dump(E, prime, cert["curve"], pairs, vectors, arg("--save", None))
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
