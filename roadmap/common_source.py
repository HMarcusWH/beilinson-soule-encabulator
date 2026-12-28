"""Concentrate an elliptic group boundary at one determinant, retaining all rows.

    python3 -IB roadmap/common_source.py --engine ../Riemann-Encabulator-2

The interpolation problem is over Q. Its unique polynomial of degree <675
is specified by congruences. Reduction checks invertibility and simple
disjoint divisors. No modular solution of a rational chain equation is used.
"""
import argparse
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import source_torus as st
from source_factorization import Basis, apply, axpy, factor, load_engine, native, primitive_system, scaled
from source_torus import Q, left, last, pl, rt, skip

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def reduce_poly(a):
    return pl.trim(i % rt.P for i in a)


def times(a, b):
    return reduce_poly(pl.prod(a, b))


def plus(a, b, s=1):
    return reduce_poly(pl.plus(a, b, s))


def inverse(a, b):
    """Polynomial inverse modulo b over the good residue field."""
    a = rt.remainder(a, b)
    r, s = b, a
    x, y = (), (1,)
    while s:
        if len(r) < len(s):
            r, s, x, y = s, r, y, x
            continue
        t = (0,)*(len(r)-len(s)) + (r[-1]*pow(s[-1], -1, rt.P) % rt.P,)
        r, x = plus(r, times(t, s), -1), plus(x, times(t, y), -1)
    assert len(r) == 1
    z = times(x, (pow(r[0], -1, rt.P),))
    assert rt.remainder(times(z, a), b) == (1,)
    return z


def data(copies=1):
    """Use one common determinant for one or more distinct families of lifts."""
    assert copies >= 1
    # f_i is the Vandermonde row at i+2 in the basis 1,x,x^2,x^3,xy,y.
    f = tuple(((1, a, a**2, a**3), (a**5, a**4)) for a in range(2, 8))
    assert all(rt.disjoint(x, y) for x, y in combinations(f, 2))
    t = []
    r, product = (), (1,)
    for block in range(copies*len(f)):
        copy, i = divmod(block, len(f))
        g = f[i]
        for other in skip(f, i):
            order = 2+len(t) % 30
            v = ((0,)*(order//2)+(1,), ()) if order % 2 == 0 else (
                (), (0,)*((order-3)//2)+(1,))
            u = pl.combine(other, pl.times(v, g), copy+1)
            assert pl.degree(u) == order+6
            assert all(rt.disjoint(u, x) for x in f)
            t.append(u)
            n = reduce_poly(rt.norm(u))
            # On u=c+d*y=0, g=g0+g1*y has value (d*g0-c*g1)/d.
            c, d = u
            z = plus(times(d, g[0]), times(c, g[1]), -1)
            e = times(plus(z, times(d, r), -1), inverse(times(d, product), n))
            r = plus(r, times(product, rt.remainder(e, n)))
            product = times(product, n)
    assert len(r) < len(product) == 675*copies+1
    h = r, product
    assert pl.degree(h) == 1350*copies+3
    assert all(rt.disjoint(h, x) for x in f+tuple(t))
    # Verify the full Chinese remainder system after all additions.
    for j, (c, d) in enumerate(t):
        a, b = f[(j//5) % len(f)]
        test = plus(times(plus(r, a, -1), d), times(plus(product, b, -1), c), -1)
        assert not rt.remainder(test, reduce_poly(rt.norm((c, d))))
    return f, t, h


def split(column):
    """Quotient the first rows by the contribution at 0. Keep recovery data."""
    outside, recovery = {}, {}
    for word in {t for t, _ in column}:
        i = 1 if word[0] == 0 else 0
        base = column.get((word, word[i]), 0) if i else 0
        if base:
            recovery[0, word[1:]] = base
        for label in word[i+1:]:
            a = column.get((word, label), 0)-base
            if a:
                outside[word, label] = a
    return outside, recovery


def check(root=None, solver_root=None):
    engine = load_engine(root) if root else None
    f, t, h = data()
    # Numeric ids refer to actual function lines. The common label is 0.
    ids = st.compact()
    apex = ids(h)
    old = tuple(map(ids, f))
    new = tuple(map(ids, t))
    assert len(set((apex,)+old+new)) == 37
    B, R, changes, original, concentrated, transfers = [], [], [], [], [], []
    for i, g in enumerate(old):
        a, u = skip(old, i), new[5*i:5*i+5]
        face = skip(tuple(range(6)), i)
        B.append({skip(face, j): (-1)**j for j in range(5)})
        x = Q(g, a)
        original.append(x)
        y = Q(apex, u)
        concentrated.append(y)
        R.append(scaled(left(y), -1))
        weights = {len(changes): 1}
        changes.append(axpy(dict(x), Q(g, u), -1))
        for j, label in enumerate(u):
            tail = skip(u, j)
            weights[len(changes)] = (-1)**j
            changes.append(axpy(Q(label, (g,)+tail), Q(label, (apex,)+tail), -1))
        transfers.append(weights)
        assert axpy(dict(R[i]), left(x), 1) == left(apply(changes, weights))
    assert all(not last(v) for v in original+concentrated+changes)
    z = {i: (-1)**i for i in range(6)}
    assert not apply(B, z) and not left(apply(original, z))
    C = list(map(left, changes))
    target = apply(R, z)
    assert target == apply(C, apply(transfers, z))
    outside, recovery = zip(*(split(c) for c in C))
    kernel = Basis(outside).kernel
    assert len(Basis(C)) == 36 and len(kernel) == 1
    v = kernel[0]
    rebuilt = axpy(apply(changes, v), apply(recovery, v), 1)
    assert not left(rebuilt) and not last(rebuilt)
    # Here recovery even agrees before residue projection, up to scale.
    goal = apply(concentrated, z)
    assert not Basis([apply(recovery, v)]).reduce(goal)[0]
    assert not Basis(outside[:-1]).kernel and not Basis(outside[1:]).kernel
    assert len(target) == 120
    assert len(apply(concentrated, z)) == 30
    B, R = primitive_system(B, R)
    ok, A, _ = factor(B, C, R, engine)
    assert ok
    extended = {**z, 6: 1, 7: -2, 8: 1, 9: -3}
    assert not apply(B, extended) and apply(A, extended) == apply(transfers, z)
    repaired = axpy(apply(concentrated, z), apply(changes, apply(A, extended)), 1)
    assert repaired and not last(repaired) and not left(repaired)
    assert not factor(B, C[:-1], R, engine)[0]
    assert not factor(B, C[1:], R, engine)[0]
    if solver_root:
        # R is supported on the distinguished block. Any matching image
        # on ker B must vanish in the outside quotient.
        assert native(solver_root, B, [apply(C, v)], R, True)
        assert not native(solver_root, B, [], R, False)
    return pl.degree(h), len(target), len(C), len(Basis(outside)), len(repaired)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    parser.add_argument('--solver-root', type=Path)
    args = parser.parse_args()
    print('order, residual, independent columns, exterior rank, repaired terms',
          check(args.engine, args.solver_root))
