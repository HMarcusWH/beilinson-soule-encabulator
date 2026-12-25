"""The local problem of W3.md as an edge model and as an invariant ring (W3.md section 7).

For a finite abelian group A (written additively, identity 0 = t-value infinity):
- Edge model.
  - The points of the line L_c are the pairs X = {a, c - a}.
  - An edge is an ordered pair (X, Y) of distinct points on one line.
  - Modulo three-term relations, the P-local symbols are free on the edges: (X, Y) is <{P, X}; Y>.
  - The boundary is d(X, Y) = (1_Y - 1_X) (x) 1_X in Q[A] (x) Q[A], where 1_X = e_a + e_{c-a}.
  - K_E = ker d. R_E is spanned by the edge forms of the valid instances of E.
- Invariant ring.
  - K_G is the space of functions f(u, v, c) on A^3 with three properties:
    - f is invariant under sigma: u -> c - u and tau: v -> c - v;
    - its u-marginals sum_u f(u, v, c) vanish;
    - its c-marginals sum_c f(u, v, c) vanish.
  - The edge (X, Y) on L_c goes to (1_Y - 1_X)(u) 1_X(v) [c].
  - Lambda = Q[A^3]^G acts on K_G, and Delta(a, b) = (2 - e_(a,0,0) - e_(-a,0,0)) N_b lies in K_G. Here
    N_b = (e_(0,0,b) - 1)(e_(b,0,b) - 1)(e_(0,b,b) - 1)(e_(b,b,b) - 1).

The script checks, for each group, four things:
1. dim K_E = dim K_P - rank(three-term relations), where K_P is computed by w3local.py.
2. dim K_G = dim K_E.
3. It reports rank R_E and the gap, which is the gap of W3.md section 4. Z/3 is the exception.
4. It reports dim of the span of Lambda * Delta(a, b), the structure conjecture K = sum Lambda Delta(a, b).

    .venv/bin/python -B roadmap/w3ring.py 4 6 2,2 3        # groups as lists of cyclic orders
    .venv/bin/python -B roadmap/w3ring.py --no-structure 12
"""
from collections import Counter
from itertools import product
import json
import sys

from w3local import (Group, E_LOCAL, J_local, e_points, local_symbols, rank_fast, rank_mod, symbol_key,
                     valid)


def point(G, a, c):
    b = G.sub(c, a)
    return (a, b) if a <= b else (b, a)


def edges(G):
    out = []
    for c in G.elements():
        pts = sorted({point(G, a, c) for a in G.elements()})
        out += [(X, Y) for X in pts for Y in pts if X != Y]
    return out


def boundary(e):
    X, Y = e
    out = Counter()
    for v in X:
        for u in Y:
            out[(u, v)] += 1
        for u in X:
            out[(u, v)] -= 1
    return {k: n for k, n in out.items() if n}


def eps(G, q):
    """Edge form of the P-local part of E(q)."""
    t = e_points(G, *q)
    col = Counter()
    for s, *roles in E_LOCAL:
        vs = ["P" if r == "P" else tuple(sorted((t[r[0]], t[r[1]]))) for r in roles]
        if len(set(vs)) < 3:
            continue
        zz, pp, oo = vs
        if oo == "P":
            col[(zz, pp)] -= s
            col[(pp, zz)] -= s
        else:
            col[(pp if zz == "P" else zz, oo)] += s
    return {k: n for k, n in col.items() if n}


def edge_model(G):
    E = edges(G)
    ei = {e: i for i, e in enumerate(E)}
    rows = [boundary(e) for e in E]
    keys = sorted({k for r in rows for k in r})
    ki = {k: i for i, k in enumerate(keys)}
    rank_d = rank_mod(({ki[k]: n for k, n in r.items()} for r in rows), len(keys))
    cols = []
    for q in product(G.elements(), repeat=4):
        if valid(G, *q):
            f = eps(G, q)
            d = Counter()
            for e, n in f.items():
                for k, m in boundary(e).items():
                    d[k] += n * m
            assert not any(d.values()), ("E column not in K", q)
            if f:
                cols.append({ei[e]: n for e, n in f.items()})
    rank_R = rank_fast(cols, len(E)) if cols else 0
    return {"edges": len(E), "dim_K": len(E) - rank_d, "rank_R": rank_R, "gap": len(E) - rank_d - rank_R}


def symbol_model(G):
    """dim K_P (w3local) and the rank of the three-term relations, which lie in K_P."""
    syms = local_symbols(G)
    index = {k: i for i, k in enumerate(syms)}
    Jrows = [J_local(G, k) for k in syms]
    targets = sorted({k for r in Jrows for k in r}, key=repr)
    ti = {k: i for i, k in enumerate(targets)}
    rank_J = rank_mod(({ti[k]: v for k, v in r.items()} for r in Jrows), len(targets))
    rels = []
    for (x, y), z in syms:
        rels.append({index[symbol_key(x, y, z)]: 1, index[symbol_key(y, z, x)]: 1, index[symbol_key(x, z, y)]: 1})
    return {"dim_K_P": len(syms) - rank_J, "rank_three_term": rank_mod(iter(rels), len(syms))}


def orbits(G):
    seen, out = set(), []
    for t in product(G.elements(), repeat=3):
        if t in seen:
            continue
        u, v, c = t
        o = {t, (G.sub(c, u), v, c), (u, G.sub(c, v), c), (G.sub(c, u), G.sub(c, v), c)}
        seen |= o
        out.append(o)
    return out


def invariant_dim(G):
    cols = []
    for o in orbits(G):
        m = Counter()
        for (u, v, c) in o:
            m[("u", v, c)] += 1
            m[("c", u, v)] += 1
        cols.append(m)
    keys = sorted({k for m in cols for k in m})
    ki = {k: i for i, k in enumerate(keys)}
    return len(cols) - rank_mod(({ki[k]: n for k, n in m.items()} for m in cols), len(keys))


def mul(G, f, g):
    out = Counter()
    for a, x in f.items():
        for b, y in g.items():
            out[tuple(G.add(p, q) for p, q in zip(a, b))] += x * y
    return {k: v for k, v in out.items() if v}


def Delta(G, a, b):
    z = G.zero()
    f = Counter({(z, z, z): 2})
    f[(a, z, z)] -= 1
    f[(G.neg(a), z, z)] -= 1
    f = {k: v for k, v in f.items() if v}
    for w in [(z, z, b), (b, z, b), (z, b, b), (b, b, b)]:
        if not f or w == (z, z, z):
            return {}
        f = mul(G, f, {w: 1, (z, z, z): -1})
    return f


def structure_rank(G):
    T = list(product(G.elements(), repeat=3))
    ti = {t: i for i, t in enumerate(T)}
    orb = [{s: 1 for s in o} for o in orbits(G)]
    rows = []
    for a in G.elements():
        for b in G.elements():
            D = Delta(G, a, b)
            if D:
                rows += [{ti[k]: v for k, v in mul(G, om, D).items()} for om in orb]
    return rank_fast([r for r in rows if r], len(T))


def main(argv):
    structure = "--no-structure" not in argv
    for spec in [a for a in argv[1:] if not a.startswith("--")]:
        G = Group([int(x) for x in spec.split(",")])
        out = {"group": " x ".join(f"Z/{n}" for n in G.mods)}
        em = edge_model(G)
        sm = symbol_model(G)
        out.update(em)
        out.update(sm)
        assert em["dim_K"] == sm["dim_K_P"] - sm["rank_three_term"], "edge model != symbol model"
        out["dim_K_invariant"] = invariant_dim(G)
        assert out["dim_K_invariant"] == em["dim_K"], "invariant model != edge model"
        if structure:
            out["rank_Lambda_Delta"] = structure_rank(G)
        print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main(sys.argv)
