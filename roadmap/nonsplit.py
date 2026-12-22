"""Non-split pilot. Over Q(y)(x), add ONE prime that is irreducible of degree 2 in x to the Campaign 22
alphabet and ask (1) which closed directions need it, (2) whether those directions carry content beyond
three-term orbits, and (3) whether KRS relations plus base symbols span them inside the same finite list.

Arms (all other letters are linear in x or free of x, so only the marked prime is non-split):
  control   p = x^2 - y          residue field Q(sqrt y) = Q(s): K4^(2) = 0 is known.
  elliptic  p = x^2 - (y^3 - y)  residue field Q(E), E: x^2 = y^3 - y.  K4^(2)(Q(E))_Q = 0 is OPEN.
  adapted   same p, plus letters x +- u where u^2 - (y^3 - y) splits over x-free letters.

The gap is split into directions inherited from the p-free sublist and NEW directions that require p.
Ranks are exact (FLINT over Z). These are finite statements about the listed symbols only.

Run from the repository root:  .venv/bin/python -B roadmap/nonsplit.py [degrees...]   (default 3 4)
"""
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "campaign22" / "pilot"))
import pilot as P  # noqa: E402
from flint import fmpz_mat  # noqa: E402

x, y = P.x, P.y
Q0 = x**2 - y
Q1 = x**2 - y**3 + y
ARMS = [
    ("control x^2-y", P.wide + [Q0], Q0),
    ("elliptic x^2-(y^3-y)", P.wide + [y**2 - y - 1, y**3 - y - 1, Q1], Q1),
    ("elliptic, curve-adapted", [x, y, y - 1, y + 1, x - 1, x + 1, x - y, x + y, x - y - 1, x + y + 1,
                                 y**2 - y - 1, y**3 - y - 1, y**2 - 2*y - 1, Q1], Q1),
]

# Mordell-Weil adapted arm: E: x^2 = y^3 + 17 has many rational points. A secant x = u(y) through two
# rational points meets E in a third rational point, so u^2 - (y^3 + 17) splits into x-free linear letters.
Q2 = x**2 - y**3 - 17
SECANT = [x, y + 2, y + 1, y - 2, y - 4, y - 8, y**3 + 17, Q2]
for u in (y + 5, 2*y + 1, 3*y - 1):
    SECANT += [x - u, x + u]
ARMS.append(("Mordell-Weil secants x^2-(y^3+17)", SECANT, Q2))


def mat(nr, nc, f):
    return fmpz_mat(nr, nc, [f(i, j) for i in range(nr) for j in range(nc)])


def touches(t, prime):
    num, den = t
    return any(str(prime) in P.difference(a, den) for a in (num, den - num))


def study(label, depth, letters, prime):
    t0 = time.time()
    E = P.build(depth, letters)
    K = sorted(set(P.key(t) for t in E.values()))
    T = {k: P.theta(E[k]) for k in K}
    J = [r for r in sorted(set().union(*T.values())) if any('x' in u for u in r)]
    A = mat(len(J), len(K), lambda i, j: T[K[j]].get(J[i], 0))
    rels = P.relations(E)
    relcols = [dict(c) for _, _, c in rels]
    if relcols:
        assert (A * mat(len(K), len(relcols), lambda i, j: relcols[j].get(K[i], 0))).is_zero()
    base = [k for k in K if 'x' not in k]
    span_cols = relcols + [{k: 1} for k in base]
    S = mat(len(K), len(span_cols), lambda i, j: span_cols[j].get(K[i], 0))
    span = S.rank()
    Z, kdim = A.nullspace()
    touch = [i for i, k in enumerate(K) if touches(E[k], prime)]
    # p-part: kernel and relations projected onto the coordinates of symbols touching p.
    def proj_rank(cols):
        if not cols:
            return 0
        return mat(len(touch), len(cols), lambda i, j: cols[j].get(K[touch[i]], 0)).rank()
    kernel_p = mat(len(touch), kdim, lambda i, j: Z[touch[i], j]).rank() if touch else 0
    three_p = proj_rank([c for (kind, _, _), c in zip(rels, relcols) if kind == 'three'])
    all_p = proj_rank(relcols)
    n22 = sum(1 for (kind, _, _), c in zip(rels, relcols)
              if kind == 'twenty-two' and any(K.index(k) in touch for k in c))
    # Inherited gap: old (p-free) kernel directions still missing from the full span.
    old = [i for i in range(len(K)) if i not in set(touch)]
    Zo, nul = mat(len(J), len(old), lambda i, j: T[K[old[j]]].get(J[i], 0)).nullspace()
    SK = mat(len(K), len(span_cols) + nul,
             lambda i, j: span_cols[j].get(K[i], 0) if j < len(span_cols)
             else (Zo[old.index(i), j - len(span_cols)] if i in old else 0))
    inherited = SK.rank() - span
    gap = kdim - span
    row = dict(arm=label, degree=depth, symbols=len(K), p_symbols=len(touch), kernel=kdim,
               new_dims_needing_p=kdim - nul, p_part_kernel=kernel_p, p_part_three_term=three_p,
               p_part_all_relations=all_p, twenty_two_touching_p=n22, gap=gap,
               inherited=inherited, new_gap=gap - inherited, seconds=round(time.time() - t0))
    print(" ".join(f"{k}={v}" for k, v in row.items()), flush=True)
    return row


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    degrees = [int(d) for d in args] or [3, 4]
    arms = ARMS[-1:] if "--secant" in sys.argv else ARMS
    for d in degrees:
        for label, letters, prime in arms:
            study(label, d, letters, prime)


if __name__ == "__main__":
    main()
