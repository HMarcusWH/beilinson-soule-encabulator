"""Exact certificate for the anti-invariant gap of an odd_grow.py list.

gap = dim ker J^- - rank S^-, with S^- (anti-symmetrized relations) inside ker J^-.
  * Upper bound: Encabulator ranks modulo a prime are lower bounds on rational ranks, so the modular gap
    bounds the rational gap from above (odd_grow.py).
  * Lower bound (this script): vectors v_1..v_g with J^- v_i = 0 exactly, functionals w_1..w_g with
    w_j . s = 0 exactly for every relation row s, and det(w_j . v_i) != 0 exactly. Then the v_i are
    independent modulo the span of the relations, so gap >= g.
Kernels are taken modulo 2^61 - 1 (python-flint nmod_mat) and lifted by rational reconstruction; every
identity is then verified over Q. --out writes the list and its certificate as an evidence file
(evidence.py, which also replays it exactly).

Run from the repository root:
  .venv/bin/python -B roadmap/odd_certify.py CURVE --u N --rounds R [--w N] [--points N --slopes N] [--twin]
      [--out FILE.json.gz]
"""
from fractions import Fraction
from pathlib import Path
import random
import sys
import time

from flint import nmod_mat

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anti_invariant as AI  # noqa: E402
import odd_grow as G  # noqa: E402

P, N = G.P, G.N
MOD = 2**61 - 1


def reconstruct(r, m=MOD):
    """n/d = r mod m with |n|, d <= sqrt(m/2), or None."""
    bound = int((m // 2) ** 0.5)
    a0, a1, b0, b1 = m, r % m, 0, 1
    while a1 > bound:
        q = a0 // a1
        a0, a1, b0, b1 = a1, a0 - q * a1, b1, b0 - q * b1
    if b1 == 0 or abs(b1) > bound:
        return None
    return Fraction(a1, b1)


def kernel(rows, ncols):
    """Basis of {v : row . v = 0 for all rows} modulo MOD, as an nmod_mat with one basis vector per column.
    Sparse rows are written straight into FLINT; no dense Python copy is made."""
    A = nmod_mat(max(len(rows), 1), ncols, MOD)
    for i, r in enumerate(rows):
        for c, v in r.items():
            A[i, c] = v % MOD
    X, nullity = A.nullspace()
    Kb = nmod_mat(ncols, max(nullity, 1), MOD)
    for j in range(nullity):
        for i in range(ncols):
            e = X[i, j]
            if int(e):
                Kb[i, j] = e
    return Kb, nullity


def column(Kb, j):
    return [int(Kb[i, j]) for i in range(Kb.nrows())]


def lift(vec):
    out = [reconstruct(e) for e in vec]
    if any(e is None for e in out):
        return None
    return out


def main():
    curve = sys.argv[1]
    arg = lambda name, d: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
    random.seed(20261222)
    prime, lists = G.grow(curve, int(arg("--u", 4)), int(arg("--rounds", 2)), "--deg2" in sys.argv, 0,
                          lambda m: None, int(arg("--w", 0)), int(arg("--points", 0)), int(arg("--slopes", 2)), "--twin" in sys.argv)
    E = lists[-1][1]
    res = certify(E, prime, curve)
    if "--out" in sys.argv:
        import evidence as EV
        EV.save(arg("--out", None), curve, prime, E, [EV.stage("certificate", len(E), res)], EV.command())


def system(E, prime):
    """The anti-invariant system of a list: the swapped pairs {k, sigma k} (column j <-> pairs[j]), the rows of
    J^- on them, and the anti-symmetrized relation rows (with their kinds)."""
    K = sorted({P.key(t) for t in E.values()})
    image = {k: P.key(AI.sigma(E[k])) for k in K}
    pairs = sorted({tuple(sorted((k, image[k]))) for k in K if image[k] != k})
    pidx = {pr: n for n, pr in enumerate(pairs)}
    T = {k: {r: v for r, v in P.theta(E[k]).items() if v and any("x" in u for u in r)} for k in K}
    touch = {k for k in K if N.touches(E[k], prime)}
    rowsJ = {}
    for n, (a, b) in enumerate(pairs):
        for k, sgn in ((a, 1), (b, -1)):
            for r, v in T[k].items():
                rowsJ.setdefault(r, {})
                rowsJ[r][n] = rowsJ[r].get(n, 0) + sgn * v
    rowsJ = [r for r in rowsJ.values() if any(r.values())]
    rels, _ = G.relations(E)
    rowsS, kinds = [], []
    for kind, _, c in rels:
        row = {}
        for k, n in c.items():
            if image[k] != k:
                pr = tuple(sorted((k, image[k])))
                row[pidx[pr]] = row.get(pidx[pr], 0) + (n if k == pr[0] else -n)
        row = {j: v for j, v in row.items() if v}
        if row:
            rowsS.append(row)
            kinds.append(kind)
    return {"pairs": pairs, "pidx": pidx, "touch": touch, "rowsJ": rowsJ, "rowsS": rowsS, "kinds": kinds,
            "rels": rels}


def determinant(M):
    """Exact determinant of a square matrix of Fractions, by elimination."""
    det, Mx, g = Fraction(1), [row[:] for row in M], len(M)
    for c in range(g):
        piv = next((r for r in range(c, g) if Mx[r][c] != 0), None)
        if piv is None:
            return Fraction(0)
        Mx[c], Mx[piv] = Mx[piv], Mx[c]
        det *= Mx[c][c] * (1 if piv == c else -1)
        for r in range(c + 1, g):
            f = Mx[r][c] / Mx[c][c]
            Mx[r] = [a - f * b for a, b in zip(Mx[r], Mx[c])]
    return det


def certify(E, prime, curve, extra=None):
    """Certify the anti-invariant gap of E exactly. With extra = (pairs0, vectors), also report whether each
    given vector (indexed by pairs0) lies in the span of the relations of E, modulo MOD. Returns the gap, the
    pairs, the certified vectors and functionals, the pairing matrix and the 22-term pairs at p."""
    t0 = time.time()
    s = system(E, prime)
    pairs, pidx, touch, rowsJ, rowsS, kinds, rels = (s[k] for k in ("pairs", "pidx", "touch", "rowsJ", "rowsS",
                                                                      "kinds", "rels"))
    n = len(pairs)
    KJ, nJ = kernel(rowsJ, n)                              # closed directions (columns)
    KS, nS = kernel(rowsS, n)                              # functionals killing every relation (columns)
    Pm = KS.transpose() * KJ                               # pairing W^T V modulo MOD, in FLINT
    g = Pm.rank() if nJ and nS else 0
    print(f"list: symbols={len(E)} pairs={n} closed={nJ} annihilator={nS} "
          f"relations rank={n - nS} gap mod p={g} ({time.time() - t0:.0f} s)", flush=True)
    # Localised at p (FLINT ranks modulo MOD): closed directions needing p, and the rank of three-term and
    # of all relations on the p-coordinates.
    def rank_of(rows, cols):
        idx = {c: i for i, c in enumerate(cols)}
        A = nmod_mat(max(len(rows), 1), max(len(cols), 1), MOD)
        for i, r in enumerate(rows):
            for c, v in r.items():
                if c in idx:
                    A[i, idx[c]] = v % MOD
        return A.rank()
    old_cols = [j for j, (a, b) in enumerate(pairs) if a not in touch]
    p_cols = [j for j, (a, b) in enumerate(pairs) if a in touch]
    need_p = nJ - (len(old_cols) - rank_of(rowsJ, old_cols))
    p3 = rank_of([r for r, k in zip(rowsS, kinds) if k == "three"], p_cols)
    pall = rank_of(rowsS, p_cols)
    n22 = sum(k == "twenty-two" for k in kinds)
    print(f"  at p: need_p={need_p} three-term={p3} all={pall} (22-term relations: {n22})", flush=True)
    rows_sel, cols_sel = [], []
    for i in range(nS if g else 0):
        for j in range(nJ):
            if j in cols_sel:
                continue
            sub = nmod_mat(len(rows_sel) + 1, len(cols_sel) + 1,
                           [int(Pm[a, b]) for a in rows_sel + [i] for b in cols_sel + [j]], MOD)
            if sub.rank() == len(rows_sel) + 1:
                rows_sel.append(i)
                cols_sel.append(j)
                break
        if len(rows_sel) == g:
            break
    V = [lift(column(KJ, j)) for j in cols_sel]
    W = [lift(column(KS, i)) for i in rows_sel]
    assert all(v is not None for v in V + W), "rational reconstruction failed"
    for v in V:                                            # exact: J^- v = 0
        assert all(sum(c * v[j] for j, c in r.items()) == 0 for r in rowsJ)
    for w in W:                                            # exact: w kills every relation
        assert all(sum(c * w[j] for j, c in r.items()) == 0 for r in rowsS)
    pairing = [[sum(w[i] * v[i] for i in range(n)) for v in V] for w in W]
    det = determinant(pairing)
    assert det != 0
    print(f"CERTIFIED: anti-invariant gap >= {g} (and <= {g} by the modular ranks): "
          f"{g} closed vectors verified in ker J^- over Q, {g} functionals verified to kill all "
          f"{len(rowsS)} relation rows, pairing determinant {det}", flush=True)
    for v in V:
        supp = [j for j in range(n) if v[j]]
        at_p = [j for j in supp if pairs[j][0] in touch]
        print(f"  vector: support {len(supp)} pairs, {len(at_p)} touching p; "
              f"denominators {sorted({x.denominator for x in v if x})[:6]}", flush=True)
    if extra:
        pairs0, vecs = extra
        for i, v in enumerate(vecs):
            vec = [0] * n
            for j, c in enumerate(v):
                if c:
                    vec[pidx[pairs0[j]]] = int(c.numerator * pow(c.denominator, -1, MOD)) % MOD
            hit = sum(1 for j in range(nS) if sum(int(KS[a, j]) * vec[a] for a in range(n) if vec[a]) % MOD)
            print(f"  given vector {i + 1}: {'in the span of the relations' if hit == 0 else 'NOT in the span'}"
                  f" (modulo {MOD})", flush=True)
    active = {k for kind, _, c in rels if kind == "twenty-two" for k in c}
    active_p = [j for j, (a, b) in enumerate(pairs) if a in touch and (a in active or b in active)]
    return {"gap": g, "pairs": pairs, "vectors": V, "functionals": W, "pairing": pairing, "active_p": active_p}


if __name__ == "__main__":
    main()
