"""Phase 2: backward 22-term search at a non-split prime, with ranks certified by Encabulator 2.

The pilot's forward search tries every pair from the degree-bounded symbol list E, so it only finds
22-term instances whose three parameters a, b, c and all arguments lie in E. This search fixes a and
two of the cyclic arguments U = 1 + (a - 1) b and V = 1 + (b - 1) c from E, solves exactly for
b = (U - 1)/(a - 1) and c = (V - 1)/(b - 1) with no degree bound, and keeps an instance when all 22
arguments and their complements factor over the alphabet (content +-1, the pilot's encoding).

The symbol list is then enlarged by the arguments of the new instances (closed under 1/t and 1 - t),
and the pilot's pipeline is rerun. Every rank comes from Encabulator 2's encabulator-linear command:
exact over Q at every size, with a certificate replayed by an independent checker (see encabulator.py).
FLINT supplies kernel bases and an independent replay of every rank, and J S = 0 is checked exactly.

Needs:  encabulator-linear (ENCABULATOR_LINEAR, PATH or a sibling Riemann-Encabulator-2 full install)
Run:    .venv/bin/python -B roadmap/backward.py ARM DEPTH [--encoder2] [--manifest FILE]
ARM is an index into nonsplit.ARMS. --encoder2 admits rational content: its primes become base symbols.
--manifest writes the search space, every count and SHA-256 digests of the symbol list, the alphabet
and the instances found (Riemann-Encabulator-2 issue 48, G6). A search that finds no instance at p is
then reproducible as "none in this search space"; it says nothing beyond it.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import encabulator  # noqa: E402
import nonsplit as N  # noqa: E402

P = N.P
_known = {}
CONTENT = False   # set by --encoder2: any rational content is allowed
LAST = {}         # counts of the last search, for its manifest


def over(poly, letters):
    """True when poly is +-1 times a product of letters."""
    s = str(poly)
    if s not in _known:
        c, fs = poly.factor()
        _known[s] = (CONTENT or abs(c) == 1) and all(str(f) in letters or str(-f) in letters for f, _ in fs)
    return _known[s]


def symbol(t, letters):
    p, q = t
    return bool(p) and p != q and over(p, letters) and over(q, letters) and over(q - p, letters)


def solve(u, a):
    """The b with 1 + (a - 1) b = u, or None."""
    (u0, u1), (a0, a1) = u, a
    if u0 == u1 or a0 == a1:
        return None
    return P.norm((u0 - u1) * a1, u1 * (a0 - a1))


def orbit(t):
    out, todo = {}, [t]
    while todo:
        s = todo.pop()
        if P.name(s) not in out:
            out[P.name(s)] = s
            todo += [P.inverse(s), P.turn(s)]
    return out


def search(E, letters, prime, starts=None):
    syms = list(E.values())
    pairs = [(a, b) for a in (starts or syms) for u in syms
             if (b := solve(u, a)) is not None and symbol(b, letters)]
    found, forward = {}, 0
    counts = Counter()
    for a, b in pairs:
        for v in syms:
            c = solve(v, b)
            if c is None or not symbol(c, letters):
                continue
            counts["c_symbols"] += 1
            w = P.other(c, a)
            if not w[0] or not symbol(w, letters):
                continue
            counts["w_symbols"] += 1
            args, coeff = [], Counter()
            for s, t in P.rel22(a, b, c):
                if t == P.unit:
                    continue
                if not symbol(t, letters):
                    break
                args.append(t)
                coeff[P.key(t)] += s
            else:
                k = tuple(sorted((u, n) for u, n in coeff.items() if n))
                if k and k not in found:
                    found[k] = args
                    forward += all(P.name(t) in E for t in args)
    hits = {k: v for k, v in found.items() if any(N.touches(t, prime) for t in v)}
    LAST.clear()
    LAST.update(symbols=sorted(P.name(t) for t in syms), starts=len(starts or syms),
                letters=sorted(letters), prime=str(prime), a_u_pairs=len(starts or syms) * len(syms),
                b_symbols=len(pairs), b_v_pairs=len(pairs) * len(syms), **counts,
                instances=sorted(map(str, found)), at_p=sorted(map(str, hits)))
    return len(pairs), found, hits, forward


def digest(items):
    return hashlib.sha256("\n".join(items).encode()).hexdigest()


def manifest(label, depth, encoder):
    """The search space of the last search and digests that make its result reproducible."""
    space = ("a from the starting symbols; U, V from the symbol list; b = (U - 1)/(a - 1), "
             "c = (V - 1)/(b - 1), W = the third cyclic argument; kept when b, c, W and all 22 arguments "
             "of rel22(a, b, c) are symbols over the alphabet (content +-1 for encoder 1, any rational "
             "content for encoder 2). No degree bound on b and c.")
    return {"format": "beilinson-soule/search-manifest-v1", "arm": label, "degree": depth,
            "encoder": encoder, "search_space": space, "prime": LAST["prime"],
            "alphabet": {"count": len(LAST["letters"]), "sha256": digest(LAST["letters"])},
            "symbols": {"count": len(LAST["symbols"]), "sha256": digest(LAST["symbols"])},
            "counts": {k: LAST.get(k, 0) for k in ("starts", "a_u_pairs", "b_symbols", "b_v_pairs",
                                                    "c_symbols", "w_symbols")},
            "instances": {"count": len(LAST["instances"]), "sha256": digest(LAST["instances"])},
            "at_p": {"count": len(LAST["at_p"]), "sha256": digest(LAST["at_p"])},
            "result": "instances at p" if LAST["at_p"] else "none at p in this search space",
            "scope": "finite: these symbols, this alphabet, this relation family; no claim beyond it"}


def rank(rows, ncols):
    """Exact rank over Q from encabulator-linear, with its certificate replayed."""
    if not rows or not ncols:
        return 0, "empty"
    return encabulator.rank(rows, ncols)["rank"], "exact"


def evaluate(E, prime):
    K = sorted({P.key(t) for t in E.values()})
    col = {k: j for j, k in enumerate(K)}
    T = {k: P.theta(E[k]) for k in K}
    J = [r for r in sorted(set().union(*T.values())) if any("x" in u for u in r)]
    rels = P.relations(E)
    cols = [dict(c) for _, _, c in rels] + [{k: 1} for k in K if "x" not in k]
    kinds = [kind for kind, _, _ in rels] + ["base"] * (len(cols) - len(rels))
    touch = {j for j, k in enumerate(K) if N.touches(E[k], prime)}
    old = [j for j in range(len(K)) if j not in touch]
    Jm = [[T[k].get(r, 0) for k in K] for r in J]
    Sm = [[c.get(k, 0) for c in cols] for k in K]
    A = N.mat(len(J), len(K), lambda i, j: Jm[i][j])
    S = N.mat(len(K), len(cols), lambda i, j: Sm[i][j])
    assert (A * S).is_zero()
    Z, null_old = N.mat(len(J), len(old), lambda i, j: Jm[i][old[j]]).nullspace()
    Zold = [[Z[old.index(i), j] if i in old else 0 for j in range(null_old)] for i in range(len(K))]
    certs, replay = {}, []

    def r(label, rows, n):
        value, kind = rank(rows, n)
        certs[label] = kind
        if rows and n:                                     # independent FLINT replay of every rank
            replay.append(N.mat(len(rows), n, lambda i, j: rows[i][j]).rank() == value)
        return value

    rJ = r("J", Jm, len(K))
    rJold = r("J_old", [[row[j] for j in old] for row in Jm], len(old))
    rS = r("S", Sm, len(cols))
    rSZ = r("S|Z", [Sm[i] + [int(v) for v in Zold[i]] for i in range(len(K))], len(cols) + null_old)
    tp = sorted(touch)
    three = [j for j, kind in enumerate(kinds) if kind == "three"]
    twenty = [j for j, kind in enumerate(kinds) if kind == "twenty-two"
              and any(col[k] in touch for k in cols[j])]
    kernel, kernel_old = len(K) - rJ, len(old) - rJold
    return dict(symbols=len(K), p_symbols=len(touch), kernel=kernel, needing_p=kernel - kernel_old,
                p_three=r("S_p3", [[Sm[i][j] for j in three] for i in tp], len(three)),
                p_all=r("S_p", [Sm[i] for i in tp], len(cols)),
                twenty_two=sum(kind == "twenty-two" for kind in kinds), twenty_two_at_p=len(twenty),
                gap=kernel - rS, inherited=rSZ - rS, new_gap=kernel - rS - (rSZ - rS),
                ranks="exact" if all(v in ("exact", "empty") for v in certs.values()) else "INEXACT",
                flint_replay="match" if all(replay) else "MISMATCH")


def main():
    global CONTENT
    arm, depth = int(sys.argv[1]), int(sys.argv[2])
    if "--encoder2" in sys.argv:
        import encoder2
        P.divisor, P.build, CONTENT = encoder2.divisor, encoder2.build2, True
    label, letters, prime = N.ARMS[arm]
    L = {str(f) for f in letters}
    t0 = time.time()
    E = P.build(depth, letters)
    pairs, found, hits, forward = search(E, L, prime)
    if "--manifest" in sys.argv:
        record = manifest(label, depth, 2 if CONTENT else 1)
        Path(sys.argv[sys.argv.index("--manifest") + 1]).write_text(json.dumps(record, indent=1) + "\n")
        print(f"  manifest: {record['result']}; symbols {record['symbols']['sha256'][:12]}, "
              f"instances {record['instances']['sha256'][:12]}", flush=True)
    print(f"arm={label} degree={depth} encoder={2 if CONTENT else 1} symbols={len(E)} solved_pairs={pairs} instances={len(found)} "
          f"forward_only={forward} touching_p={len(hits)} seconds={time.time() - t0:.0f}", flush=True)
    for k, args in list(hits.items())[:3]:
        print("  example at p:", ", ".join(P.name(t) for t in args if N.touches(t, prime))[:300])
    for name, extra in (("bounded list", {}), ("enlarged by instances at p", hits)):
        F = dict(E)
        for args in extra.values():
            for t in args:
                F.update(orbit(t))
        t0 = time.time()
        row = evaluate(F, prime)
        print(f"  {name}: " + " ".join(f"{k}={v}" for k, v in row.items()) +
              f" seconds={time.time() - t0:.0f}", flush=True)


if __name__ == "__main__":
    main()
