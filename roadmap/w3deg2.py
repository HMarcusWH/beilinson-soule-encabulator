"""Weight 3 on the degree-2 pencils: (G3) for all symbols of t-degree <= 2 over F_p, exhaustively.

(G3) asks that ker J = V0 + R, with J[f] = (D f ^ D(1 - f)) (x) D f, D the divisor on the monic
irreducibles of F_p[t], V0 the constant symbols and R the span of the KRS relations (39)-(41):
even inversion [f] = [1/f], the three-term relation [f] + [1 - f] + [1 - 1/f] = [1], and Goncharov's
22-term relation R(a, b, c) (encoded exactly as campaign22/pilot/pilot.py:rel22).

Over a finite field F_p^x is torsion, so rationally the constants drop out of every tensor, and by
KRS Thm 10.9(i) the statement is true: the new part of A(F_p(t)) is a sum of K_4^(2) of finite
fields, which is 0.  The question here is the one W2 asked at weight 2: do relations whose arguments
all have t-degree <= 2 already close the kernel on the symbols of t-degree <= 2?

    .venv/bin/python -B roadmap/w3deg2.py field P [--family E [--constant A]] [--aux D] [--types 011,111]
                                                  [--maxdeg 3 [--level 2]] [--certify DIR]
    .venv/bin/python -B roadmap/w3deg2.py split P     # the split part, with all-split instances of E only
    .venv/bin/python -B roadmap/w3deg2.py stepA P     # Step A and the P-local dimensions of W3.md section 3

Symbols are inversion classes {f, 1/f} of nonconstant f of t-degree <= 2; constants are dropped
(they are V0).  A 22-term instance is used when a, b, c and U_1, U_2, U_3 have t-degree <= 2 and the
other arguments have t-degree <= D (default 2).  With D > 2 the instance may introduce auxiliary
symbols, and the gap is measured on the degree-<=2 kernel: dim ker J|_S - dim(span R  cap  V_S).
--maxdeg 3 does the same for t-degree <= 3, and --level 2 keeps only the symbols whose f and 1 - f have
no prime of degree above 2.
Ranks are modular (prime ELL); since every column is checked to satisfy J = 0 exactly over Z,
a modular gap of 0 is a proof for the full complex. With exterior symbols the span
uses a rank difference, so a zero auxiliary gap alone is only evidence.
"""
import argparse
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
import sys
import time

from flint import nmod_poly

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w2deg2 import ELL, Field, rank_mod  # noqa: E402


class W3:
    def __init__(self, p):
        self.F = Field(p)
        self.p = p
        self.factor_cache = {}

    def key(self, f):
        return self.F.key(f)

    def ikey(self, f):
        """Inversion class key (even inversion: [f] = [1/f])."""
        return min(self.F.key(f), self.F.key(self.F.inv(f)))

    def is_const(self, f):
        return f[0].degree() <= 0 and f[1].degree() <= 0

    def D(self, f):
        out = Counter()
        for poly, s in ((f[0], 1), (f[1], -1)):
            if poly.degree() <= 0:
                continue
            k = tuple(int(c) for c in poly.coeffs())
            if k not in self.factor_cache:
                self.factor_cache[k] = [(tuple(int(c) for c in q.coeffs()), e) for q, e in poly.factor()[1]]
            for q, e in self.factor_cache[k]:
                out[q] += s * e
        return Counter({q: e for q, e in out.items() if e})

    def J(self, f):
        """(Df ^ D(1-f)) (x) Df as a dict {(P, Q, R): n} with P < Q."""
        Df = self.D(f)
        Dg = self.D(self.F.turn(f))
        out = Counter()
        for a, m in Df.items():
            for b, n in Dg.items():
                if a == b:
                    continue
                lo, hi, s = (a, b, 1) if a < b else (b, a, -1)
                for c, r in Df.items():
                    out[lo, hi, c] += s * m * n * r
        return {k: v for k, v in out.items() if v}


def functions(W, maxdeg):
    """All nonconstant normalized f of t-degree <= maxdeg, and the nonzero constants."""
    F, p = W.F, W.p
    polys = [nmod_poly(list(c), p) for k in range(maxdeg + 1) for c in product(range(p), repeat=k + 1) if c[-1]]
    monic = [q for q in polys if int(q.coeffs()[-1]) == 1]
    out = []
    for n in polys:
        for d in monic:
            if n.gcd(d) != F.one:
                continue
            out.append(F.norm(n, d))
    return out


def other(F, x, y):
    """1 + (x - 1) y."""
    return F.norm(x[1] * y[1] + (x[0] - x[1]) * y[0], x[1] * y[1])


def rel22(F, a, b, c):
    """KRS (41) as in campaign22/pilot/pilot.py:rel22, without the -3[1] term (a constant)."""
    v = [a, b, c]
    u = [other(F, v[i - 1], v[i]) for i in range(3)]
    if any(x is None for x in u):
        return None
    minus = F.norm(F.c(-1), F.one)
    out = []
    for i in range(3):
        A, B, C = v[i], v[(i + 1) % 3], v[i - 1]
        U, Wv = u[i], u[i - 1]
        Ui, Ai, Bi, Ci = F.inv(U), F.inv(A), F.inv(B), F.inv(C)
        out += [(1, U),
                (1, F.mul(F.mul(U, Ci), Ai)),
                (1, F.mul(F.mul(Wv, Ui), Bi)),
                (-1, F.mul(U, Ci)),
                (1, F.mul(F.mul(F.mul(minus, Wv), A), Ui)),
                (-1, F.mul(F.mul(F.mul(Wv, Ui), Bi), Ci)),
                (1, A)]
    out.append((1, F.mul(F.mul(F.mul(minus, a), b), c)))
    return out


def family_E(F, p, constant=None):
    """The one-variable family E(a, u, w; g): R(a, b, c) with a in F_p - {0, 1}, b = g(t) Mobius and
    c = u + w/b, w != 0.  All 22 arguments have t-degree <= 2 (roadmap/W3.md)."""
    mobius = {}
    for al, be, ga, de in product(range(p), repeat=4):
        if (al * de - be * ga) % p:
            g = F.norm(F.c(al) * F.t + F.c(be), F.c(ga) * F.t + F.c(de))
            mobius.setdefault(F.key(g), g)
    for a in ([constant] if constant else range(2, p)):
        A = F.norm(F.c(a), F.one)
        for b in mobius.values():
            for u in range(p):
                for w in range(1, p):
                    c = F.norm(F.c(u) * b[0] + F.c(w) * b[1], b[0])
                    yield rel22(F, A, b, c)


def max_prime_degree(W, f):
    """Largest degree of an irreducible factor of f or of 1 - f."""
    g = W.F.turn(f)
    return max([len(q) - 1 for q in list(W.D(f)) + list(W.D(g))] or [0])


def field(p, aux=2, certify=None, log=print, types=None, family=None, maxdeg=2, level=None, constant=None):
    t0 = time.time()
    W = W3(p)
    F = W.F
    base = functions(W, maxdeg)
    if level:
        base = [f for f in base if W.is_const(f) or max_prime_degree(W, f) <= level]
    aux = max(aux, maxdeg)
    E = [f for f in base if not W.is_const(f)]
    consts = [f for f in base if W.is_const(f)]
    # symbols S: inversion classes of nonconstant degree <= 2 functions
    S_names = sorted({W.ikey(f) for f in E})
    index = {k: i for i, k in enumerate(S_names)}
    N = len(S_names)
    rep = {}
    for f in E:
        rep.setdefault(W.ikey(f), f)
    primes = sorted({q for f in E for q in W.D(f)})
    # J on S
    Jrows = [W.J(rep[k]) for k in S_names]
    targets = sorted({k for r in Jrows for k in r})
    tindex = {k: i for i, k in enumerate(targets)}
    rank_J = rank_mod(({tindex[k]: v for k, v in r.items()} for r in Jrows), len(targets))
    kernel = N - rank_J
    log(f"F_{p}: {N} symbols, {len(primes)} primes, rank J = {rank_J}, kernel {kernel}  [{time.time()-t0:.0f}s]")

    aux_index = {}

    def column(terms):
        col = Counter()
        for s, f in terms:
            if f is None:
                return None
            if W.is_const(f):
                continue
            if F.degree(f) > aux or (level and max_prime_degree(W, f) > level):
                return None
            k = W.ikey(f)
            if k in index:
                col[index[k]] += s
            else:
                j = aux_index.setdefault(k, N + len(aux_index))
                col[j] += s
        return {i: n for i, n in col.items() if n}

    def J_of(col):
        tot = Counter()
        for i, n in col.items():
            k = S_names[i] if i < N else aux_keys[i]
            for kk, v in W.J(rep[k] if i < N else aux_rep[k]).items():
                tot[kk] += n * v
        return {k: v for k, v in tot.items() if v}

    cols = {}
    stats = Counter()
    # three-term relations
    for k in S_names:
        f = rep[k]
        c = column([(1, f), (1, F.turn(f)), (1, F.turn(F.inv(f)))])
        assert c is not None
        if c:
            cols.setdefault(tuple(sorted(c.items())), "three")
    stats["three"] = len(cols)
    if family == "E":
        n_inst = 0
        for terms in family_E(F, p, constant):
            if terms is None:
                continue
            c = column(terms)
            assert c is not None, "an argument of E has t-degree > 2"
            n_inst += 1
            if c:
                cols.setdefault(tuple(sorted(c.items())), "E")
        stats["22 instances"] = n_inst
    # 22-term instances: a, b, c and the U's in A = E + constants
    A = E + consts if family is None else []
    if types:
        top = max(int(ch) for ty in types for ch in ty)
        A = [f for f in A if F.degree(f) <= top]
    akey = {F.key(f): i for i, f in enumerate(A)}
    # An edge i -> j needs U = other(A_i, A_j) of degree <= 2 and, since with C = A_i and A = A_j the
    # arguments U/C and U/(CA) depend on this edge only, those of degree <= aux.
    succ = defaultdict(set)
    for i, x in enumerate(A):
        for j, y in enumerate(A):
            u = other(F, x, y)
            if u is None or F.degree(u) > maxdeg:
                continue
            uc = F.div(u, x)
            if F.degree(uc) <= aux and F.degree(F.div(uc, y)) <= aux:
                succ[i].add(j)
    pred = defaultdict(set)
    for i, js in succ.items():
        for j in js:
            pred[j].add(i)
    log(f"  {sum(len(v) for v in succ.values())} edges among {len(A)} parameters  [{time.time()-t0:.0f}s]")
    aux_rep = {}
    tried = 0
    for i in range(len(A)):
        for j in succ[i]:
            if j < i:
                continue
            for k in succ[j] & pred[i]:
                if k < i:
                    continue
                if types and "".join(sorted(str(F.degree(A[x])) for x in (i, j, k))) not in types:
                    continue
                tried += 1
                terms = rel22(F, A[i], A[j], A[k])
                if terms is None:
                    continue
                for s, f in terms:
                    if f is not None and not W.is_const(f) and F.degree(f) <= aux and W.ikey(f) not in index:
                        aux_rep.setdefault(W.ikey(f), f)
                c = column(terms)
                if c is None:
                    stats["22 rejected"] += 1
                    continue
                stats["22 instances"] += 1
                if c:
                    cols.setdefault(tuple(sorted(c.items())), "22")
    aux_keys = {j: k for k, j in aux_index.items()}
    log(f"  {tried} triangles, {stats['22 instances']} instances, {len(cols)} distinct columns, "
        f"{len(aux_index)} auxiliary symbols  [{time.time()-t0:.0f}s]")
    # every column must vanish under J exactly
    for c in cols:
        assert not J_of(dict(c)), ("column not closed", cols[c])
    M = N + len(aux_index)
    allcols = [dict(c) for c in cols]
    rank_all = rank_mod(iter(allcols), M)
    if aux_index:
        rank_aux = rank_mod(({i - N: n for i, n in c.items() if i >= N} for c in allcols), len(aux_index))
    else:
        rank_aux = 0
    spanned = rank_all - rank_aux
    three_only = rank_mod((dict(c) for c, kind in cols.items() if kind == "three"), M)
    out = {"field": f"F_{p}", "maxdeg": maxdeg, "level": level, "aux_degree": aux, "types": sorted(types) if types else "all",
           "family": (family + (f" (a = {constant})" if constant else "")) if family else "all 22-term instances", "symbols": N, "primes": len(primes), "rank_J": rank_J,
           "kernel": kernel, "three_term_columns": stats["three"], "rank_three_term": three_only,
           "triangles": tried, "instances_22": stats["22 instances"], "rejected_22": stats["22 rejected"],
           "distinct_columns": len(cols), "auxiliary_symbols": len(aux_index),
           "spanned_in_S": spanned, "gap_bound": kernel - spanned, "seconds": round(time.time() - t0)}
    if certify and not aux_index:
        out["certificate"] = certify_gap(W, S_names, rep, Jrows, targets, allcols, Path(certify))
    return out


def certify_gap(W, S_names, rep, Jrows, targets, allcols, folder):
    import encabulator
    folder.mkdir(parents=True, exist_ok=True)
    tindex = {k: i for i, k in enumerate(targets)}
    N = len(S_names)
    Jd = [[0] * N for _ in targets]
    for i, r in enumerate(Jrows):
        for k, v in r.items():
            Jd[tindex[k]][i] = v
    Sd = [[c.get(i, 0) for c in allcols] for i in range(N)]
    reply = encabulator.gap(Jd, Sd, N, folder=folder, out=folder / "gap.json")
    (folder / "symbols.json").write_text(json.dumps([list(map(list, k)) for k in S_names]))
    return {k: v for k, v in reply.items() if k in ("gap", "rank_J", "rank_S", "kernel_dimension", "checked")}


def split_only(p):
    """The split part over F_p: symbols of t-degree <= 2 whose f and 1 - f split into linear factors, and
    the instances of E all of whose 22 arguments are split (constants dropped).  Gap = dim ker J - rank."""
    W = W3(p)
    F = W.F

    def split(f):
        return all(len(q) == 2 for q in list(W.D(f)) + list(W.D(F.turn(f))))

    syms = {}
    for f in functions(W, 2):
        if not W.is_const(f) and split(f):
            syms.setdefault(W.ikey(f), f)
    names = sorted(syms)
    index = {k: i for i, k in enumerate(names)}
    Jrows = [W.J(syms[k]) for k in names]
    targets = sorted({t for r in Jrows for t in r})
    ti = {t: i for i, t in enumerate(targets)}
    rank_J = rank_mod(({ti[t]: v for t, v in r.items()} for r in Jrows), len(targets))
    rows = []
    for k in names:
        row = Counter()
        f = syms[k]
        for x in (f, F.turn(f), F.turn(F.inv(f))):
            if not W.is_const(x):
                row[index[W.ikey(x)]] += 1
        rows.append(dict(row))
    cols = set()
    for inst in family_E(F, p):
        if inst is None:
            continue
        col = Counter()
        for s, f in inst:
            if not W.is_const(f):
                col[W.ikey(f)] += s
        if all(k in index for k in col):
            cols.add(tuple(sorted((index[k], v) for k, v in col.items() if v)))
    for c in cols:
        tot = Counter()
        for i, v in c:
            for t, n in W.J(syms[names[i]]).items():
                tot[t] += v * n
        assert not any(tot.values())
    rank = rank_mod(iter(rows + [dict(c) for c in cols]), len(names))
    return {"field": f"F_{p}", "split_symbols": len(names), "rank_J": rank_J, "kernel": len(names) - rank_J,
            "split_E_columns": len(cols), "gap": len(names) - rank_J - rank}


def step_a(p):
    """Step A and the P-local dimensions of roadmap/W3.md section 3, computed directly over F_p.

    Step A: the projection of ker J to the symbols with two or more irreducible vertices equals the
    projection of the three-term relations there.  For the first irreducible P: the number of P-local
    symbols, dim K_P modulo three-term relations, and the dimension of the projection of ker J to the
    P-local symbols modulo three-term relations (equal to dim K_P when every element of K_P extends to
    a kernel element)."""
    from flint import nmod_mat
    W = W3(p)
    F = W.F
    rep = {}
    for f in functions(W, 2):
        if not W.is_const(f):
            rep.setdefault(W.ikey(f), f)
    S = sorted(rep)
    index = {k: i for i, k in enumerate(S)}
    N = len(S)

    def irreducible(q):
        return len(q) == 3 and all((q[0] + q[1] * r + q[2] * r * r) % p for r in range(p))

    def irr_vertices(f):
        out = set()
        for poly in (f[0], f[1], F.turn(f)[0]):
            if poly.degree() == 2:
                inv = pow(int(poly.coeffs()[-1]), -1, p)
                q = tuple(int(c) * inv % p for c in poly.coeffs())
                if irreducible(q):
                    out.add(q)
        return out

    irr = [irr_vertices(rep[k]) for k in S]
    Jrows = [W.J(rep[k]) for k in S]
    targets = sorted({t for r in Jrows for t in r})
    ti = {t: i for i, t in enumerate(targets)}
    A = nmod_mat(len(targets), N, ELL)
    for i, r in enumerate(Jrows):
        for t, v in r.items():
            A[ti[t], i] = v % ELL
    X, nullity = A.nullspace()
    ker = [{i: int(X[i, j]) for i in range(N) if int(X[i, j])} for j in range(nullity)]
    three = []
    for k in S:
        f, c = rep[k], Counter()
        for g in (f, F.turn(f), F.turn(F.inv(f))):
            if not W.is_const(g):
                c[index[W.ikey(g)]] += 1
        three.append(dict(c))

    def rank_on(rows, cols):
        ci = {c: j for j, c in enumerate(cols)}
        return rank_mod(({ci[i]: v for i, v in r.items() if i in ci} for r in rows), len(cols))

    multi = [i for i in range(N) if len(irr[i]) >= 2]
    P = min(q for s in irr for q in s)
    loc = [i for i in range(N) if irr[i] == {P}]
    comp = sorted({t for i in loc for t in Jrows[i] if P in t})
    cj = {t: j for j, t in enumerate(comp)}
    KP = len(loc) - rank_mod(({cj[t]: v for t, v in Jrows[i].items() if P in t} for i in loc), len(comp))
    r3_loc = rank_on(three, loc)
    out = {"field": f"F_{p}", "kernel": nullity,
           "multi_irreducible_symbols": len(multi), "rank_kernel_on_multi": rank_on(ker, multi),
           "rank_three_term_on_multi": rank_on(three, multi), "rank_both_on_multi": rank_on(ker + three, multi),
           "P": list(P), "P_local_symbols": len(loc), "dim_K_P": KP, "dim_K_P_mod_three_term": KP - r3_loc,
           "kernel_projection_mod_three_term": rank_on(ker + three, loc) - r3_loc}
    out["step_A"] = out["rank_both_on_multi"] == out["rank_three_term_on_multi"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["field", "split", "stepA"])
    ap.add_argument("p", type=int)
    ap.add_argument("--aux", type=int, default=2)
    ap.add_argument("--certify")
    ap.add_argument("--types", help="comma-separated sorted degree profiles of (a, b, c), e.g. 011,111")
    ap.add_argument("--family", choices=["E"], help="use only the family E(a, u, w; g) of roadmap/W3.md")
    ap.add_argument("--maxdeg", type=int, default=2, help="largest t-degree of a symbol (default 2)")
    ap.add_argument("--level", type=int, help="only symbols whose f and 1 - f have primes of degree <= LEVEL")
    ap.add_argument("--constant", type=int, help="with --family E: only the instances with this constant a")
    args = ap.parse_args()
    assert args.p % 2 == 1 or (args.p == 2 and args.cmd == "field" and args.family is None)
    if args.cmd == "split":
        print(json.dumps(split_only(args.p)))
        return
    if args.cmd == "stepA":
        print(json.dumps(step_a(args.p)))
        return
    types = set(args.types.split(",")) if args.types else None
    print(json.dumps(field(args.p, args.aux, args.certify, log=lambda s: print(s, file=sys.stderr, flush=True),
                           types=types, family=args.family, maxdeg=args.maxdeg, level=args.level,
                           constant=args.constant)))


if __name__ == "__main__":
    main()
