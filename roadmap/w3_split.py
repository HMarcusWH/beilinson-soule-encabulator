"""One exact split-quadratic step in the KRS presentation. See SPLIT.md.

    .venv/bin/python -B roadmap/w3_split.py

Compare the explicit formula with Campaign 22's general R3 encoder in
Q(x,d,e), including repeated fibres. Independently factor the normalized
columns and recompute J over small prime fields, with integer tensor entries.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

from flint import nmod_poly

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "campaign22" / "pilot"))
import pilot  # noqa: E402


def reduce_split(x, d, e):
    """For f=e*x*V/U return f and a list (sign, numerator, denominator)
    representing [f] modulo inversion and R3. Here x is an indeterminate
    and d,e are constants, represented in the same polynomial ring.
    """
    one = x**0
    U, V, W = one + (e-one)*x, one + d*(x-one), one + e*(d-one)
    if not d or not e or not W:
        raise ValueError("parameters do not represent a normalized degree-two map")
    return (e*x*V, U), [
        (1, U, one), (1, U, e*x), (1, W, d*U), (-1, U, e),
        (1, -W*x, U), (-1, W, d*e*U), (1, x, one),
        (1, V, one), (1, V, d*x), (1, U, e*V), (-1, V, x),
        (1, -U*d, V), (1, d, one),
        (1, W, one), (1, W, d*e), (1, V, W*x), (-1, W, d),
        (1, -V*e, W), (-1, V, W*x*d), (1, e, one),
        (1, -x*d*e, one), (-3, one, one),
    ]


def symbolic(d, e):
    x, one = pilot.x, pilot.one
    (p, q), rhs = reduce_split(x, d, e)
    assert p.gcd(q) == one and p.degrees()[0] == 2
    assert p-q == (x-one)*(e*d*x+one)
    assert all(a and b and max(a.degrees()[0], b.degrees()[0]) <= 1 for _, a, b in rhs)
    # Put the omitted -[1/f] back into the second cyclic block of (41).
    rhs.insert(12, (-1, q, p))
    reference = list(pilot.rel22((x, one), (d, one), (e, one)))
    assert len(reference) == len(rhs) == 23
    for (s, a, b), (t, (r, u)) in zip(rhs, reference):
        assert s == t and a*u == b*r, (s, a, b, t, r, u)


def finite(prime):
    x = nmod_poly([0, 1], prime)
    one = x**0
    count = 0

    def roots(a):
        result = {int(r): int(m) for r, m in a.roots()}
        assert sum(result.values()) == a.degree()
        return result

    for d, e in product(range(prime), repeat=2):
        if not (d*e*(1 + e*(d-1))) % prime:
            try:
                reduce_split(x, d*one, e*one)
            except ValueError:
                continue
            raise AssertionError("accepted degenerate parameters")
        (p, q), rhs = reduce_split(x, d*one, e*one)
        assert p.degree() == 2 and p.gcd(q) == one and p(1) == q(1) != 0
        # Recover the two parameters directly from the normalized coefficients.
        assert (int(p[2]/q[0]), int(q[1]/q[0])+1) == (d*e % prime, e)
        J = Counter()
        for sign, a, b in [(-1, p, q)] + rhs:
            h = a.gcd(b)
            a, b = a//h, b//h
            if max(a.degree(), b.degree()) == 0:
                continue
            df, dg = Counter(roots(a)), Counter(roots(b-a))
            df.subtract(roots(b))
            dg.subtract(roots(b))
            for i, u in df.items():
                for j, v in dg.items():
                    if i != j:
                        for k, w in df.items():
                            J[min(i, j), max(i, j), k] += sign*(1 if i < j else -1)*u*v*w
        assert not any(J.values()), (prime, d, e, J)
        count += 1
    return count


def main():
    d, e, one = pilot.y, pilot.z, pilot.one
    for a, b in ((d, e), (one, e), (d, one), (one, one), (d, -one)):
        symbolic(a, b)
    # The second point over one coincides with the first when de=-1.
    symbolic(-one, one)
    counts = {p: finite(p) for p in (2, 3, 5, 7, 11, 13)}
    print("normalized maps with J checked:", counts)
    print("OK: split quadratics, full R3 including constants")


if __name__ == "__main__":
    main()
