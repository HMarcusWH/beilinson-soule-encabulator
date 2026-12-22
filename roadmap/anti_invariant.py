"""Split a symbol list at p = x^2 - f into its sigma-invariant and sigma-anti-invariant parts, sigma: x -> -x.

Symbols that are functions of x^2 live in L^sigma = R(X), X = x^2, where p = X - f is a split prime. Their
closed combinations are closed over R(X) (D_x restricted to R(X) is an injective linear image of D_X), so
they carry no information about the genus-one residue field Q(E). The informative part of the problem
at p is the anti-invariant one: K4^(2)(Q(E)) = K4^(2)(Q(E))^- because the invariant part is
K4^(2)(Q(y)) = 0.

For a sigma-stable list this script reports, with Encabulator ranks:
  * how many symbols (keys) are even (fixed by sigma) and how many are in swapped pairs;
  * the anti-invariant closed directions, those needing p, and the rank of the anti-symmetrized
    relations on the p-rows (three-term only, and all).

Run from the repository root:  .venv/bin/python -B roadmap/anti_invariant.py [y-values] [k]
(the Mordell-Weil instance list F of mordell_weil.py plus the independent symbols T of closure_test.py)
"""
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import closure_test as CT  # noqa: E402
import mordell_weil as M  # noqa: E402

B, P, N = M.B, M.P, M.N
ctx = P.ctx


def sigma_poly(poly):
    return ctx.from_dict({m: c * (-1) ** m[0] for m, c in zip(poly.monoms(), poly.coeffs())})


def sigma(t):
    return P.norm(sigma_poly(t[0]), sigma_poly(t[1]))


def split(E, prime):
    """Even/odd decomposition and anti-invariant ranks for a sigma-stable list E."""
    K = sorted({P.key(t) for t in E.values()})
    col = {k: j for j, k in enumerate(K)}
    image = {}
    for k in K:
        s = P.key(sigma(E[k]))
        if s not in col:
            raise ValueError(f"list is not sigma-stable: {k} -> {s}")
        image[k] = s
    pairs = sorted({tuple(sorted((k, image[k]))) for k in K if image[k] != k})
    fixed = [k for k in K if image[k] == k]
    T = {k: P.theta(E[k]) for k in K}
    rows = [r for r in sorted(set().union(*T.values())) if any("x" in u for u in r)]
    Jm = [[T[k].get(r, 0) for k in K] for r in rows]
    touch = {k for k in K if N.touches(E[k], prime)}
    minus = [(col[a], col[b]) for a, b in pairs]
    Jminus = [[row[i] - row[j] for i, j in minus] for row in Jm]
    old = [n for n, (a, b) in enumerate(pairs) if a not in touch]
    r_all, _ = B.rank(Jminus, len(minus))
    r_old, _ = B.rank([[row[n] for n in old] for row in Jminus], len(old))
    ker, ker_old = len(minus) - r_all, len(old) - r_old
    rels = P.relations(E)
    cols = [dict(c) for _, _, c in rels]
    kinds = [kind for kind, _, _ in rels]
    # Anti-symmetrized relation columns, written in the pair basis: coefficient of (e_a - e_b) is (n_a - n_b)/2.
    def anti(c):
        return [c.get(a, 0) - c.get(b, 0) for a, b in pairs]
    p_rows = [n for n, (a, b) in enumerate(pairs) if a in touch]
    S3 = [anti(c) for c, kd in zip(cols, kinds) if kd == "three"]
    Sall = [anti(c) for c in cols]
    def p_rank(S):
        mat = [[s[n] for s in S] for n in p_rows]
        return B.rank(mat, len(S))[0] if S and p_rows else 0
    r_S = B.rank([[s[n] for s in Sall] for n in range(len(pairs))], len(Sall))[0] if Sall and pairs else 0
    r_Jfull, _ = B.rank(Jm, len(K))
    Sfull = [[c.get(k, 0) for c in cols] for k in K]
    r_Sfull = B.rank(Sfull, len(cols))[0] if cols else 0
    full_gap = len(K) - r_Jfull - r_Sfull
    return dict(keys=len(K), even=len(fixed), swapped_pairs=len(pairs), full_gap=full_gap,
                odd_closed=ker, odd_relations=r_S, odd_gap=ker - r_S, odd_needing_p=ker - ker_old,
                odd_p_three=p_rank(S3), odd_p_all=p_rank(Sall))


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    letters, L, seeds, _, hits = M.setup(count, log=lambda m: print(m, flush=True))
    F = M.enlarge(seeds, hits)
    T, _, _ = CT.independent(letters, L, k)
    for name, E in (("F (instances)", F), ("T (independent)", T), ("F + T", {**F, **T})):
        t0 = time.time()
        E = dict(E)
        for t in list(E.values()):                 # close under sigma
            E.update(B.orbit(sigma(t)))
        row = split(E, M.PRIME)
        print(f"  {name}: " + " ".join(f"{a}={b}" for a, b in row.items()) +
              f" seconds={time.time() - t0:.0f}", flush=True)


if __name__ == "__main__":
    main()
