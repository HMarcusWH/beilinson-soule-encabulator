"""Replay actual cubical translate relations on products of hypersurfaces.

    .venv/bin/python -B roadmap/translate_chains.py
    .venv/bin/python -B roadmap/translate_chains.py --engine

See TRANSLATE-CHAINS.md for geometry, the single-prime transfer and scope.
Letters are defining equations, with ordered disjoint coordinate blocks.
No alternating projection or identification up to coordinate permutation.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpq_mat, fmpz_mat
import sympy as sp

import encabulator


def reduced(a, p):
    return a % p if p else a


def polynomial(terms, p):
    return {k: reduced(a, p) for k, a in terms.items() if reduced(a, p)}


def mul(f, g, p):
    h = Counter()
    for a, b in product(f, g):
        h[tuple(i+j for i, j in zip(a, b, strict=True))] += f[a]*g[b]
    return polynomial(h, p)


def restrict(f, index, bit, p):
    out = Counter()
    for key, coeff in f.items():
        out[key[:index]+key[index+1:]] += coeff*bit**key[index]
    return polynomial(out, p)


@dataclass(frozen=True)
class Block:
    length: int
    # split=0 means h(a) minus the product of all coordinates.
    # Otherwise use (a - product of first split)^2 - product of the rest.
    split: int = 0
    h: tuple = ()

    def equation(self, p):
        n, i = self.length, self.split
        assert n > 0 and 0 <= i < n
        if not i:
            a = {(k,)+(0,)*n: c for k, c in enumerate(self.h)}
            a[(0,)+(1,)*n] = -1
        else:
            assert not self.h
            g = {(1,)+(0,)*n: 1, (0,)+(1,)*i+(0,)*(n-i): -1}
            a = mul(g, g, p)
            a[(0,)+(0,)*i+(1,)*(n-i)] = -1
        return polynomial(a, p)


def letter(n, p, shift=0, square=False):
    # h = a+shift or (a+shift)^2 in the coefficient field k(a).
    h = (shift**2, 2*shift, 1) if square else (shift, 1, 0)
    return Block(n, h=tuple(reduced(v, p) for v in h))


def factors(b, index, bit, p):
    """Factors with multiplicity. Give each unused coordinate explicitly."""
    n, i = b.length, b.split
    if n == 1 or (i == 0 and not bit):
        return (), ()
    if i == 0:
        return (Block(n-1, h=b.h),), ()
    j = n-i
    if index < i:
        if not bit or i == 1:
            return (letter(j, p, -bit, True),), tuple(range(i-1))
        return (Block(n-1, i-1),), ()
    if not bit or j == 1:
        return (letter(i, p, -bit), letter(i, p, bit)), tuple(range(i, n-1))
    return (Block(n-1, i),), ()


def check_factorization(f, terms, unused, p, n):
    assert f
    if not terms:
        assert all(not any(key[1:]) for key in f)
        return
    actual = {(0,)*len(next(iter(terms[0].equation(p)))): 1}
    for block in terms:
        actual = mul(actual, block.equation(p), p)
    for i in unused:
        actual = {k[:i+1]+(0,)+k[i+1:]: v for k, v in actual.items()}
    assert len(next(iter(actual))) == n and actual == f


@lru_cache(None)
def faces(b, p):
    f = b.equation(p)
    # A nonzero restriction at every vertex makes every deeper face proper.
    for vertex in product((0, 1), repeat=b.length):
        g = f
        for bit in vertex:
            g = restrict(g, 1, bit, p)
        assert g
    result = []
    for i, bit in product(range(b.length), (0, 1)):
        terms, unused = factors(b, i, bit, p)
        check_factorization(restrict(f, i+1, bit, p), terms, unused, p, b.length)
        if not unused:
            result.extend(((-1)**(i+bit), a) for a in terms)
    return tuple(result)


def words(q, degree, p):
    """All positive compositions. Later blocks use only h=a."""
    out = []
    for cuts in combinations(range(1, degree), q-1):
        widths = [v-u for u, v in zip((0,)+cuts, cuts+(degree,), strict=True)]
        n = widths[0]
        suffix = tuple(letter(k, p) for k in widths[1:])
        first = [letter(n, p, k) for k in (0, 1, -1)]
        first += [letter(n, p, k, True) for k in (0, -1)]
        first += [Block(n, i) for i in range(1, n)]
        for a in dict.fromkeys(first):
            out.append((a,)+suffix)
    assert len(out) == len(set(out))
    return out


def boundary(word, p):
    signs = Counter()
    start = 0
    for i, b in enumerate(word):
        for s, term in faces(b, p):
            signs[word[:i]+(term,)+word[i+1:]] += (-1)**start*s
        start += b.length
    return {k: c for k, c in signs.items() if c}


def matrix(source, target, p):
    ix = {w: i for i, w in enumerate(target)}
    out = fmpz_mat(len(target), len(source))
    for j, word in enumerate(source):
        for v, c in boundary(word, p).items():
            out[ix[v], j] = c  # missing face is an error
    return out


def pivots(m):
    rr, rank = fmpq_mat(m).rref()
    return [next(j for j in range(rr.ncols()) if rr[i, j]) for i in range(rank)]


def solve(m, c):
    """Solve simultaneously on a maximal independent square, replay every row."""
    rows, cols = pivots(m.transpose()), pivots(m)
    square = fmpq_mat([[m[i, j] for j in cols] for i in rows])
    rhs = fmpq_mat([[c[i, j] for j in range(c.ncols())] for i in rows])
    y = square.solve(rhs)
    x = fmpq_mat(m.ncols(), c.ncols())
    for i, k in enumerate(cols):
        for j in range(c.ncols()):
            x[k, j] = y[i, j]
    assert fmpq_mat(m)*x == c
    return x


def prefix(p, degree):
    """Minimal equations over k(z,t,u) for the front coordinate Y."""
    t, u, z, y, a = sp.symbols("t u z Y a")
    opts = {"modulus": p} if p else {"domain": "ZZ"}

    def poly(f):
        return sp.Poly(f, t, u, z, y, **opts)

    table = []
    for L in (0, t, t+u, t+u**2):
        numerator = L*(y-1)-y
        h = numerator**degree-z*(y-1)**degree
        assert poly(h.subs(y, 0)) == poly((-1)**degree*(L**degree-z))
        assert poly(h.subs(y, 1)) == poly((-1)**degree)
        assert poly(h).degree(y) == degree
        # The recovered a satisfies a^degree=z. Check the graph equation.
        value = (L-a)/(L-a-1)
        assert sp.cancel(h.subs({z: a**degree, y: value})) == 0
        table.append(poly(h))
    # Unit-normalized by the common nonzero value at Y=1.
    assert len(set(table)) == 4
    return table


def replay(p, m, engine=False):
    q, n = m-1, 2*m-2
    basis = words(q, n, p)
    J = matrix(basis, words(q, n-1, p), p)
    raw, k = J.nullspace()
    assert k > 0
    C = fmpz_mat([[raw[i, j] for j in range(k)] for i in range(len(basis))])
    assert C.rank() == k == len(basis)-J.rank()
    assert J*C == fmpz_mat(J.nrows(), k)
    # Generate the entire next degree from the alphabet alone after computing C.
    S = matrix(words(q, n+1, p), basis, p)
    assert J*S == fmpz_mat(J.nrows(), S.ncols())
    X = solve(S, C)
    assert S.rank() == k

    # Row spaces with three distinct prefixes: base, t+u and t+u^2.
    # Columns: closed base, first and second translated filling library.
    h, w = len(basis), S.ncols()
    A = fmpz_mat(3*h, k+2*w)
    T = fmpz_mat(3*h, 2*k)
    for i in range(h):
        for j in range(k):
            A[i, j] = C[i, j]
            for r in range(2):
                T[i, r*k+j] = T[(r+1)*h+i, r*k+j] = C[i, j]
        for j in range(w):
            for r in range(2):
                A[(r+1)*h+i, k+r*w+j] = -S[i, j]  # graph has degree one
    witness = fmpq_mat(A.ncols(), 2*k)
    for j in range(k):
        for r in range(2):
            witness[j, r*k+j] = 1
            for i in range(w):
                witness[k+r*w+i, r*k+j] = -X[i, j]
    assert fmpq_mat(A)*witness == T
    together = fmpz_mat([a+b for a, b in zip(A.tolist(), T.tolist(), strict=True)])
    assert A.rank() == together.rank() == 3*k and T.rank() == 2*k
    if engine:
        result = encabulator.gap(J.tolist(), S.tolist(), h)
        assert result["gap"] == 0
        for M in (A, together):
            assert encabulator.rank(M.tolist(), M.ncols())["rank"] == 3*k

    # Drop a used target row, then reverse one nonzero filling coefficient.
    i, j = next((i, j) for i in range(h) for j in range(k) if C[i, j])
    broken = fmpz_mat(T)
    for col in range(T.ncols()):
        broken[h+i, col] = 0
    assert fmpq_mat(A)*witness != broken
    i, j = next((i, j) for i in range(w) for j in range(k)
                if X[i, j] and any(S[v, i] for v in range(h)))
    witness[k+i, j] = -witness[k+i, j]
    assert fmpq_mat(A)*witness != T

    # Flip a face of a source chain with a nonclosed face.
    i, j = next((i, j) for i in range(h) for j in range(w)
                if S[i, j] and any(J[v, i] for v in range(J.nrows())))
    bad = fmpz_mat(S)
    bad[i, j] = -bad[i, j]
    assert J*bad != fmpz_mat(J.nrows(), S.ncols())
    return h, k, w, A.rank(), together.rank()


def controls(p):
    # Replacing the order-two zero along the last variable by a simple one.
    block = Block(2, 1)
    f = restrict(block.equation(p), 2, 0, p)
    try:
        check_factorization(f, (letter(1, p),), (), p, 2)
    except AssertionError:
        pass
    else:
        raise AssertionError("accepted wrong face multiplicity")

    for d in (1, p or 2):
        prefix(p, d)

    # The tame residue at t=-u^i, followed by ord_z, on {t+u^j,z}.
    u = sp.symbols("u")
    lk = [u, u**2]
    opts = {"modulus": p} if p else {"domain": "ZZ"}
    val = [[int(sp.Poly(x-y, u, **opts).is_zero) for y in lk] for x in lk]
    assert val == [[1, 0], [0, 1]] and fmpz_mat(val).rank() == 2


def run(engine=False):
    results = {}
    for p in (0, 2, 3):
        controls(p)
        for m in (3, 4):
            row = replay(p, m, engine)
            results[p, m] = row
            print("char", p, "weight", m, "inputs, kernel, candidates, ranks", row)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    run(parser.parse_args().engine)
