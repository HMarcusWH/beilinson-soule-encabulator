"""One-pair relations and the odd functions on the quadratic torus.

    .venv/bin/python -B roadmap/w3_one.py
    .venv/bin/python -B roadmap/w3_one.py --full

For each odd prime listed, fix B=x^2-D with D the least positive nonsquare.
Enumerate unordered disjoint triples of equal torus sum. Test every instance
of the triangle relation and compare its span with the full odd-moment kernel.
The exact rational rank follows from a zero composite and matching lower bounds.
"""
import argparse
from collections import Counter
from itertools import combinations, combinations_with_replacement

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat


def lower_bound(relations, target):
    """Sparse modular elimination. Stop at the independent upper bound."""
    modulus = 2147483629
    basis = {}
    for row in sorted(relations, key=lambda x: (len(x), x)):
        v = dict(row)
        while v:
            i = max(v)
            c = v.pop(i) % modulus
            if not c:
                continue
            if i not in basis:
                a = pow(c, -1, modulus)
                basis[i] = [(j, x*a % modulus) for j, x in v.items() if x % modulus]
                break
            for j, x in basis[i]:
                value = (v.get(j, 0) - c*x) % modulus
                if value:
                    v[j] = value
                else:
                    v.pop(j, None)
        if len(basis) == target:
            break
    return len(basis)


def experiment(p):
    # A finite label a represents theta-a, where theta^2=D. Infinity represents 1.
    D = next(d for d in range(2, p) if pow(d, (p-1)//2, p) == p-1)
    A, inf = range(p+1), p

    def add(a, b):
        if a == inf:
            return b
        if b == inf:
            return a
        if (a+b) % p == 0:
            return inf
        return (a*b+D)*pow(a+b, -1, p) % p

    def neg(a):
        return inf if a == inf else (-a) % p

    def sub(a, b):
        return add(a, neg(b))

    def pair(a, b):
        return (a, b) if a <= b else (b, a)

    def form(X):
        a, b = X
        if a == inf:
            return (0, 0, 1)
        if b == inf:
            return (0, 1, -a)
        return (1, -(a+b), a*b)

    def val(T, t):
        i, j, k = T
        return (i*t*t+j*t+k) % p if t != inf else i % p

    def third(X, Y, t):
        # The second root on the pencil member through t, including double roots.
        x, y = form(X), form(Y)
        h, i, j = [(a*val(y, t)-b*val(x, t)) % p for a, b in zip(x, y)]
        assert h or i or j
        if not h:
            return inf if t != inf or not i else -j*pow(i, -1, p) % p
        return (-i*pow(h, -1, p)-t) % p

    ids, outputs = {}, {}
    pairs = list(combinations_with_replacement(A, 2))

    def symbol(t, X, Y):
        if set(X) & set(Y) or t in X or t in Y or add(*X) == add(*Y):
            return None
        P = tuple(sorted((*X, sub(add(*Y), t))))
        W = tuple(sorted((*Y, sub(add(*X), t))))
        assert not set(P) & set(W)
        key = pair(P, W)
        idx = ids.setdefault(key, len(ids))
        return idx, 1 if P < W else -1

    def odd(n):
        if n == neg(n):
            return Counter()
        return Counter({min(n, neg(n)): 1 if n < neg(n) else -1})

    def output(P, W, z):
        out = Counter()
        for w in W:
            for a in P:
                out.update(odd(sub(w, a)))
            out.subtract(odd(sub(w, z)))
        for a in P:
            out.update(odd(sub(a, z)))
        return {k: v for k, v in out.items() if v}

    relations = set()
    extra_zeros = {}
    for X, Y in combinations(pairs, 2):
        if set(X) & set(Y) or add(*X) == add(*Y):
            continue
        for t in A:
            term = symbol(t, X, Y)
            if term is None:
                continue
            i, sign = term
            z = third(X, Y, t)
            Z = pair(t, z)
            assert z not in X+Y
            P = tuple(sorted((*X, sub(add(*Y), t))))
            W = tuple(sorted((*Y, sub(add(*X), t))))
            assert z not in P+W
            col = output(*pair(P, W), z)
            previous_col = outputs.setdefault(i, col)
            previous_zero = extra_zeros.setdefault(i, z)
            assert previous_col == col and previous_zero == z
            for s in A:
                rel = Counter({i: sign})
                for a, b in ((X, Y), (Y, Z), (Z, X)):
                    result = symbol(s, a, b)
                    if result:
                        j, e = result
                        rel[j] -= e
                terms = tuple(sorted((j, c) for j, c in rel.items() if c))
                if terms:
                    relations.add(tuple((j, c*(1 if terms[0][1] > 0 else -1)) for j, c in terms))

    # Independent enumeration by the two triples verifies coverage.
    lines = {}
    for P in combinations_with_replacement(A, 3):
        lines.setdefault(add(add(P[0], P[1]), P[2]), []).append(P)
    assert set(ids) == {(P, W) for line in lines.values()
                        for P, W in combinations(line, 2) if not set(P) & set(W)}
    # Check all translations and reflections on the computed moment classes.
    # After the zero-gap check these classes detect the entire finite quotient.
    for (P, W), i in ids.items():
        for a in A:
            for sign in (-1, 1):
                def move(x):
                    return add(a, x) if sign == 1 else sub(a, x)
                left, right = (tuple(sorted(map(move, T))) for T in (P, W))
                j = ids[pair(left, right)]
                assert extra_zeros[j] == move(extra_zeros[i])
                c = sign if left < right else -sign
                assert outputs[j] == {h: c*v for h, v in outputs[i].items()}
    for row in relations:
        v = Counter()
        for j, c in row:
            for h, b in outputs[j].items():
                v[h] += c*b
        assert not any(v.values()), (row, v)
    rank = fmpz_mat([[outputs[i].get(a, 0) for i in range(len(ids))] for a in A]).rank()
    r = lower_bound(relations, len(ids)-rank)
    assert r+rank == len(ids)
    print("p", p, "symbols", len(ids), "relations", len(relations),
          "odd rank", rank, "gap", len(ids)-r-rank, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    for prime in ((3, 5, 7, 11, 13) if args.full else (3, 5, 7)):
        experiment(prime)
