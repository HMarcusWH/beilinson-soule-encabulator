"""The torus model of weight 3 at t-degree <= 2 seen from one irreducible quadratic P, with full J.

roadmap/w3local.py keeps only the P-local symbols and the components of J that involve v_P.  This script
keeps everything an instance of the family E centred at P touches, and the whole of J:

  - every triangle on a line L_c through P (c in A = k_P^x / k^x): three of the points P and the pairs
    {a, c/a}; triangles of three pairs are split symbols of t-degree 2;
  - every triangle on the line L_inf of the forms of degree <= 1, whose points are the pairs {x, e}
    (e = t = infinity is the identity of A): the symbols of t-degree 1.

Divisors: v(P) = v_P, v({x, y}) = e_x + e_y with e_e = 0.  Relations: three-term, and all 22 arguments of
each instance E(p_inf, p_0, p_1, q_5) centred at P (W3.md section 3), with the constant [a] dropped.
The full model checks each instance in ker J.  The question is whether ker J on this symbol set equals the span
of the relations. The split mode tests a weaker condition directly, using exact
sparse elimination with all exterior terms. See SPLIT-OBSTRUCTION.md for its failure, and SPLIT.md
for a different family that proves (S) over every field. A yes in the full model would mean that
every split triangle on a line through P is congruent to its
degree-1 normal form modulo relations centred at P, which gives the split part (S) of W3.md for every
field whose base-point-free lines contain irreducible points (number fields, function fields).

    .venv/bin/python -B roadmap/w3torus.py cyclic N
    .venv/bin/python -B roadmap/w3torus.py group MODS N [M]     # e.g. 0,2 4 6 for Z x Z/2
    .venv/bin/python -B roadmap/w3torus.py split MODS [N [M]]   # split triangles only, degree 1 free
    .venv/bin/python -B roadmap/w3torus.py splitcentre MODS [N [M]]   # the model at a split centre t
"""
from collections import Counter, defaultdict
from heapq import heapify, heappop, heappush
from itertools import combinations, product
from math import gcd
import json
import sys

from w3local import P, Group, e_points, rank_fast, rank_mod, symbol_key, valid
from w3local import E_LOCAL

# The ten degree-1 arguments (sign, zero, pole, one) and the split triangle of E, named as in W3.md.
E_DEG1 = [(1, "q4", "p0", "q3"), (1, "q4", "q2", "p0"), (-1, "q4", "q2", "q3"), (1, "q1", "pi", "p0"),
          (1, "q1", "p0", "p1"), (-1, "q1", "pi", "p1"), (1, "q4", "q1", "q5"), (1, "p0", "pi", "p1"),
          (1, "q2", "p0", "q3"), (1, "q2", "pi", "q5")]
E_SPLIT = [(-1, ("q4", "pi"), ("q2", "q1"), ("p0", "q5"))]


def pair_of(G, x, y):
    x, y = G.norm(x), G.norm(y)
    return ("pair", min(x, y), max(x, y))


def div(pt):
    if pt == P:
        return Counter({P: 1})
    out = Counter()
    for x in pt[1:]:
        if any(x):
            out[x] += 1
    return out


def J(key):
    (z1, z2), z3 = key
    Df = div(z1)
    Df.subtract(div(z2))
    Dg = div(z3)
    Dg.subtract(div(z2))
    out = Counter()
    for a, m in Df.items():
        for b, n in Dg.items():
            if a == b or not m or not n:
                continue
            lo, hi, s = (a, b, 1) if repr(a) < repr(b) else (b, a, -1)
            for c, r in Df.items():
                if r:
                    out[lo, hi, c] += s * m * n * r
    return {k: v for k, v in out.items() if v}


def e_column(G, pts):
    col = Counter()
    e = G.zero()

    def vertex(r):
        if r == "P":
            return P
        if isinstance(r, tuple):
            return pair_of(G, pts[r[0]], pts[r[1]])
        return pair_of(G, pts[r], e)

    for s, *roles in E_LOCAL + E_SPLIT + [(s, z, p, o) for s, z, p, o in E_DEG1]:
        vs = [vertex(r) for r in roles]
        if len({repr(v) for v in vs}) < 3:       # collapsed: a constant symbol, in V0
            continue
        col[symbol_key(*vs)] += s
    return {k: n for k, n in col.items() if n}


def symbols(G):
    """All symbols on the lines L_c (c in the window) and on L_inf, three per triangle."""
    e = G.zero()
    lines = []
    for c in G.elements():
        pts = sorted({pair_of(G, a, G.sub(c, a)) for a in G.elements() if G.inside(a, G.sub(c, a))}, key=repr)
        lines.append([P] + pts)
    lines.append(sorted({pair_of(G, x, e) for x in G.elements()}, key=repr))
    out = {}
    for pts in lines:
        for x, y, z in combinations(pts, 3):
            for key in (symbol_key(x, y, z), symbol_key(y, z, x), symbol_key(x, z, y)):
                out.setdefault(key, None)
    return sorted(out, key=repr)


def run(G, Grel=None):
    Grel = Grel or G
    inner = symbols(G)
    inner_set = set(inner)
    names = inner + ([k for k in symbols(Grel) if k not in inner_set] if Grel is not G else [])
    index = {k: i for i, k in enumerate(names)}
    n_in, N = len(inner), len(names)
    Jrows = [J(k) for k in inner]
    targets = sorted({t for r in Jrows for t in r}, key=repr)
    ti = {t: i for i, t in enumerate(targets)}
    rank_J = rank_fast([{ti[t]: v for t, v in r.items()} for r in Jrows], len(targets))
    rels = []
    for k in names:
        (x, y), z = k
        rels.append({index[symbol_key(x, y, z)]: 1, index[symbol_key(y, z, x)]: 1, index[symbol_key(x, z, y)]: 1})
    n_e = outside = 0
    for quad in product(Grel.elements(), repeat=4):
        if not valid(Grel, *quad):
            continue
        pts = e_points(Grel, *quad)
        if not Grel.inside(*pts.values()):
            continue
        col = e_column(Grel, pts)
        if any(k not in index for k in col):
            outside += 1
            continue
        tot = Counter()
        for k, n in col.items():
            for t, v in J(k).items():
                tot[t] += n * v
        assert not any(tot.values()), ("an instance of E is not in ker J", quad)
        n_e += 1
        rels.append({index[k]: n for k, n in col.items()})
    rank_R = rank_fast(rels, N)
    rank_out = rank_fast([{i - n_in: v for i, v in r.items() if i >= n_in} for r in rels], N - n_in) if N > n_in else 0
    met = rank_R - rank_out
    return {"symbols": n_in, "auxiliary_symbols": N - n_in, "rank_J": rank_J, "kernel": n_in - rank_J,
            "E_instances": n_e, "E_outside_window": outside, "spanned": met, "gap": n_in - rank_J - met}


def is_degree_one(G, k):
    (x, y), z = k
    e = G.zero()
    return all(v != P and e in v[1:] for v in (x, y, z))


def _split_coordinates(G, column):
    """Eliminate only degree one and the three-term sum on each triangle."""
    out = Counter()
    for key, value in column.items():
        if is_degree_one(G, key):
            continue
        (x, y), z = key
        tri = tuple(sorted((x, y, z), key=repr))
        i = tri.index(z)
        if i == 2:
            out[tri, 0] -= value
            out[tri, 1] -= value
        else:
            out[tri, i] += value
    return {k: v for k, v in out.items() if v}


def _sparse_basis(cols):
    """Consume cols by exact integer elimination over Q, using short columns first."""
    at = defaultdict(set)
    heap = []
    for i, col in enumerate(cols):
        if col:
            heap.append((len(col), i))
            for k in col:
                at[k].add(i)
    heapify(heap)
    pivots = []
    while heap:
        size, i = heappop(heap)
        v = cols[i]
        if len(v) != size:
            continue
        f = min(v, key=lambda k: len(at[k]))
        pivots.append((f, v))
        cols[i] = {}
        for k in v:
            at[k].remove(i)
        for j in list(at[f]):
            w = cols[j]
            a, b = v[f], w[f]
            d = gcd(a, b)
            a, b = a // d, b // d
            if a != 1:
                for k in w:
                    w[k] *= a
            for k, c in v.items():
                x = w.get(k, 0) - b*c
                if x:
                    if k not in w:
                        at[k].add(j)
                    w[k] = x
                else:
                    at[k].remove(j)
                    del w[k]
            if w:
                if a != 1 or len(w) < 4:
                    d = gcd(*w.values())
                    if d > 1:
                        for k in w:
                            w[k] //= d
                heappush(heap, (len(w), j))
    return pivots


def split_reach(G, Grel):
    """Dimension over Q of split targets modulo degree one, three-term and E.

    For relations restrict the eight labels, never their pair sums. Every nontrivial exterior
    coefficient of a relation must cancel. Compute one exact quotient and
    reuse it for the joint rank and the ranks on individual lines.
    """
    if G.mods != Grel.mods or G.window > Grel.window:
        raise ValueError("the relation window must contain the inner window")
    index = {}

    def encode(col):
        return {index.setdefault(k, len(index)): c for k, c in _split_coordinates(Grel, col).items()}

    lines = {}
    for k in symbols(G):
        (x, y), z = k
        if P not in (x, y, z) and not is_degree_one(G, k):
            lines.setdefault(G.add(*x[1:]), []).append(encode({k: 1}))

    relations = []
    for quad in product(Grel.elements(), repeat=4):
        if valid(Grel, *quad):
            pts = e_points(Grel, *quad)
            if Grel.inside(*pts.values()):
                relations.append(encode(e_column(Grel, pts)))

    basis = _sparse_basis(relations)

    def project(col):
        for f, v in basis:
            if f not in col:
                continue
            a, b = v[f], col[f]
            for k in col:
                col[k] *= a
            for k, c in v.items():
                x = col.get(k, 0) - b*c
                if x:
                    col[k] = x
                else:
                    del col[k]
            d = gcd(*col.values())
            if d > 1:
                for k in col:
                    col[k] //= d
        return col

    all_cols = []
    per_line = {}
    for c, cols in sorted(lines.items()):
        reduced = [project(v) for v in cols]
        all_cols.extend(v.copy() for v in reduced)
        gap = len(_sparse_basis(reduced))
        if gap:
            per_line[str(c)] = gap
    total = len(_sparse_basis(all_cols))
    return {"split_symbols": len(all_cols), "not_reached": total, "not_reached_per_line": per_line}


# The same model at a split centre: Q0 = t, with roots 0 and infinity, and t-values in Gamma u {0, inf}
# for a window Gamma of a group (k^x, written additively).  Lines through Q0: L_c (c in Gamma) and the
# degree-1 line L_inf, which now passes through Q0 (the form t).  The line L_0 = {t * l} has a base
# point, so its triangles are not canonical (they repeat those of L_inf) and are left out.  Divisors:
# e_x for x in Gamma, e_0 for t = 0, nothing for infinity.

ZERO, INF = "0", "inf"


def split_pair(x, y):
    a, b = sorted((x, y), key=repr)
    return ("pair", a, b)


Q0 = split_pair(ZERO, INF)


def split_div(v):
    out = Counter()
    for x in v[1:]:
        if x != INF:
            out[x] += 1
    return out


def split_J(key):
    (z1, z2), z3 = key
    Df = split_div(z1)
    Df.subtract(split_div(z2))
    Dg = split_div(z3)
    Dg.subtract(split_div(z2))
    out = Counter()
    for a, m in Df.items():
        for b, n in Dg.items():
            if a == b or not m or not n:
                continue
            lo, hi, s = (a, b, 1) if repr(a) < repr(b) else (b, a, -1)
            for c, r in Df.items():
                if r:
                    out[lo, hi, c] += s * m * n * r
    return {k: v for k, v in out.items() if v}


def split_symbols(G):
    els = G.elements()
    lines = [[Q0] + sorted({split_pair(a, G.sub(c, a)) for a in els if G.inside(G.sub(c, a))}, key=repr)
             for c in els]
    lines.append(sorted({split_pair(x, INF) for x in els + [ZERO, INF]}, key=repr))
    out = {}
    for pts in lines:
        for x, y, z in combinations(pts, 3):
            for key in (symbol_key(x, y, z), symbol_key(y, z, x), symbol_key(x, z, y)):
                out.setdefault(key, None)
    return sorted(out, key=repr)


def split_e_column(pts):
    col = Counter()

    def vertex(r):
        if r == "P":
            return Q0
        if isinstance(r, tuple):
            return split_pair(pts[r[0]], pts[r[1]])
        return split_pair(pts[r], INF)

    for s, *roles in E_LOCAL + E_SPLIT + list(E_DEG1):
        vs = [vertex(r) for r in roles]
        if len({repr(v) for v in vs}) == 3:
            col[symbol_key(*vs)] += s
    return {k: n for k, n in col.items() if n}


def split_centre(G, Grel):
    """Gap of the full model at the split centre Q0, zero-extended from the window of G."""
    inner = split_symbols(G)
    iset = set(inner)
    names = inner + [k for k in split_symbols(Grel) if k not in iset]
    index = {k: i for i, k in enumerate(names)}
    n_in, N = len(inner), len(names)
    Jrows = [split_J(k) for k in inner]
    targets = sorted({t for r in Jrows for t in r}, key=repr)
    ti = {t: i for i, t in enumerate(targets)}
    rank_J = rank_fast([{ti[t]: v for t, v in r.items()} for r in Jrows], len(targets))
    rels = []
    for k in names:
        (x, y), z = k
        rels.append({index[symbol_key(x, y, z)]: 1, index[symbol_key(y, z, x)]: 1, index[symbol_key(x, z, y)]: 1})
    n_e = 0
    for quad in product(Grel.elements(), repeat=4):
        if not valid(Grel, *quad):
            continue
        pts = e_points(Grel, *quad)
        if not Grel.inside(*pts.values()):
            continue
        col = split_e_column(pts)
        if any(k not in index for k in col):
            continue
        tot = Counter()
        for k, n in col.items():
            for t, v in split_J(k).items():
                tot[t] += n * v
        assert not any(tot.values()), ("an instance of E at Q0 is not in ker J", quad)
        n_e += 1
        rels.append({index[k]: v for k, v in col.items()})
    rank_R = rank_fast(rels, N)
    rank_out = rank_fast([{i - n_in: v for i, v in r.items() if i >= n_in} for r in rels], N - n_in) if N > n_in else 0
    return {"symbols": n_in, "rank_J": rank_J, "kernel": n_in - rank_J, "E_instances": n_e,
            "gap": n_in - rank_J - (rank_R - rank_out)}


def main():
    mode = sys.argv[1]
    if mode in ("split", "splitcentre"):
        mods = [int(x) for x in sys.argv[2].split(",")]
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        m = int(sys.argv[4]) if len(sys.argv) > 4 else n
        run_ = split_reach if mode == "split" else split_centre
        print(json.dumps({"group": sys.argv[2], "window": n, "relation_window": m,
                          **run_(Group(mods, n), Group(mods, m))}))
        return
    if mode == "cyclic":
        n = int(sys.argv[2])
        out, label = run(Group([n])), {"group": f"Z/{n}"}
    else:
        mods = [int(x) for x in sys.argv[2].split(",")]
        n = int(sys.argv[3])
        m = int(sys.argv[4]) if len(sys.argv) > 4 else n
        G = Group(mods, n)
        out = run(G, Group(mods, m) if m != n else G)
        label = {"group": " x ".join(f"Z/{k}" if k else "Z" for k in mods), "window": n, "relation_window": m}
    print(json.dumps({**label, **out}))


if __name__ == "__main__":
    main()
