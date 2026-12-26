"""Finite algebra checks for HORNER.md. No higher Chow ranks are inferred.

From the repository root run
    .venv/bin/python -B roadmap/horner.py

The examples exercise the walk, cleared equations, telescoping, inverse
substitution and the dimension sum. The second example has a singular
zero locus on the torus. The third uses negative Laurent exponents.
"""
from itertools import product
from math import comb

import sympy as sp


def walk(terms):
    """Integer Laurent terms given as (exponent tuple, nonzero coefficient)."""
    out = []
    pos = list(terms[0][0])
    for exps, coefficient in terms:
        for i, exponent in enumerate(exps):
            while pos[i] != exponent:
                pos[i] += 1 if pos[i] < exponent else -1
                if tuple(pos) != exps:
                    out.append((tuple(pos), 0))
        out.extend([(exps, 1 if coefficient > 0 else -1)] * abs(coefficient))
    return out


def check(terms):
    steps = walk(terms)
    d, n = len(terms[0][0]), len(steps)
    x = sp.symbols(f'x0:{d}')
    s = (0,) + sp.symbols(f's1:{n}') + (0,)
    mon = lambda exps: sp.prod(t**a for t, a in zip(x, exps))
    P = sum(c * mon(a) for a, c in terms)
    w = [mon(a) for a, c in steps]
    b = [sp.Integer(1)] + [sp.cancel(u/v) for u, v in zip(w, w[1:])]
    assert all(t == 1 or t in x or 1/t in x for t in b)
    y = [t * s[i] + c - s[i+1] for i, (t, (_, c)) in enumerate(zip(b, steps))]
    for f, t in zip(y, b):
        poly = sp.Poly(sp.cancel(f * sp.denom(t)), *x, *s[1:-1])
        assert poly.total_degree() <= 2 and set(poly.coeffs()) <= {-1, 1}
    z = [a * v for a, v in zip(w, y)]
    assert sp.expand(sum(z) - P) == 0
    prev = 0
    for i, (_, c) in enumerate(steps):
        prev = sp.cancel(b[i] * prev + c - z[i] / w[i])
        assert prev == s[i+1]

    # Check every choice of an omitted coordinate in the inverse map.
    u = sp.symbols(f'u0:{n}')
    for omitted in range(n):
        target = list(u)
        target[omitted] = P - sum(u) + u[omitted]
        prev = 0
        sub = {}
        for i, (_, c) in enumerate(steps[:-1]):
            prev = sp.cancel(b[i] * prev + c - target[i] / w[i])
            sub[s[i+1]] = prev
        for v, value in zip(z, target):
            assert sp.cancel(v.subs(sub) - value) == 0
    return n


def main():
    examples = [
        [((0, 2), 1), ((3, 0), -1), ((1, 0), -1), ((0, 0), -1)],
        [((0, 2), 1), ((0, 1), -2), ((0, 0), 2), ((1, 0), -3),
         ((2, 0), 3), ((3, 0), -1)],
        [((-1, 0), 1), ((0, -1), -1), ((0, 0), 1)],
    ]
    sizes = [check(terms) for terms in examples]
    for d, n in product(range(1, 12), range(1, 40)):
        assert sum(comb(d+j-1, j-1) for j in range(1, n+1)) == comb(d+n, n-1)
    print("OK: polynomial identities and dimension sum; walk lengths", sizes)


if __name__ == "__main__":
    main()
