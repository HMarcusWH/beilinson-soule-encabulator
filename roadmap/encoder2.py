"""Second encoder (sketch of PLAN Campaign 22, item 2): admit S-unit identities with rational content.

The Campaign 22 encoder requires A, B and B - A to be +-products of primitive letters, so identities such
as (x+y+5) - (x-y-5) = 2(y+5) are silently excluded. Here rational primes become base symbols (they are
free of x), arguments may carry rational constants, and the symbol list is closed under the anharmonic
orbit f -> 1/f, 1-f. Step 2 of the plan is checked on every list: the rank on rows whose three slots all
move with x equals the rank on all rows touching x, now with rational primes present.

Run from the repository root:  .venv/bin/python -B roadmap/encoder2.py [degrees...]   (default 3)
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "campaign22" / "pilot"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pilot as P  # noqa: E402
import nonsplit as N  # noqa: E402
from flint import fmpz  # noqa: E402

x, y = P.x, P.y


def divisor(p):
    """Full factorization: primitive irreducible factors plus the rational primes of the content."""
    u, L = p.factor()
    d = Counter({str(a): int(n) for a, n in L})
    for q, e in fmpz(abs(int(u))).factor():
        d[str(q)] += int(e)
    return d


def primitive_key(poly):
    """Primitive part with positive leading coefficient, as a string."""
    c = poly.content()
    pp = poly // c
    if pp.leading_coefficient() < 0:
        pp = -pp
    return str(pp)


def build2(depth, letters):
    M = list(P.factors(depth, letters))
    keys = {str(m) for m in M}
    E = {}

    def add(t):
        E[P.name(t)] = t

    for r, m in combinations(M, 2):
        if r.is_constant() or m.is_constant():
            continue
        cr, cm = dict(zip(r.monoms(), r.coeffs())), dict(zip(m.monoms(), m.coeffs()))
        for mono in set(cr) & set(cm):
            t = Fraction(int(cm[mono]), int(cr[mono]))          # cancels this monomial of m - t r
            a, b = t.numerator, t.denominator
            diff = b * m - a * r
            if diff.is_zero() or primitive_key(diff) not in keys:
                continue
            add(P.norm(a * r, b * m))
    # Close under the anharmonic orbit so the three-term relation is always available.
    frontier = list(E.values())
    while frontier:
        new = []
        for t in frontier:
            for s in (P.inverse(t), P.turn(t)):
                if s[0].is_zero() or s[0] == s[1]:
                    continue
                if P.name(s) not in E:
                    E[P.name(s)] = s
                    new.append(s)
        frontier = new
    for t in E.values():                                          # every factor must be a letter or a prime
        for side in (t[0], t[1], t[1] - t[0]):
            assert side.is_constant() or primitive_key(side) in keys or all(
                str(f) in keys for f, _ in side.factor()[1]), P.name(t)
    return E


def step2_check(depth, letters):
    E = P.build(depth, letters)
    K = sorted(set(P.key(t) for t in E.values()))
    T = {k: P.theta(E[k]) for k in K}
    rows = sorted(set().union(*T.values()))
    I = [r for r in rows if all('x' in u for u in r)]
    J = [r for r in rows if any('x' in u for u in r)]
    rI = N.mat(len(I), len(K), lambda i, j: T[K[j]].get(I[i], 0)).rank()
    rJ = N.mat(len(J), len(K), lambda i, j: T[K[j]].get(J[i], 0)).rank()
    primes = sorted({u for r in rows for u in r if u.isdigit()}, key=int)
    print(f"  Step 2 with rational content: rank on pure-x rows {rI} == rank on all x rows {rJ}; "
          f"rational primes present: {primes[:8]}{'...' if len(primes) > 8 else ''}", flush=True)
    assert rI == rJ


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    P.divisor, P.build = divisor, build2
    degrees = [int(d) for d in sys.argv[1:]] or [3]
    for d in degrees:
        for label, letters, prime in [N.ARMS[0], N.ARMS[-1]]:      # control, Mordell-Weil secants
            step2_check(d, letters)
            N.study(label + " [encoder 2]", d, letters, prime)


if __name__ == "__main__":
    main()
