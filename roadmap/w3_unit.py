"""Exact local closure in arbitrary free rank. See LOCAL.md and UNIT.md.

    .venv/bin/python -B roadmap/w3_unit.py
    .venv/bin/python -B roadmap/w3_unit.py --engine
    .venv/bin/python -B roadmap/w3_unit.py --full

reduce_closed(Group([0, 0, 2]), f) returns a finite rational q -> coefficient
dictionary. Input keys are the original edges of w3ring.py. No bound on runtime
is claimed. Column searches grow until exact membership is certified.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, count, product
from pathlib import Path

from flint import fmpz_mat

from w3_rank import Group, axpy, column, differential, eps, reduce_high, span, valid
from w3_skew import reduce_two, square
from w3_wedge import det, triangle_witness
from w3ring import edges, boundary, e_points


class Basis:
    """Sparse exact column elimination, retaining witnesses for every pivot."""
    def __init__(self):
        self.pivots = {}

    def reduce(self, v):
        v = {i: Q(c) for i, c in v.items() if c}
        used = {}
        while v:
            i = min(v)
            if i not in self.pivots:
                break
            c = v[i]
            w, proof = self.pivots[i]
            axpy(v, w, -c)
            axpy(used, proof, c)
        return v, used

    def insert(self, key, v):
        rem, used = self.reduce(v)
        if not rem:
            return False
        i = min(rem)
        d = rem[i]
        proof = {key: 1/d}
        axpy(proof, used, -1/d)
        self.pivots[i] = {j: c/d for j, c in rem.items()}, proof
        return True

    def solve(self, v):
        rem, used = self.reduce(v)
        return None if rem else used


def check(G, f, answer):
    result = {}
    for q, c in answer.items():
        if not valid(G, *q):
            raise ValueError(f"invalid tuple {q}")
        axpy(result, eps(G, q), c)
    if result != {e: v for e, v in f.items() if v}:
        raise ValueError("the supplied witness does not reconstruct the input")


def base_matrices(m):
    G = Group([m])
    es = edges(G)
    qs = [q for q in product(G.elements(), repeat=4) if valid(G, *q)]
    coords = list(product(G.elements(), repeat=2))
    J = [[d.get(k, 0) for d in map(boundary, es)] for k in coords]
    cols = [eps(G, q) for q in qs]
    S = [[c.get(k, 0) for c in cols] for k in es]
    return es, qs, J, S


@lru_cache(None)
def finite_basis(mods):
    G = Group(mods)
    basis = Basis()
    for q in product(G.elements(), repeat=4):
        if valid(G, *q):
            basis.insert(q, eps(G, q))
    return basis


def finite_check(m, engine=False, save=None):
    es, qs, J, S = base_matrices(m)
    if not es:
        assert m == 1
        return
    d = fmpz_mat(J)
    r = len(es) - d.rank()
    if qs:
        assert (d * fmpz_mat(S)).is_zero()
        assert fmpz_mat(S).rank() == r
    assert len(finite_basis((m,)).pivots) == r
    if engine and qs:
        import encabulator
        folder = None if save is None else Path(save) / f"local-c{m}"
        if folder:
            import json
            folder.mkdir(parents=True, exist_ok=True)
            (folder/"labels.json").write_text(json.dumps({"edges": es, "instances": qs})+"\n")
        report = encabulator.gap(J, S, len(es), folder=folder, out=folder/"gap.json" if folder else None)
        assert report["checked"] and report["gap"] == 0 and report["rank_S"] == r
    print(f"C{m} edges={len(es)} tuples={len(qs)} kernel={r} gap=0", flush=True)


def total(B, f):
    """Push the loop-completed unit edges to the displacement h."""
    out = {}
    for (X, Y), c in f.items():
        h = B.sub(Y[0][1:], X[0][1:])
        axpy(out, {h: 1, B.zero(): -1}, c)
    return out


def hh(B, s, k):
    out = {}
    for a, b in product((s, B.neg(s), B.zero()), (k, B.neg(k), B.zero())):
        axpy(out, {B.add(a, b): 1}, (-2 if a == B.zero() else 1)*(-2 if b == B.zero() else 1))
    return out


def product_lift(B, i, s, k):
    """Lift H(s)H(k) using the two families of section 2."""
    o = B.zero()
    # a=s, b=R=0. Subtract the first family and restore its span-two terms
    # using the polarization lift of each off-diagonal entry.
    q = column(i, (1, 0, 0, 2), (s, B.add(s, k), s, o))
    w = {q: Q(-1)}
    for a, b, c in ((s, k, 1), (B.add(s, k), o, 1), (s, o, -1), (B.add(s, k), k, -1)):
        if a != b:
            axpy(w, square(B, i+1, a, b, o, reflect=True), Q(-c, 2))
    return w


def boxes(B):
    for radius in count(1):
        yield Group(B.mods, radius).elements()
        if 0 not in B.mods:
            raise ValueError("failed to span a finite target")


def lift_total(B, i, mu):
    if not mu:
        return {}
    basis, seen = Basis(), set()
    for pts in boxes(B):
        for s, k in product(pts, repeat=2):
            if s == B.zero() or k == B.zero() or k < s or (s, k) in seen:
                continue
            seen.add((s, k))
            if basis.insert((s, k), hh(B, s, k)):
                coeff = basis.solve(mu)
                if coeff is not None:
                    answer = {}
                    for (a, b), c in coeff.items():
                        axpy(answer, product_lift(B, i, a, b), c)
                    return answer


def columns(B, i, h, k, a, b):
    """The two families of (2), translated by a on the left and b on the right."""
    o, s = B.zero(), B.add(h, k)
    for ints, transverse in (((0, 0, 0, 1), (o, s, h, B.neg(h))),
                             ((0, 1, 1, 0), (o, o, B.neg(k), s))):
        yield column(i, ints, tuple(B.add(z, b if j else a) for j, z in zip(ints, transverse)))


def projected(G, q):
    return {e: c for e, c in eps(G, q).items() if span(e)}


def unit_lift(G, i, f):
    if not f:
        return {}
    B = Group(G.mods[1:])
    basis, seen = Basis(), set()
    # Enumerate by endpoint window. Keep all terms, even ones outside the input.
    for pts in boxes(B):
        limits = set(pts)
        for h, k in product(pts, repeat=2):
            if B.zero() in (h, k, B.add(h, k)):
                continue
            for a, b in product(pts, repeat=2):
                for q in columns(B, i, h, k, a, b):
                    if q in seen or any(t[1:] not in limits for t in q):
                        continue
                    seen.add(q)
                    assert valid(G, *q)
                    if basis.insert(q, projected(G, q)):
                        solution = basis.solve(f)
                        if solution is not None:
                            return solution


def small_witness(G, f):
    """Try the input labels first, bounding the cost of this optional pass."""
    pts = sorted({a for X, Y in f for a in (*X, *Y)})
    if len(pts) > 10:
        return None
    basis = Basis()
    for q in product(pts, repeat=4):
        if valid(G, *q) and all(a in pts for a in e_points(G, *q).values()):
            if basis.insert(q, eps(G, q)):
                ans = basis.solve(f)
                if ans is not None:
                    return ans
    return None


def wedge(B, rem):
    """Coordinates of the alternating moment on all intervals."""
    out = {}
    for triple in combinations(range(B.mods.count(0)), 3):
        def restrict(a):
            return tuple(a[j] for j in triple)
        for (X, Y), c in rem.items():
            if span((X, Y)):
                a, b = X[0][1:], X[1][1:]
                h = B.sub(Y[0][1:], a)
                axpy(out, {(X[0][0], triple): det(restrict(a), restrict(b), restrict(h))}, c)
    return out


@lru_cache(None)
def wedge_template():
    return triangle_witness()[0]


def wedge_lift(B, i, triple, c):
    def embed(z):
        vec = list(B.zero())
        for j, a in zip(triple, z[1:], strict=True):
            vec[j] = a
        return (i+z[0]-2, *vec)
    return {tuple(map(embed, q)): Q(c, 2)*v for q, v in wedge_template().items()}


def rescue_three(i):
    """The five-column identity of DEGREE-TWO.md on the C3 slice at i."""
    pts = lambda row: tuple((i + a, b) for a, b in row)
    return {pts(((-1, 0), (0, 0), (0, 1), (-1, 1))): -1,
            pts(((-1, 0), (-1, 1), (-1, 2), (0, 0))): 1,
            pts(((-1, 0), (0, 2), (0, 0), (-1, 1))): -1,
            pts(((-1, 0), (-1, 1), (-1, 2), (0, 1))): -1,
            pts(((-1, 0), (0, 1), (0, 0), (-1, 2))): -1}


def reduce_closed(G, f):
    """Compute a witness for an edge cycle over Z^r x T, T finite, excluding C3 alone.

    List all free factors first and omit C_1 from the moduli. The trivial group is represented by Group([]).
    """
    r = G.mods.count(0)
    if any(m < 2 for m in G.mods[r:]) or G.mods[:r] != (0,)*r:
        raise ValueError("expected free factors followed by orders >= 2")
    f = {e: Q(c) for e, c in f.items() if c}
    if not f:
        return {}
    for X, Y in f:
        if X == Y or any(len(T) != 2 or tuple(sorted(T)) != T for T in (X, Y)):
            raise ValueError("invalid edge")
        if any(len(z) != len(G.mods) or G.norm(z) != z for z in (*X, *Y)) or G.add(*X) != G.add(*Y):
            raise ValueError("noncanonical labels or unequal sums")
    if differential(f):
        raise ValueError("expected a closed input")
    if G.mods == (3,):
        raise ValueError("nonzero cycles on C3 alone have no valid witness")
    if not r:
        answer = finite_basis(G.mods).solve(f)
        if answer is None:
            raise ValueError("finite base failed")
    elif G.mods in ((0,), (0, 2)):
        if G.mods == (0,):
            # Use the general finite search for Z, justified by W3 Theorem 7.3.
            return enumerate_witness(G, f)
        from w3_z_c2 import reduce_closed as binary
        answer = binary(f)
    else:
        # A cheap preliminary pass can avoid introducing extra slices.
        if len(f) <= 64:
            proof = small_witness(G, f)
            if proof is not None:
                check(G, f, proof)
                return proof
        rem, answer = reduce_high(G, f)
        rem, w = reduce_two(G, rem)
        axpy(answer, w)
        B = Group(G.mods[1:])

        def subtract(proof):
            for q, c in proof.items():
                assert valid(G, *q)
                axpy(rem, eps(G, q), -c)
            axpy(answer, proof)

        def interval(i):
            return {e: v for e, v in rem.items() if span(e) and e[0][0][0] == i}

        # Zero the exterior cube before clearing displacement totals. Each
        # product lift has wedge zero by the four-bracket cancellation in
        # WEDGE.md, even for an arbitrary third label in the square moves.
        for (i, triple), c in wedge(B, rem).items():
            subtract(wedge_lift(B, i, triple, c))
        assert not wedge(B, rem)
        for i in sorted({X[0][0] for X, Y in rem if span((X, Y))}):
            subtract(lift_total(B, i, total(B, interval(i))))
            assert not total(B, interval(i)) and not wedge(B, interval(i))
            subtract(unit_lift(G, i, interval(i)))
            assert not interval(i)
        slices = defaultdict(dict)
        for (X, Y), c in rem.items():
            assert span((X, Y)) == 0
            x, y = (tuple(a[1:] for a in T) for T in (X, Y))
            slices[X[0][0]][x, y] = c
        for i, part in slices.items():
            if B.mods == (3,):
                # The displayed coordinate of the fixed generator equals one.
                axpy(answer, rescue_three(i), part[(((0,), (0,)), ((1,), (2,)))])
                continue
            proof = reduce_closed(B, part)
            axpy(answer, {tuple((i, *z) for z in q): c for q, c in proof.items()})
    check(G, f, answer)
    return answer


def enumerate_witness(G, f):
    """Exhaust full columns on increasing boxes for an already validated cycle."""
    basis, seen = Basis(), set()
    for pts in boxes(G):
        for q in product(pts, repeat=4):
            if q in seen or not valid(G, *q):
                continue
            seen.add(q)
            if basis.insert(q, eps(G, q)):
                w = basis.solve(f)
                if w is not None:
                    check(G, f, w)
                    return w


def relations_check(B):
    G = Group([0, *B.mods])
    pts, o = B.elements(), B.zero()
    for h, k in product(pts, repeat=2):
        if o in (h, k, B.add(h, k)):
            continue
        for flip, q in enumerate(columns(B, 0, h, k, o, o)):
            # Expand RHS minus LHS of (2), then undo the displayed multiplier.
            terms = {}
            def put(c, p, r, v):
                if v == o:
                    return
                if flip:
                    p, r = r, p
                a, b = p, B.sub(k if not flip else B.add(h, k), r)
                e = (((0, *a), (1, *b)), ((0, *B.add(a, v)), (1, *B.sub(b, v))))
                axpy(terms, {e: c})
            s = B.add(h, k)
            put(1, s, o, k)
            put(-1, o, o, k)
            put(1, s, k, B.neg(k))
            put(-1, k, k, B.neg(k))
            put(-1, k, o, s)
            put(1, o, o, s)
            put(1, k, k, h)
            put(-1, o, k, h)
            assert valid(G, *q) and projected(G, q) == terms, (q, terms, projected(G, q))
    for s, k in product(pts, repeat=2):
        if o in (s, k):
            continue
        col = {}
        for q, c in product_lift(B, 0, s, k).items():
            assert valid(G, *q)
            axpy(col, eps(G, q), c)
        units = {e: c for e, c in col.items() if span(e)}
        assert all(span(e) == 1 and e[0][0][0] == 0 for e in units)
        assert total(B, units) == hh(B, s, k)


def counterexample():
    G = Group([0, 0])
    q = ((0, 0), (1, 0), (0, 1), (0, 1))
    assert valid(G, *q)
    f = eps(G, q)
    assert not differential(f)
    moments = [sum(m * 2 * sum((u[0]+a[1]+b[1])**j for u in Y) -
                   m * 2 * sum((u[0]+a[1]+b[1])**j for u in X)
                   for (X, Y), m in f.items() for a, b in [X]) for j in range(5)]
    assert moments == [0, 0, 0, 0, 48], moments


def exercise(full):
    """Independent kernel inputs, with the original relation as verifier."""
    from w3_z_c2 import cycles
    cases = [([0, 4], (2, 4)), ([0, 0], (3, 3)), ([2, 2], (2, 2))]
    if full:
        cases += [([0, 6], (2, 6)), ([0, 0, 2], (2, 2, 2))]
    for spec, widths in cases:
        G = Group(spec)
        lines = defaultdict(list)
        for X in combinations_with_replacement(product(*(range(n) for n in widths)), 2):
            lines[G.add(*X)].append(X)
        es = sorted((X, Y) for pts in lines.values() for X in pts for Y in pts if X != Y)
        deps = list(cycles(map(boundary, es)))
        assert deps
        sample = deps if full and len(es) <= 20 else deps[-1:]
        for v in sample:
            f = {es[j]: Q(c) for j, c in v.items()}
            check(G, f, reduce_closed(G, f))
        print("independent kernel", spec, len(es), len(deps), "checked", len(sample), flush=True)
    T = Group([3])
    es = edges(T)
    [v] = cycles(map(boundary, es))
    part = {es[j]: c for j, c in v.items()}
    f = {tuple(tuple((0, *a) for a in X) for X in e): c for e, c in part.items()}
    A = Group([0, 3])
    check(A, f, rescue_three(0))
    check(A, f, reduce_closed(A, f))
    try:
        reduce_closed(T, part)
    except ValueError as exc:
        assert "C3 alone" in str(exc)
    else:
        raise AssertionError("C3 negative control failed")
    for spec in ([0, 0, 0], [0, 0, 0, 0, 2]):
        G = Group(spec)
        vecs = [tuple(int(i == j) for j in range(len(spec))) for i in range(3)]
        q = (G.zero(), *vecs)
        assert valid(G, *q)
        f = {e: Q(2, 3)*v for e, v in eps(G, q).items()}
        check(G, f, reduce_closed(G, f))
    B = Group([0, 0, 0, 0, 6])
    A = Group([0, *B.mods])
    for triple in combinations(range(4), 3):
        col = {}
        for q, c in wedge_lift(B, -4, triple, Q(-7, 3)).items():
            assert valid(A, *q)
            axpy(col, eps(A, q), c)
        assert not differential(col) and max(map(span, col)) == 1
        assert wedge(B, col) == {(-4, triple): Q(-7, 3)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    parser.add_argument("--save", type=Path)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    if args.save and not args.engine:
        parser.error("--save needs --engine")
    counterexample()
    for m in (1, 2, 4, 6):
        finite_check(m, args.engine, args.save)
    for spec in ([0], [4], [6], [0, 2], [0, 4], [0, 6]):
        relations_check(Group(spec, 1))
    exercise(args.full)
    print("OK: displacement lifts, unit relations and fourth moment 48")


if __name__ == "__main__":
    main()
