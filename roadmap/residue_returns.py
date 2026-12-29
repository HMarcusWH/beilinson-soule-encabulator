"""Exact signed returns and elliptic residue transfers, see RESIDUE-RETURNS.md.

    python3 -IB roadmap/residue_returns.py --engine ../Riemann-Encabulator-2 --full

All linear equations are over Q. Curve open conditions are certified by good
reduction. Input packets here are explicit arrays, not assumed primitive.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rank_two as rt
from source_factorization import Basis, apply, axpy, factor, load_engine
from terminal_differential import pl, normalize

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def returns(P):
    """Mark vertices forced to zero by loss or inconsistent propagated signs.

    For each root follow all nonzero paths. A second sign at one endpoint
    precludes a nonzero maximum at this root. If no root can support a
    maximum then the exact return matrix must be invertible.
    """
    marked = set()
    for col in P:
        assert all(type(a) in (int, Fraction) and a and 0 <= i < len(P)
                   for i, a in col.items())
        assert sum(map(abs, col.values())) <= 1
    for root in range(len(P)):
        signs, queue = {root: 1}, [root]
        while queue and root not in marked:
            j = queue.pop()
            if sum(map(abs, P[j].values())) < 1:
                marked.add(root)
                break
            for i, a in P[j].items():
                s = signs[j] * (1 if a > 0 else -1)
                if i not in signs:
                    signs[i] = s
                    queue.append(i)
                elif signs[i] != s:
                    marked.add(root)
    return len(marked) == len(P)


def split_return(P, requests):
    """Split each vector as (I-P)b + S W a, even in a singular block."""
    diff = [axpy({i: 1}, col, -1) for i, col in enumerate(P)]
    transposed = [{j: col[i] for j, col in enumerate(diff) if i in col}
                  for i in range(len(P))]
    left = Basis(transposed).kernel
    W = [{j: row[i] for j, row in enumerate(left) if i in row} for i in range(len(P))]
    im = Basis(diff)
    weights = Basis(W)
    assert len(weights) == len(left) == len(P)-len(im)
    assert returns(P) == (not left)
    section = [weights.reduce({i: 1})[1] for i in range(len(left))]
    assert all(apply(W, col) == {i: 1} for i, col in enumerate(section))
    for a in requests:
        surviving = apply(W, a)
        rest = apply(section, surviving)
        rem, b = im.reduce(axpy(dict(a), rest, -1))
        assert not rem and axpy(apply(diff, b), rest, 1) == a
        yield b, rest


def solve(P, F, columns, lifts, engine):
    """Replay F(I-P)=CU on the entire space before constructing F=C A."""
    assert len(P) == len(F) == len(lifts)
    diff = [axpy({i: 1}, col, -1) for i, col in enumerate(P)]
    for j, v in enumerate(diff):
        assert apply(F, v) == apply(columns, lifts[j])
    basis = Basis(diff)
    assert returns(P) == (len(basis) == len(P))
    if engine:
        assert engine.rank(diff) == len(basis)
    out = []
    units = [{i: 1} for i in range(len(P))]
    for b, rest in split_return(P, units+diff):
        if returns(P):
            assert not rest
    for i, f in enumerate(F):
        rem, coeff = basis.reduce({i: 1})
        if rem:
            assert not returns(P)
            continue
        a = apply(lifts, coeff)
        assert f == apply(columns, a)
        if engine:
            b = engine._solve(columns, f)
            assert b is not None and apply(columns, b) == f
        out.append(a)
    return out


def graph_tests(engine, full):
    ncases = 0
    for n in range(3, 11 if full else 6):
        for signs in product((-1, 1), repeat=n):
            P = [{(j+1) % n: s} for j, s in enumerate(signs)]
            D = [axpy({j: 1}, col, -1) for j, col in enumerate(P)]
            good = signs.count(-1) % 2 == 1
            assert returns(P) == good
            assert len(Basis(D)) == n-1+good
            if engine:
                assert engine.rank(D) == n-1+good
            ncases += 1
    # Off the cycles use rational branching, a closed positive component
    # and a loss in just one column.
    half = Fraction(1, 2)
    for a in (1, -1, half):
        P = [{1: half, 2: half}, {0: a}, {1: 1}]
        assert returns(P) == (a != 1)
        F = [{i: 1} for i in range(3)]
        C = [axpy({i: 1}, col, -1) for i, col in enumerate(P)]
        assert bool(solve(P, F, C, F, engine)) == (a != 1)
    # Two positive terminal blocks and a transient vertex. Their fixed
    # directions are correlated in the original coordinates.
    branched = [{1: half, 2: -half}, {1: 1}, {2: 1}]
    checks = list(split_return(branched, [{0: 1}, {0: 1, 1: -half, 2: half}]))
    assert checks[0][1] and not checks[1][1]
    if full:
        for a in (1, -1, half):
            P = [{(j+1) % 210: a if j == 209 else 1} for j in range(210)]
            assert returns(P) == (a != 1)
            D = [axpy({j: 1}, col, -1) for j, col in enumerate(P)]
            if engine:
                assert engine.rank(D) == 209+(a != 1)
                x = engine._solve(D, {0: 1})
                assert (x is not None) == (a != 1)
                if x:
                    assert apply(D, x) == {0: 1}
    return ncases


# y^2=x^3+17. Each pair is a polynomial in x plus y times a polynomial.
ONE = rt.ONE
L = ((3, 1), ())
Q = ((1, 1, 1), ())
Y = ((), (1,))
A = ((1, 0, 0, 1), ())
B = rt.times(L, Y)
D = rt.times(Q, B)
T = (ONE, L, Q, Y)


def pencil(a):
    return pl.combine(A, B, a)


def small(a):
    return pl.combine(((2,), ()), B, a)


def no_common(u, v):
    # A common point must kill both norms and the cross product.
    a, b = u
    c, d = v
    cross = pl.plus(pl.prod(a, d), pl.prod(b, c), -1)
    return rt.coprime(rt.norm(u), rt.norm(v)) or rt.coprime(rt.norm(u), cross)


def regular(u):
    n = rt.norm(u)
    # L, Q and Y are disjoint, simple, and avoided by u.
    assert all(rt.coprime(n, w) for w in (L[0], Q[0], pl.pd.CURVE))


def same_mod(u, v, modulus):
    return all(not rt.remainder(a, modulus) for a in pl.combine(u, v))


def check_word(u, v, a, b):
    # u = f_a, v = f_b on Q,L,Y. At L and Y they agree. At Q the
    # retained list is (2+a B,2+b B,1,L,y). Its order is significant.
    regular(u)
    regular(v)
    assert no_common(u, v)
    for t, i in ((u, a), (v, b)):
        assert same_mod(t, small(i), Q[0])
        assert same_mod(t, A, L[0])
        assert not rt.remainder(pl.plus(t[0], A[0], -1), pl.pd.CURVE)
    assert a and b and a != b
    # Expansion modulo Q in 1,x,y,xy. The remaining two columns L,y
    # cannot be interchanged by a diagonal translation.
    qlist = [{0: 2, 2: 3*i, 3: i} for i in (a, b)]
    qlist += [{0: 1}, {0: 3, 1: 1}, {2: 1}]
    assert len(Basis(qlist)) == 4
    assert len(Basis(qlist[:3])) == 2
    assert len(rt.remainder(pl.prod(L[0], L[0]), Q[0])) == 2
    assert rt.remainder(pl.pd.CURVE, Q[0]) == (18,)
    # The repairing evaluation (Q,small(a),small(b),1,L,y) has just
    # its first row. On either small divisor B is a nonzero constant.
    for i in (a, b):
        regular(small(i))
    assert no_common(small(a), small(b))
    assert 2 - Fraction(2*b, a) and 2 - Fraction(2*a, b)
    key = ('Q', min(a, b), max(a, b))
    return key, (1 if a < b else -1)


def star(i):
    return ('H', normalize(pencil(i)))


def odd(a, b):
    return {a: 1, b: -1}


def elliptic(engine, negative=True):
    # Last arc wraps to the involute in the negative case. Two new
    # determinants use different lifts of the same (1,2) quartic.
    F = [odd(star(i), star(-i)) for i in (1, 2, 3)]
    P = [{1: 1}, {2: 1}, {0: -1 if negative else 1}]
    edges = [(1, 2), (2, 3), (3, -1 if negative else 1)]
    raw, repairs, lifts = [], [], []
    for a, b in edges:
        arc = Counter()
        for s in (1, -1):
            u, v = pencil(s*a), pencil(s*b)
            q, sign = check_word(u, v, s*a, s*b)
            assert pl.combine(v, u) == tuple(pl.trim(s*(b-a)*t for t in p) for p in B)
            # Q is fourth (position 4 in u,v,1,L,Q,y), hence positive.
            arc[star(s*a)] += s
            arc[star(s*b)] -= s
            arc[q] += s*sign
            repairs.append({q: sign})
        j = len(raw)
        raw.append(dict(arc))
        lifts.append({j: 1, 5+2*j: -1, 6+2*j: 1})
    for j in (1, 2):
        arc, ends = Counter(), []
        for s in (1, -1):
            u = pencil(s)
            h = pl.combine(pencil(2*s), rt.times(D, u), s*j)
            assert pl.degree(h) == 15
            assert pl.combine(h, pencil(2*s)) == rt.times(
                u, tuple(pl.trim(s*j*t for t in p) for p in D))
            q, sign = check_word(u, h, s, 2*s)
            key = ('H', normalize(h))
            ends.append(key)
            arc[star(s)] -= s
            arc[key] += s
            arc[q] -= s*sign
        F.append(odd(*ends))
        P.append({0: 1})
        raw.append(dict(arc))
        lifts.append({len(raw)-1: 1, 5: 1, 6: -1})
    C = raw+repairs
    inside = sorted(set().union(*F))
    assert len(inside) == 10 and len(set().union(*C)) == 16
    assert len(Basis(C)) == (11 if negative else 10)
    ans = solve(P, F, C, lifts, engine)
    assert len(ans) == (5 if negative else 0)
    if negative:
        assert all(max(v.denominator for v in x.values()) == 2 for x in ans)
        assert not factor([{}]*5, C[:-1], F, engine)[0]
        assert not factor([{}]*5, raw, F, engine)[0]
    else:
        ok, z, phi = factor([{}]*5, C, F, engine)
        assert not ok and sum(x*phi.get(i, 0) for i, x in apply(F, z).items()) == 1
    # The next map retains the even part at every high pair.
    E = {k: {i: 1} for i, v in enumerate(F) for k in v}
    E.update({k: {} for k in set().union(*C) if k[0] == 'Q'})
    if engine:
        check = engine.coverage(inside, C, E)
        assert (check['outside'], check['wanted'], check['covered']) == (6, 5, 4+negative)
    return len(C), len(inside), 6, 4+negative


def check(root=None, full=False):
    engine = load_engine(root) if root else None
    return graph_tests(engine, full), elliptic(engine), elliptic(engine, False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    print('signed cycles, (columns, inside, outside, covered) negative and positive',
          check(args.engine, args.full))
