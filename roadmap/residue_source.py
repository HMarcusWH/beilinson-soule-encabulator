"""Two overlapping coloured sources and the residue of an apartment.

    python3 -IB roadmap/residue_source.py --engine ../Riemann-Encabulator-2 --full

See FRAME-RESIDUES.md. Exact rational equations, including both auxiliary
boundaries. The inputs checked here bound. No primitive nonvanishing is assumed.
"""
import argparse
from collections import Counter
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import source_torus as st
from rank_two import det, disjoint, norm, remainder, P
from matrix_loops import modular_rank
import plucker_reduction as pl
from shared_faces import parity
from source_factorization import Basis, apply, axpy, factor, load_engine, scaled
from terminal_differential import normalize
from stable_flags import faces

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def omit(t, i):
    return t[:i]+t[i+1:]


def boundary(t):
    return {omit(t, i): (-1)**i for i in range(len(t))}


def source(n, q, engine):
    m = n+1
    alpha = m-2**(q-1)
    # Diagonals with entries powers of 2. Store the positions with
    # nonzero exponent. The auxiliary rank is max(2m, binomial(m,2)).
    sets = {'g': (0,), 'i': (0,), 'D': (0, m), 'W': tuple(range(m-1))}
    def row(block, kind, t):
        return block, tuple((i, tuple((k, i-t[0]) for k in sets[kind]) if i != t[0] else ())
                            for i in t)
    chambers = [tuple(range(m))+(i,) for i in (m, m+1)]
    facets = sorted(set().union(*map(boundary, chambers)))
    loc = {v: i for i, v in enumerate(facets)}
    B, kernel = [], []
    for t in facets:
        col = {row(0, 'g', f): a for f, a in boundary(t).items()}
        for k, kind, coeff in ((1, 'D', 2), (2, 'W', alpha)):
            axpy(col, {row(k, kind, t): 1}, 1)
            axpy(col, {row(k, 'i', t): 1}, -coeff)
        B.append(col)
    for s in chambers:
        z = {loc[t]: a for t, a in boundary(s).items()}
        for k, kind, a in ((1, 'D', 1), (1, 'i', -2), (2, 'W', 1), (2, 'i', -alpha)):
            if a:
                z[len(B)] = a
            B.append({row(k, kind, t): -c for t, c in boundary(s).items()})
        kernel.append(z)
    assert all(not apply(B, v) for v in kernel)
    assert len(Basis(kernel)) == 2 and len(Basis(B)) == len(B)-2
    # Removing a necessary witness loses exactly one direction.
    assert len(Basis(B[:-2]+B[-1:]).kernel) == 1
    assert len(Basis(B[:-1]).kernel) == (1 if alpha else 2)
    if engine:
        assert engine.rank(B) == len(B)-2
    return chambers, facets, B, kernel


def curve(engine):
    chambers, facets, B, kernel = source(4, 2, engine)
    ids = st.compact()
    actual, choices = {}, {}
    for c in chambers:
        forms = tuple(det(t) for t in boundary(c))
        assert all(disjoint(a, b) for a, b in combinations(forms, 2))
        for i, t in enumerate(boundary(c)):
            f, tail = forms[i], omit(forms, i)
            # Full rank at every determinant, tested by substitution in
            # the residue algebra after reduction.
            a, b = f
            values = [remainder(pl.plus(pl.prod(u, b), pl.prod(v, a), -1), norm(f))
                      for u, v in tail]
            assert modular_rank([r+(0,)*(len(norm(f))-1-len(r))
                                           for r in values], P) == 5
            if t in actual:
                assert f == actual[t][0]
                st.residues(f, actual[t][1], tail)
            actual[t] = f, tail
            choices[c, t] = st.Q(ids(f), tuple(map(ids, tail)))
    X = []
    for j, t in enumerate(facets):
        f, tail = actual[t]
        moved = tuple(normalize(pl.combine(v, f, 17+j+i)) for i, v in enumerate(tail))
        assert all(disjoint(a, b) for a, b in combinations((f,)+moved, 2))
        st.residues(f, tail, moved)
        X.append(st.Q(ids(f), tuple(map(ids, moved))))
    X += [{} for _ in range(8)]
    lifts = [axpy(dict(u), X[facets.index(t)], -1) for (c, t), u in choices.items()]
    assert all(not st.last(u) for u in lifts+X)
    R = [scaled(st.left(u), -1) for u in X]
    C = list(map(st.left, lifts))
    ok, A, H = factor(B, C, R, engine)
    assert ok
    repaired = []
    for c, z in zip(chambers, kernel):
        y = axpy(apply(X, z), apply(lifts, apply(A, z)), 1)
        assert not st.left(y) and not st.last(y)
        original = apply([choices[c, t] for t in boundary(c)], {i: (-1)**i for i in range(6)})
        assert y == original and len(y) == 30
        repaired.append(y)
    assert len(axpy(dict(repaired[0]), repaired[1], -1)) == 60
    assert not factor(B, C[:-1], R, engine)[0]
    return (len(B), len(set().union(*B)), len(Basis(B)), len(C), len(Basis(C)),
            len(set().union(*C, *R)))


def links(r, engine):
    # Signed residue at each line of a subdivided apartment boundary.
    # After removing the first line the rest is a quotient flag.
    full = tuple(range(r))
    chain, links = {}, [Counter() for _ in full]
    for p in permutations(full):
        flag = tuple(tuple(sorted(p[:i])) for i in range(1, r))
        chain[flag] = (-1)**(r-1)*parity(p)
        links[p[0]][tuple(tuple(x for x in h if x != p[0]) for h in flag[1:])] -= chain[flag]
    assert not apply({f: faces(f) for f in chain}, chain)
    for i, z in enumerate(links):
        expected = {tuple(tuple(sorted(p[:j])) for j in range(1, r-1)):
                    (-1)**(i+r-2)*parity(p) for p in permutations(omit(full, i))}
        assert z == expected and not apply({f: faces(f) for f in z}, z)
    assert len(chain) == factorial(r)
    # Circuits in a constant frame. For every ordered star, record the
    # partition induced by successive joins, omitting the indiscrete one.
    total = 0
    for h in range(3, r+1):
        stars = []
        for i in range(h):
            cols = {}
            others = omit(tuple(range(h)), i)
            for p in permutations(others):
                f = tuple(tuple(sorted((i,)+p[:l])) for l in range(1, h-1))
                cols[f] = (-1)**i*parity(p)
            stars.append(cols)
        assert not apply(stars, dict.fromkeys(range(h), 1))
        assert len(Basis(stars)) == h-1
        if engine:
            assert engine.rank(stars) == h-1
        total += sum(map(len, stars))
    return len(chain), total


def check(root=None, full=False):
    engine = load_engine(root) if root else None
    if full:
        for n, q in ((5, 2), (6, 3), (15, 5)):
            source(n, q, engine)
        links(7, engine)
    return curve(engine), links(6, engine)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    print('source (columns, rows, rank, corrections, rank, first rows), flags, star terms',
          check(args.engine, args.full))
