"""Quartic generation for complete triples supported on translates of E[4].

    .venv/bin/python -B roadmap/elliptic_quartic.py
    .venv/bin/python -B roadmap/elliptic_quartic.py --generate /tmp/quartic-four

First classify all pencils with four supported fibres over characteristic
zero by polynomial determinants. Then build J=(deletion, T^2-9) on triples.
Lift the filling columns from actual five-term boundaries, checking every
outside coordinate. Reconstruct the stored inputs and geometric witnesses
by default. See QUARTIC-FOUR.md for the argument and its scope.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat, fmpz_poly as Poly
from sympy import I, QQ_I, symbols

import encabulator
from elliptic_sums import certify

STORED = Path(__file__).resolve().parent / "evidence" / "quartic-four"
POINTS = range(16)


# Label 4i+j denotes iP+jQ for a basis of E[4].
def add(x, y):
    return 4*((x//4+y//4) % 4) + (x+y) % 4


def neg(x):
    return 4*((-(x//4)) % 4) + (-x) % 4


def total(points):
    out = 0
    for x in points:
        out = add(out, x)
    return out


def omit(q, i):
    return q[:i]+q[i+1:]


def ordered(q):
    return tuple(sorted(q))


def sign(q):
    return (-1)**sum(a > b for a, b in combinations(q, 2))


def translate(row, t):
    return ordered(add(x, t) for x in row)


def center(q):
    # m+3m=0 on E[4].
    m = total(q[0])
    assert all(total(row) == m for row in q)
    return tuple(translate(row, m) for row in q)


def canonical(q, extra=None):
    """Odd alternating coordinates. The optional fourth-fibre point moves too."""
    m = total(q[0])
    q = center(q)
    assert len(set(q)) == len(q)
    rev = tuple(ordered(neg(x) for x in row) for row in q)
    a, b = ordered(q), ordered(rev)
    if extra is not None:
        z = add(extra, m)
        a, b = (a, z), (b, neg(z))
    s, t = sign(q), -sign(rev)
    if a == b and s != t:
        return a, 0
    return (a, s) if a <= b else (b, t)


def disjoint(rows):
    return all(set(a).isdisjoint(b) for a, b in combinations(rows, 2))


def norm(z):
    return z[0]**2+z[1]**2


def multiply(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def minus(x, y):
    return x[0]-y[0], x[1]-y[1]


def determinant(a, b, c):
    z = Poly(), Poly()
    for i in range(3):
        minor = minus(multiply(b[i-1], c[i-2]), multiply(b[i-2], c[i-1]))
        z = minus(z, multiply(a[i], minor))
    return z


def remove_factors(f, boundary):
    """Remove all factors supported on the specified excluded divisor."""
    if f:
        while (g := f.gcd(boundary)).degree() > 0:
            f = f//g
    return f


def lines():
    """Polynomial line coordinates in Z[i][t], given as real and imaginary parts."""
    field = QQ_I.frac_field(symbols("t"))
    t, = field.gens
    a, b = 2*t/(1+t*t), (1-t*t)/(1+t*t)
    lam = a*a
    P, Q = (a, field(I)*a*(a-1)), (1+b, b*(1+b))
    u = Poly([0, 1])
    excluded = u*(u**4-1)

    def gauss(f):
        re, im = Poly(), Poly()
        for (j,), v in f.to_dict().items():
            assert v.x.denominator == v.y.denominator == 1
            re[j], im[j] = int(v.x), int(v.y)
        return re, im

    def chord(xy, zw):
        x, y = xy
        z, w = zw
        if x == z:
            assert y == w and y
            return (3*x*x-2*(1+lam)*x+lam)/(2*y)
        return (w-y)/(z-x)

    def plus(A, B):
        if not A or not B:
            return B or A
        x, y = A
        z, w = B
        if x == z and y == -w:
            return None
        slope = chord(A, B)
        r = slope*slope+1+lam-x-z
        return r, slope*(x-r)-y

    def cyclic(A):
        return None, A, plus(A, A), (A[0], -A[1])

    assert plus(P, P) == (field(0), field(0)) and plus(Q, Q) == (field(1), field(0))
    pts = [plus(x, y) for x in cyclic(P) for y in cyclic(Q)]
    assert len(set(pts)) == 16

    def clear(row):
        d = field(1).numer
        for value in row:
            d *= value.denom
        assert remove_factors(norm(gauss(d)), excluded).degree() == 0
        v = [x.numer*(d//x.denom) for x in row]
        g = v[0].gcd(v[1]).gcd(v[2])
        return tuple(gauss(x//g) for x in v)

    out = {}
    for q in combinations_with_replacement(POINTS, 3):
        if total(q):
            continue
        x, y, z = q
        if x == 0:
            row = (field(0), field(0), field(1)) if y == 0 else (field(1), field(0), -pts[y][0])
        else:
            r, s = pts[x]
            slope = chord(pts[x], pts[y])
            row = (slope, field(-1), s-r*slope)
        out[q] = clear(row)
    assert len(out) == 51
    return out


def classify():
    """Exclude every other j by exact univariate gcds. No finite-field sampling."""
    u = Poly([0, 1])
    excluded = u*(u**4-1)
    a, b = 4*u*u, (1+u*u)**2
    num, den = 256*(a*a-a*b+b*b)**3, (a*b*(b-a))**2
    allowed = num*(num-1728*den)*(625*num-237276*den)
    L = lines()
    determinants = {}
    through = defaultdict(list)
    for q in combinations(L, 3):
        if not disjoint(q):
            continue
        d = determinant(*(L[x] for x in q))
        determinants[q] = d
        f = remove_factors(norm(d), excluded)
        for i in range(3):
            through[omit(q, i)].append((q[i], f, d))
    assert len(determinants) == 4064
    tested = 0
    for pair, possible in through.items():
        for (x, f, (r, s)), (y, g, (v, w)) in combinations(possible, 2):
            if pair[1] >= x or set(x).intersection(y):
                continue
            assert pair[0] < pair[1] < x < y
            common = f.gcd(g)
            if common.degree() != 0:
                common = common.gcd(r*w-s*v)
                assert remove_factors(common, allowed).degree() == 0
            tested += 1
    assert tested == sum(disjoint(q) for q in combinations(L, 4)) == 7816
    print("line triples", len(determinants), "disjoint quartets", tested)

    # In the first two specializations i = h/d. For the real quadratic
    # specialization the real and imaginary parts must vanish separately.
    cases = [
        ("0", num, u**4-2*u**3+2*u**2+2*u+1, u*u-u, u+1),
        ("237276/625", 625*num-237276*den, u*u-2*u+2, u-1, Poly([1])),
        ("1728", num-1728*den, u*u+2*u-1, None, None),
    ]
    for j, target, g, h, d in cases:
        assert g.factor()[1] == [(g, 1)] and not target % g and den.gcd(g).degree() == 0
        if d is not None:
            assert d.gcd(g).degree() == 0 and not (h*h+d*d) % g
        triples = set()
        for q, (r, s) in determinants.items():
            zero = not (r*d+s*h) % g if d is not None else not (r % g or s % g)
            if zero:
                triples.add(q)
        by_pair = defaultdict(set)
        for q in triples:
            for pair in combinations(q, 2):
                by_pair[pair].update(q)
        pencils = ordered({ordered(group) for group in by_pair.values()})
        assert all(disjoint(q) for q in pencils)
        assert triples == {q for p in pencils for q in combinations(p, 3)}
        counts = Counter(map(len, pencils))
        assert counts == {"0": {3: 102, 6: 1}, "237276/625": {3: 67, 4: 7},
                          "1728": {3: 72, 4: 4}}[j]
        print(j, "pencils by size", sorted(counts.items()))
        yield j, pencils


def matrix(columns, keys):
    result = fmpz_mat(len(keys), len(columns))
    rows = {r: i for i, r in enumerate(keys)}
    for j, v in enumerate(columns):
        for r, value in v.items():
            if value:
                result[rows[r], j] = value
    return result


def keys(columns):
    return ordered({r for v in columns for r, value in v.items() if value})


def stack(A, B):
    assert A.ncols() == B.ncols()
    return fmpz_mat(A.tolist()+B.tolist())


def pairs(q, marks):
    return tuple(omit(row, row.index(x)) for row, x in zip(q, marks, strict=True))


def complete(X, m):
    return tuple(ordered(pair+(add(m, neg(total(pair))),)) for pair in X)


def deletion(q, value, out):
    for i in range(len(q)):
        r, s = canonical(omit(q, i))
        out[r] += s*value*(-1)**i


def equations(triples):
    """J from the original two equations, with no chosen switch lift."""
    basis = ordered({r for q in triples for r, s in [canonical(q)] if s})
    D, T = [], []
    for q in basis:
        col = Counter()
        deletion(q, 1, col)
        D.append(col)
        col = Counter()
        for v in product(*q):
            # Count repeated points with their multiplicity.
            switched = center(complete(pairs(q, v), neg(total(v))))
            assert ordered(switched) in triples
            r, s = canonical(switched)
            col[r] += s
        T.append(col)
    op = matrix(T, basis)
    unit = fmpz_mat(len(basis), len(basis))
    for j in range(len(basis)):
        unit[j, j] = 1
    P = op**2-9*unit
    assert (op-27*unit)*P == fmpz_mat(len(basis), len(basis))
    return basis, stack(matrix(D, keys(D)), P)


def quartic(triples, q, v):
    """Return all triple rows of one oriented pentad, separating the outside rows."""
    assert ordered(q) == q and disjoint(q) and all(total(f) == 0 for f in q)
    assert len(q) == 4 and len(set(v)) == 4
    X = pairs(q, v)
    M = neg(total(v))
    assert all(neg(r) != M for r in v)
    side, fifth = [], None
    for i, r in enumerate(v):
        m = add(M, r)
        tri = complete(omit(X, i), m)
        pencil = triples[ordered(center(tri))]
        # The fourth fibre at r in this new pencil must be distinct.
        assert all(r not in f for f in tri)
        side.append(tri)
        z = add(r, m)
        row = next((f for f in pencil if z in f), None)
        if row is not None:
            extra = translate(omit(row, row.index(z)), neg(m))
            assert total(extra) == M
            assert fifth is None or extra == fifth
            fifth = extra
    inside, outside = Counter(), Counter()
    deletion(q, 1, inside)
    for i, tri in enumerate(side):
        if fifth is not None:
            facet = tri+(ordered(fifth+(v[i],)),)
            assert disjoint(facet)
            assert all(ordered(t) in triples for t in combinations(center(facet), 3))
            deletion(facet, (-1)**i, inside)
        else:
            # One entirely supported triple. The remaining three are keyed
            # by the other two complete rows and the point on the outside fibre.
            key, s = canonical(tri)
            inside[key] += s*(-1)**(i+3)
            for k in range(3):
                key, s = canonical(omit(tri, k), v[i])
                outside[key] += s*(-1)**(i+k)
    return inside, outside, fifth is not None


def columns(triples, pencils):
    quads = ordered({q for p in pencils for q in combinations(p, 4)})
    for q in quads:
        for v in product(*(ordered(set(row)) for row in q)):
            if any(neg(r) == neg(total(v)) for r in v):
                continue
            yield q, v, quartic(triples, q, v)


def reduce_case(j, pencils):
    triples = {q: p for p in pencils for q in combinations(p, 3)}
    basis, J = equations(triples)
    data = list(columns(triples, pencils))
    top = matrix([entry[0] for _, _, entry in data], basis)
    ext = [entry[1] for _, _, entry in data]
    outside = matrix(ext, keys(ext))
    inside = [entry[0] for _, _, entry in data if entry[2]]
    internal_rank = matrix(inside, basis).rank()
    full_rank, outside_rank = stack(top, outside).rank(), outside.rank()
    dim = len(basis) - J.rank()
    assert full_rank-outside_rank == dim
    expected = {"0": (66, 2, 453, 0, 0, 150, 148),
                "237276/625": (52, 2, 214, 10, 1, 82, 80),
                "1728": (48, 0, 156, 0, 0, 74, 74)}
    assert (len(basis), dim, len(data), len(inside), internal_rank,
            full_rank, outside_rank) == expected[j]
    print(j, "triples", len(basis), "J", J.nrows(), J.rank(), "K", dim,
          "columns", len(data), "internal", len(inside), internal_rank,
          "outside rows", outside.nrows(), "ranks", full_rank, outside_rank)
    # Choose short actual lifts among an exact integer basis over Q.
    N, count = outside.nullspace()
    assert count == len(data)-outside_rank
    choices = []
    for k in range(count):
        v = tuple((i, int(N[i, k])) for i in range(len(data)) if N[i, k])
        choices.append((len(v), v))
    selected, lifts = [], []
    for _, v in sorted(choices):
        if len(selected) == dim:
            break
        col, extcol = Counter(), Counter()
        for i, weight in v:
            a, b, _ = data[i][2]
            for key, value in a.items():
                col[key] += weight*value
            for key, value in b.items():
                extcol[key] += weight*value
        assert not any(extcol.values())
        if not any(col.values()):
            continue
        if matrix(selected+[col], basis).rank() > len(selected):
            selected.append(col)
            lifts.append([[weight, data[i][0], data[i][1]] for i, weight in v])
    assert len(selected) == dim
    assert [len(v) for v in lifts] == {"0": [3, 3], "237276/625": [1, 3], "1728": []}[j]
    S = matrix(selected, basis)
    assert (J*S).is_zero() and S.rank() == dim
    return J, S, dict(j=j, basis=basis, lifts=lifts)


def diagonal(blocks):
    rows = sum(a.nrows() for a in blocks)
    cols = sum(a.ncols() for a in blocks)
    out = fmpz_mat(rows, cols)
    i = j = 0
    for a in blocks:
        for x in range(a.nrows()):
            for y in range(a.ncols()):
                out[i+x, j+y] = a[x, y]
        i += a.nrows()
        j += a.ncols()
    return out


def replay(pencils_by_j, labels, S):
    """Expand the listed lifts afresh. Refuse any discrepancy, including outside rows."""
    cursor = offset = 0
    for case, (j, pencils) in zip(labels, pencils_by_j, strict=True):
        assert case["j"] == j
        triples = {q: p for p in pencils for q in combinations(p, 3)}
        basis = ordered({r for q in triples for r, s in [canonical(q)] if s})
        assert json.loads(json.dumps(basis)) == case["basis"]
        for lift in case["lifts"]:
            inner, outer = Counter(), Counter()
            for weight, q, v in lift:
                assert type(weight) is int and weight
                q = tuple(map(tuple, q))
                assert any(set(q).issubset(p) for p in pencils)
                a, b, _ = quartic(triples, q, tuple(v))
                for vec, entries in ((inner, a), (outer, b)):
                    for key, value in entries.items():
                        vec[key] += value*weight
            assert not any(outer.values()), "uncancelled outside triple"
            assert all(key in basis for key, value in inner.items() if value)
            col = [0]*S.nrows()
            for i, key in enumerate(basis):
                col[offset+i] = inner[key]
            assert all(S[k, cursor] == val for k, val in enumerate(col)), "incorrect lift"
            cursor += 1
        offset += len(basis)
    assert (offset, cursor) == (S.nrows(), S.ncols())


def run(folder=None, engine=False):
    if folder is not None and folder.exists():
        raise FileExistsError(folder)
    cases = list(classify())
    results = [reduce_case(j, pencils) for j, pencils in cases]
    J = diagonal([a for a, _, _ in results])
    S = diagonal([b for _, b, _ in results])
    labels = json.dumps([d for _, _, d in results], separators=(",", ":"))+"\n"
    assert (J.nrows(), J.ncols(), S.nrows(), S.ncols()) == (579, 166, 166, 4)
    assert (J*S).is_zero()
    ranks = J.rank(), S.rank(), J.ncols()-J.rank()-S.rank()
    assert ranks == (162, 4, 0)
    replay(cases, json.loads(labels), S)
    a, b = J.tolist(), S.tolist()
    if folder is None:
        assert (STORED/"lifts.json").read_text() == labels
        for name, data in [("J", a), ("S", b)]:
            expected = encabulator.sparse(data, len(data[0]))[0]+b"\n"
            assert (STORED/(name+".json")).read_bytes() == expected
        if engine:
            certify(a, b, ranks, None)
    else:
        folder.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=folder.parent) as tmp:
            dest = Path(tmp)/"run"
            certify(a, b, ranks, dest)
            (dest/"lifts.json").write_text(labels)
            folder.mkdir(exist_ok=False)
            for path in dest.iterdir():
                path.rename(folder/path.name)
    print("quartic-four: ranks", *ranks[:2], "gap", ranks[2])
    return cases, S, json.loads(labels)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", type=Path)
    parser.add_argument("--engine", action="store_true")
    args = parser.parse_args()
    run(args.generate, args.engine)
