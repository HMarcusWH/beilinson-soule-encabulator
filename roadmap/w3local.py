"""The local weight-3 problem at an irreducible quadratic P, as a functor of the torus A = k_P^x / k^x.

Setting (roadmap/W3.md).  Symbols of t-degree <= 2 are triangles on lines of the plane of quadratic
forms.  After Step A (triangles with two irreducible vertices drop out of any kernel element), the part of
a kernel element that involves P lives on the lines L_c through P, one for each c in A.  The split points of
L_c are the pairs {a, c/a} with a in A = P^1(k) (the identity e is t = infinity), with divisor
e_a + e_{c/a} and e_e = 0.  A P-local symbol is <{x, y}; z> (zeros/poles x, y up to inversion, ones z)
for three of the points P, {a, c/a}, {b, c/b} of one line.

  K_P  = P-local combinations whose J has no component involving v_P;
  R_P  = three-term relations and the P-local parts of the family E(p_inf, p_0, p_1, q_5), whose ten
         P-symbols are listed in E_LOCAL below (derived in W3.md from the 22 arguments).

The local obstruction is Z(A) = K_P / R_P.  This script computes dim K_P, rank R_P and the gap for a
finitely generated abelian group A, written additively: a product of factors Z/n and Z, with the Z
factors truncated to a window.  For a window the gap is zero-extended: relations may use a wider window
M, and only their combinations supported inside the window N count.  Every relation is checked to lie
in K_P.  Needs python-flint only.

    .venv/bin/python -B roadmap/w3local.py cyclic N
    .venv/bin/python -B roadmap/w3local.py window N [M]      # A = Z: kernel on |a|, |c| <= N; relations from <= M
    .venv/bin/python -B roadmap/w3local.py group 0,2 N [M]   # A = Z x Z/2, and so on
"""
from collections import Counter
from itertools import product
import json
import sys

from flint import nmod_mat

ELL = 2147483629
P = "P"


class Group:
    """A finitely generated abelian group, a product of factors Z/n (n > 0) and Z (n = 0); the Z
    factors are truncated to |x| <= window.  Elements are tuples; the identity (t = infinity) is 0."""

    def __init__(self, mods, window=0):
        self.mods, self.window = tuple(mods), window

    def norm(self, a):
        return tuple(x % n if n else x for x, n in zip(a, self.mods))

    def add(self, *xs):
        return self.norm(tuple(sum(c) for c in zip(*xs)))

    def neg(self, a):
        return self.norm(tuple(-x for x in a))

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def zero(self):
        return tuple(0 for _ in self.mods)

    def elements(self):
        return list(product(*[range(n) if n else range(-self.window, self.window + 1) for n in self.mods]))

    def inside(self, *xs):
        return all(abs(x) <= self.window for a in xs for x, n in zip(a, self.mods) if not n)


def pair(G, a, c):
    a, b = G.norm(a), G.sub(c, a)
    return ("pair", min(a, b), max(a, b))


def div(G, pt):
    if pt == P:
        return Counter({P: 1})
    _, a, b = pt
    out = Counter()
    for x in (a, b):
        if any(x):
            out[x] += 1
    return out


def symbol_key(z1, z2, z3):
    """<{z1, z2}; z3>: zeros z1, poles z2 (unordered under even inversion), ones z3."""
    return (tuple(sorted((z1, z2), key=repr)), z3)


def J_local(G, key):
    """Components of J[f] = (Df ^ D(1 - f)) (x) Df that involve v_P."""
    (z1, z2), z3 = key
    Df = div(G, z1)
    Df.subtract(div(G, z2))
    Dg = div(G, z3)
    Dg.subtract(div(G, z2))
    out = Counter()
    for a, m in Df.items():
        for b, n in Dg.items():
            if a == b or not m or not n:
                continue
            lo, hi, s = (a, b, 1) if repr(a) < repr(b) else (b, a, -1)
            for c, r in Df.items():
                if r and P in (lo, hi, c):
                    out[lo, hi, c] += s * m * n * r
    return {k: v for k, v in out.items() if v}


# The ten P-symbols of E with signs: (sign, zeros, poles, ones), points named as in W3.md.
E_LOCAL = [(1, "P", ("p0", "q4"), ("q1", "q3")),
           (1, "P", ("q4", "pi"), ("p0", "q5")),
           (-1, "P", ("q2", "q4"), ("q3", "q5")),
           (1, ("q4", "pi"), ("q2", "q1"), "P"),
           (1, "P", ("p0", "pi"), ("p1", "q2")),
           (1, "P", ("p0", "q2"), ("q3", "pi")),
           (1, ("p0", "q1"), "P", ("p1", "q4")),
           (-1, "P", ("p0", "p0"), ("p1", "q3")),
           (1, ("q2", "q1"), "P", ("p0", "q5")),
           (-1, ("q1", "pi"), "P", ("p1", "q5"))]


def e_points(G, pi, p0, p1, q5):
    q1 = G.sub(G.add(p1, q5), pi)
    q2 = G.sub(G.add(p0, pi), p1)
    q3 = G.sub(G.add(p0, p0), p1)
    q4 = G.sub(G.add(p0, q5), pi)
    return dict(pi=pi, p0=p0, p1=p1, q1=q1, q2=q2, q3=q3, q4=q4, q5=q5)


def valid(G, pi, p0, p1, q5):
    """The configurations that come from a valid instance: a not in {0, 1}, w != 0, Q = P quadratic.
    In t-values (b = t): p_inf, p_0, p_1 = infinity, 0, 1, and q1 = 1/(1-a) avoids them, while
    q2, q3, q4 avoid 0; in A these say exactly the following."""
    s = G.add(p1, q5)
    return len({pi, p0, p1}) == 3 and q5 != pi and s != G.add(pi, pi) and s != G.add(pi, p0)


def e_local(G, pts):
    col = Counter()
    for s, *roles in E_LOCAL:
        vs = []
        for r in roles:
            if r == "P":
                vs.append(P)
            else:
                x, y = pts[r[0]], pts[r[1]]
                vs.append(pair(G, x, G.add(x, y)))
        if len({repr(v) for v in vs}) < 3:       # a collapsed triangle is a constant symbol: V0
            continue
        col[symbol_key(*vs)] += s
    return col


def rank_mod(rows, ncols, chunk=1200):
    basis, buf = [], []

    def flush():
        nonlocal basis, buf
        if not buf:
            return
        M = nmod_mat(len(basis) + len(buf), ncols, ELL)
        for r, row in enumerate(basis + buf):
            for j, v in row.items():
                if v:
                    M[r, j] = v % ELL
        R, rk = M.rref()
        basis = [{j: int(R[r, j]) for j in range(ncols) if int(R[r, j])} for r in range(rk)]
        buf = []
    for row in rows:
        buf.append(row)
        if len(buf) >= chunk:
            flush()
    flush()
    return len(basis)


def rank_fast(rows, ncols, seed=20261225, spread=4):
    """Rank over F_ELL of many sparse rows, by a random projection computed with FLINT alone.

    Each row is added, with random coefficients, into `spread` random rows of a K x ncols accumulator,
    K = min(#rows, ncols), and the accumulator's rank is returned.  This is rank(R M) for a sparse random
    R, so it never exceeds the true rank: this certifies a zero gap for a full complex
    with exact JS=0. A difference of two lower bounds, such as rank_R - rank_out in
    window mode, does not have this guarantee. Small cases use modular elimination."""
    rows = list(rows)
    if len(rows) <= 3000 or ncols <= 1500:
        return rank_mod(iter(rows), ncols)
    import random
    rng = random.Random(seed)
    K = min(len(rows), ncols)
    acc = [dict() for _ in range(K)]
    for row in rows:
        for i in rng.sample(range(K), spread) if K > spread else range(K):
            a, target = rng.randrange(1, ELL), acc[i]
            for j, v in row.items():
                target[j] = (target.get(j, 0) + a * v) % ELL
    M = nmod_mat(K, ncols, ELL)
    for i, row in enumerate(acc):
        for j, v in row.items():
            if v:
                M[i, j] = v
    return M.rank()


def local_symbols(G):
    """All P-local symbols: three per triangle {P, x, y} with x, y split points of one line L_c."""
    syms = {}
    for c in G.elements():
        pts = [P] + sorted({pair(G, a, c) for a in G.elements() if G.inside(a, G.sub(c, a))}, key=repr)
        for j in range(1, len(pts)):
            for k in range(j + 1, len(pts)):
                x, y, z = P, pts[j], pts[k]
                for key in (symbol_key(x, y, z), symbol_key(y, z, x), symbol_key(x, z, y)):
                    syms.setdefault(key, None)
    return sorted(syms, key=repr)


def local(G, Grel=None):
    """dim K_P on the local symbols of G, and dim (span R cap V_G) for the relations R generated in Grel
    (a larger window, or G itself): rank R - rank (R restricted to the symbols outside G)."""
    Grel = Grel or G
    inner = local_symbols(G)
    inner_set = set(inner)
    names = inner + ([k for k in local_symbols(Grel) if k not in inner_set] if Grel is not G else [])
    index = {k: i for i, k in enumerate(names)}
    n_in, N = len(inner), len(names)
    Jrows = [J_local(Grel, k) for k in inner]
    targets = sorted({k for r in Jrows for k in r}, key=repr)
    ti = {k: i for i, k in enumerate(targets)}
    rank_J = rank_mod(({ti[k]: v for k, v in r.items()} for r in Jrows), len(targets))
    rels = []
    for k in names:
        (x, y), z = k
        rels.append({index[symbol_key(x, y, z)]: 1, index[symbol_key(y, z, x)]: 1, index[symbol_key(x, z, y)]: 1})
    n_e = rejected = outside = 0
    for quad in product(Grel.elements(), repeat=4):
        if not valid(Grel, *quad):
            continue
        pts = e_points(Grel, *quad)
        if not Grel.inside(*pts.values()):
            continue
        col = e_local(Grel, pts)
        if any(key not in index for key in col):
            outside += 1
            continue
        tot = Counter()
        for key, n in col.items():
            for kk, v in J_local(Grel, key).items():
                tot[kk] += n * v
        if any(tot.values()):
            assert len(set(pts.values())) < 8, ("a generic E-local column is not in K_P", quad)
            rejected += 1
            continue
        n_e += 1
        rels.append({index[key]: n for key, n in col.items() if n})
    rank_R = rank_fast(rels, N)
    rank_out = rank_fast([{i - n_in: v for i, v in r.items() if i >= n_in} for r in rels], N - n_in) if N > n_in else 0
    met = rank_R - rank_out
    return {"symbols": n_in, "auxiliary_symbols": N - n_in, "rank_J_local": rank_J, "dim_K_P": n_in - rank_J,
            "E_instances": n_e, "E_rejected": rejected, "E_outside_window": outside,
            "spanned": met, "gap": n_in - rank_J - met}


def main():
    """cyclic N | window N [M] | group MODS N [M]   (MODS like 0,2 for Z x Z/2; N, M windows for Z factors)"""
    mode = sys.argv[1]
    if mode == "cyclic":
        n = int(sys.argv[2])
        out = local(Group([n]))
        label = {"group": f"Z/{n}"}
    else:
        mods = [0] if mode == "window" else [int(x) for x in sys.argv[2].split(",")]
        rest = sys.argv[2:] if mode == "window" else sys.argv[3:]
        n = int(rest[0])
        m = int(rest[1]) if len(rest) > 1 else n
        G = Group(mods, n)
        out = local(G, Group(mods, m) if m != n else G)
        label = {"group": " x ".join(f"Z/{k}" if k else "Z" for k in mods), "window": n, "relation_window": m}
    print(json.dumps({**label, **out}))


if __name__ == "__main__":
    main()
