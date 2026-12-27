"""Two face maps, mixed repairs and a rank-two filling over Q.

    python3 -IB roadmap/star_kernel.py --engine ../Riemann-Encabulator-2

See STAR-KERNEL.md. The incidence algorithm works with labelled lifts.
All minors in the elliptic example are checked on actual functions.
Use RE2 to solve the repair and measure the image with exterior rows.
"""
import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rank_two as rt
from matrix_loops import apply, combine, load_engine, rank
from shared_faces import omit, parity, sign

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def add(out, base, remaining, c):
    """The base is unordered, only the remaining slots carry orientation."""
    key = tuple(sorted(base)), tuple(sorted(remaining))
    out[key] += c*parity(remaining)
    if not out[key]:
        del out[key]


def faces(x, promote):
    out = Counter()
    for (b, r), c in x.items():
        for i in r:
            add(out, b+(i,) if promote else b, omit(r, i), c*sign(r, i))
    return dict(out)


def d(x):
    return faces(x, True)


def D(x):
    return faces(x, False)


def marks(x, order, stride):
    out = Counter()
    for r, c in x.items():
        for choice in combinations_with_replacement(r, order):
            a = Counter(choice)
            b = tuple(i+stride*j for i in r for j in range(a[i]))
            add(out, b, tuple(i+stride*a[i] for i in r), c)
    return dict(out)


def cone(x, pool):
    out = Counter()
    for (b, r), c in x.items():
        apex = min(i for i in pool if i not in b)
        if apex not in r:
            add(out, b, (apex,)+r, c)
    return dict(out)


def lift(x):
    """Right inverse of d on d-cycles of positive base size."""
    assert not d(x)
    out = Counter()
    for (b, r), c in x.items():
        assert b
        a = min(b+r)
        if a in b:
            add(out, omit(b, a), (a,)+r, c)
    assert d(out) == x
    return dict(out)


def repair(v, pool):
    """Construct t with d D t = v. Applies to simultaneous labelled cycles."""
    assert not d(v) and not D(v)
    if not v:
        return {}
    w = lift(v)
    if D(w):
        w = combine(w, d(repair(D(w), pool)), 1)
    assert not D(w) and d(w) == v
    t = cone(w, pool)
    assert d(D(t)) == v
    return t


def fill(w, pool):
    """Return a change b in ker D and a filling z with w - b = d z."""
    assert not D(d(w))
    v = d(w)
    t = repair(v, pool)
    b = D(t)
    assert not D(b) and d(b) == v
    z = lift(combine(w, b, -1))
    assert d(z) == combine(w, b, -1)
    return t, b, z


@lru_cache(None)
def label(t):
    assert len(set(t)) == len(t) == 5
    f = rt.det(t)
    rt.norm(f)
    return f


def admissible(keys):
    # Every rank-plus-one subset after contraction. Distinct five-sets
    # are distinguished by full normalized functions, not by a hash.
    labels = {}
    for b, r in keys:
        assert len(set(b+r)) == len(b+r) and 1 <= len(b) <= 4
        for s in combinations(r, 6-len(b)):
            word = []
            for i in s:
                t = tuple(sorted(b+omit(s, i)))
                f = label(t)
                assert labels.setdefault(f, t) == t
                word.append(f)
            assert all(rt.disjoint(a, c) for a, c in combinations(word, 2))
    return len(labels)


def lists(x):
    out = Counter()
    for (b, r), c in x.items():
        assert len(b+r) == 6 or len(b) == 4
        if len(b+r) == 6:
            word = tuple(label(tuple(sorted(b+omit(r, i)))) for i in r)
        else:
            word = tuple(label(tuple(sorted(b+(i,)))) for i in r)
        rt.add_to(out, word, c)
    return dict(out)


def check_repairs(w, t, engine):
    h = {i: D({i: 1}) for i in t}
    rows = sorted(set(w).union(*h.values()))
    deletion = {j: d({j: 1}) for j in rows}
    quad = sorted(set().union(*deletion.values()))
    star = {k: lists(D({k: 1})) for k in quad}
    nxt = {k: {(side, row): c for side, part in enumerate((star[k], lists(d({k: 1}))))
               for row, c in part.items()} for k in quad}
    assert all(not D(col) for col in h.values())
    cols = {k: apply(deletion, col) for k, col in h.items()}
    v = d(w)
    assert apply(cols, t) == v and v
    assert all(not apply(nxt, col) for col in cols.values())
    exterior = set(quad)-set(v)
    r = rank(cols.values())
    s = rank([{i: a for i, a in col.items() if i in exterior} for col in cols.values()])
    wanted = len(v)-rank([nxt[k] for k in v])
    if engine:
        result = engine.coverage(sorted(v), list(cols.values()), nxt)
        assert (r, s, wanted, len(exterior)) == tuple(result[k] for k in
            ('rank_A', 'rank_out', 'wanted', 'outside'))
        changes = list(h.values())
        sol = engine.joint_cancellation(deletion, star, w, changes)
        assert sol['status'] == 'separately_cancelling_representative'
        coeff = {list(h)[int(i)]: Fraction(a) for i, a in sol['y'].items()}
        assert apply(cols, coeff) == v and coeff == t
        assert engine.joint_cancellation(deletion, star, w, changes[1:])[
            'status'] == 'local_residual_persists'
        broken = dict(next(iter(cols.values())))
        broken[next(iter(broken))] *= -1
        try:
            engine.coverage(sorted(v), [broken], nxt)
        except engine.Rejected:
            pass
        else:
            raise AssertionError("Reversed sign accepted")
    return len(v), len(exterior), r, s, wanted


def trace(v):
    """Descend a simultaneous cycle to an ordinary cycle on the labels."""
    assert not d(v) and not D(v)
    while v:
        w = lift(v)
        if not next(iter(w))[0]:
            assert not D(w)
            return w
        v = D(w)
    return {}


def project_colours(x):
    out = Counter()
    for (b, r), c in x.items():
        assert not b
        s = tuple(i % 6 for i in r)
        if len(set(s)) == len(s):
            add(out, (), s, c)
    return {r: c for (_, r), c in out.items()}


def sparse_fill(cols, target):
    """Exact column reduction retaining the coefficients of each pivot."""
    pivots = {}
    for key in list(cols)+[None]:
        vec = dict(target if key is None else cols[key])
        rep = {} if key is None else {key: 1}
        while vec:
            i = min(vec)
            if i not in pivots:
                if key is None:
                    raise ValueError("Nonzero link homology class")
                pivots[i] = vec, rep
                break
            u, a = pivots[i]
            factor = -Fraction(vec[i], u[i])
            vec = combine(vec, u, factor)
            rep = combine(rep, a, factor)
        if key is None:
            result = {k: -x for k, x in rep.items()}
            assert apply(cols, result) == target
            return result


def chart_repair(v, facets):
    """Use faces of individual charts only. Requires vanishing link classes."""
    assert not d(v) and not D(v)
    if not v:
        return {}
    w = lift(v)
    w = combine(w, d(chart_repair(D(w), facets)), 1)
    assert not D(w) and d(w) == v
    out = {}
    for b in sorted({i for i, _ in w}):
        rows = {k: c for k, c in w.items() if k[0] == b}
        size = len(next(iter(rows))[1])+1
        src = sorted({(b, r) for f in facets if set(b) <= set(f)
                      for r in combinations(sorted(set(f)-set(b)), size)})
        out.update(sparse_fill({k: D({k: 1}) for k in src}, rows))
    assert d(D(out)) == v
    return out


@lru_cache(None)
def twisted_minor(t):
    if not t or t[-1] < 16:
        return rt.minor(t)
    f = rt.ZERO
    for i, j in enumerate(t):
        a = rt.COLUMNS[j % 16][len(t)-1]
        if j >= 16 and len(t) == 1:
            # Crossing the seam acts by I + x e_01.
            a = rt.td.pl.combine(a, rt.times(((0, 1), ()), rt.COLUMNS[j % 16][1]), 1)
        f = rt.td.pl.combine(f, rt.times(a, twisted_minor(omit(t, j))),
                             (-1)**(len(t)-1+i))
    return f


def twisted(engine):
    """A circle of eight-slot charts with a nonconstant change of frame."""
    facets = [tuple(j % 16 for j in range(i, i+8)) for i in range(16)]
    labels = {}
    for i, face in enumerate(facets):
        for s in combinations(range(i, i+8), 5):
            k = tuple(sorted(j % 16 for j in s))
            f = rt.td.normalize(twisted_minor(s))
            assert labels.setdefault(k, f) == f
        for s in combinations(face, 6):
            word = [labels[tuple(sorted(omit(s, j)))] for j in s]
            assert all(rt.disjoint(a, b) for a, b in combinations(word, 2))
    assert len(set(labels.values())) == len(labels)
    # The dD columns meet across adjacent charts, including the seam.
    columns = []
    for f in facets:
        base = f[1:3]
        remaining = f[:1]+f[3:]
        t = Counter()
        add(t, base, remaining, 1)
        columns.append(d(D(t)))
    v = {}
    for col in columns:
        v = combine(v, col, 1)
    assert all(set(a) & set(b) for a, b in zip(columns, columns[1:]+columns[:1]))
    assert len({i for k in v for i in k[0]+k[1]}) == 16
    assert len(v) < sum(map(len, columns))
    # Forget the chosen decomposition. Only v and the 16 charts are needed.
    t = chart_repair(v, facets)
    w = lift(v)
    z = lift(combine(w, D(t), -1))
    assert d(z) == combine(w, D(t), -1)

    def functions(y):
        ans = Counter()
        for (b, r), c in y.items():
            assert len(b+r) == 6
            rt.add_to(ans, tuple(labels[tuple(sorted(b+omit(r, j)))] for j in r), c)
        return dict(ans)

    target = functions(D(w))
    assert target and target == {k: -c for k, c in rt.boundary(functions(D(z))).items()}
    if engine:
        cols = {k: d(D({k: 1})) for k in t}
        rows = sorted(set(v).union(*cols.values()))
        nxt = {k: {(side, j): c for side, op in enumerate((d, D))
                   for j, c in op({k: 1}).items()} for k in rows}
        proof = engine.coverage(sorted(v), list(cols.values()), nxt)
        assert proof['covered'] >= 1 and apply(cols, t) == v
    return len(labels), len(v), len(t), len(z), len(target)


def flags(pool, b, l):
    for base in combinations(pool, b):
        for r in combinations([i for i in pool if i not in base], l):
            yield base, r


def dimension(n, b, l):
    return sum((-1)**(j-1)*comb(n, b-j)*comb(n-b+j-1, l+j) for j in range(1, b+1))


def full_lists(engine):
    results = []
    for n, b, l in ((6, 1, 4), (7, 2, 4), (8, 3, 4), (8, 2, 4), (8, 2, 5)):
        pool = tuple(range(n))
        inside = list(flags(pool, b, l))
        nxt = {k: {(side, j): c for side, op in enumerate((d, D))
                   for j, c in op({k: 1}).items()} for k in inside}
        cols = [d(D({key: 1})) for key in flags(pool, b-1, l+2)]
        size = dimension(n, b, l)
        if engine:
            proof = engine.coverage(inside, cols, nxt)
            assert proof['covered'] == proof['wanted'] == size and not proof['outside']
        else:
            assert len(inside)-rank(nxt.values()) == rank(cols) == size
        # Run the descent on a combination touching the whole input list.
        target = Counter()
        for i, col in enumerate(cols):
            for k, c in col.items():
                target[k] += c*(i+1)**2
        target = {k: c for k, c in target.items() if c}
        assert target and d(D(repair(target, pool))) == target
        results.append(size)
    return tuple(results)


def check(root=None):
    engine = load_engine(root) if root else None
    pool = rt.POOL
    x = {omit(pool, i): sign(pool, i) for i in pool}
    w = marks(x, 2, 6)
    y = marks(x, 1, 6)
    t = marks({pool: 1}, 2, 6)
    z = marks({pool: 1}, 1, 6)
    assert D(t) == combine(w, d(z), 1)
    assert lists(D(w)) == rt.boundary(lists(y)) == rt.boundary(lists(D(z)))
    assert lists(y) == rt.marks(x)[0]
    assert d(w) == D(marks(x, 3, 6))
    # The formal third marks cancel out. No determinant of one is needed.
    assert not D(d(w)) and not d(d(w))
    assert all(len({j % 6 for j in base+r}) < 6 for base, r in d(w))
    assert project_colours(trace(d(w))) == x
    # Independently solve the problem by labelled contraction.
    a, b, u = fill(w, tuple(range(18)))
    assert lists(D(w)) == {k: -v for k, v in rt.boundary(lists(D(u))).items()}
    report = check_repairs(w, t, engine)
    num = admissible(set(a) | set(t) | set(z) | set(w) | set(b) | set(u) | set(d(w)))
    assert report == (450, 90, len(t), len(t)-1, 1)
    assert len(lists(D(w))) == 150
    return report, len(a), len(b), len(u), num, full_lists(engine), twisted(engine)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    print('repair, contraction, functions', check(parser.parse_args().engine))
