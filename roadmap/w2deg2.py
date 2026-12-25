"""Rung W2 at t-degree <= 2: four families of five-term moves, checked exhaustively over F_p.

The proof in roadmap/W2.md ("Degree two") uses only four parametric families of five-term relations,
all of whose arguments have t-degree <= 2:

  F0  degree-1 tetrahedra: the five-term relation for (t, a, b, c, d), a..d in P^1(k);
  F1  pencil tetrahedra:   the same relation pulled back along a degree-2 map t -> L, for each line L
                           of the plane P(k[t]_{<=2}) of quadratic forms and four points of L;
  F2  split reduction:     Abel's relation with x = r(t; z1, w1, u), y = r(t; z2, w2, u), so xy is any
                           degree-2 function whose zeros, poles and ones are rational;
  F3  mixed relation:      Abel's relation with x = P / (l_a l_b), y = l_a / l_d, P irreducible, l_c = t - c.

plus the constant symbols V0.  This script checks, over F_p, the claim the proof makes: the span of
F0-F3 and V0 is the whole kernel of J2 on the symbols of t-degree <= 2.  Every column is checked to
vanish under J2 exactly.  Ranks are computed modulo a large prime l; since J S = 0 over Z,
gap_Q <= dim ker_l J - rank_l S, so a zero printed here is a proof that gap_Q = 0.  With --certify the
J and S matrices go to `encabulator-linear gap`, which certifies the gap over Q.

    .venv/bin/python -B roadmap/w2deg2.py field P [--all] [--certify DIR]

--all also adds every five-term instance [f] - [g] + [g/f] - [(1 - 1/f)/(1 - 1/g)] + [(1 - f)/(1 - g)]
among the symbols (practical for P <= 5), for comparison.
"""
import argparse
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import sys

from flint import nmod_poly, nmod_mat

HERE = Path(__file__).resolve().parent
ELL = 2147483629          # a prime below 2^31, for the modular ranks


class Field:
    def __init__(self, p):
        self.p = p
        self.t = nmod_poly([0, 1], p)
        self.one = nmod_poly([1], p)
        self.zero = nmod_poly([], p)

    def c(self, a):
        return nmod_poly([a % self.p], self.p)

    def lin(self, a):
        """l_a = t - a, and l_infinity = 1."""
        return self.one if a is None else self.t - self.c(a)

    # rational functions are normalized pairs (num, den): coprime, den monic
    def norm(self, n, d):
        assert d != 0
        if n == 0:
            return None
        g = n.gcd(d)
        n, d = n // g, d // g
        lc = int(d.coeffs()[-1])
        inv = pow(lc, -1, self.p)
        return (n * self.c(inv), d * self.c(inv))

    def key(self, f):
        n, d = f
        return (tuple(int(c) for c in n.coeffs()), tuple(int(c) for c in d.coeffs()))

    def mul(self, f, g):
        return self.norm(f[0] * g[0], f[1] * g[1])

    def div(self, f, g):
        return self.norm(f[0] * g[1], f[1] * g[0])

    def inv(self, f):
        return self.norm(f[1], f[0])

    def turn(self, f):
        return self.norm(f[1] - f[0], f[1])

    def degree(self, f):
        return max(f[0].degree(), f[1].degree())

    def special(self, f):
        """True for 0, 1, infinity (f is None for 0)."""
        return f is None or (f[0].degree() <= 0 and f[1].degree() <= 0 and int(f[0].coeffs()[0]) == 1)

    def cross(self, x1, x2, x3, x4):
        """(x1 - x3)(x2 - x4) / ((x1 - x4)(x2 - x3)); a point is an int, None (infinity) or 't'."""
        def diff(u, v):
            if u is None or v is None:
                return self.one
            U = self.t if u == 't' else self.c(u)
            V = self.t if v == 't' else self.c(v)
            return U - V
        num = diff(x1, x3) * diff(x2, x4)
        den = diff(x1, x4) * diff(x2, x3)
        if num == 0 or den == 0:
            return None
        return self.norm(num, den)

    def orbit(self, f):
        """The six two-term images of f with signs: [g] = sign * [f]."""
        i, tr = self.inv, self.turn
        return [(f, 1), (i(f), -1), (tr(f), -1), (i(tr(f)), 1), (tr(i(f)), 1), (i(tr(i(f))), -1)]

    def canon(self, f):
        best = min(self.orbit(f), key=lambda gs: self.key(gs[0]))
        return self.key(best[0]), best[1]

    def divisor(self, poly):
        out = Counter()
        if poly.degree() <= 0:
            return out
        for fac, e in poly.factor()[1]:
            out[tuple(int(c) for c in fac.coeffs())] += e
        return out

    def J2(self, f):
        """J2[f] = Df ^ D(1 - f), on monic irreducible factors (constants dropped)."""
        Df = self.divisor(f[0])
        Df.subtract(self.divisor(f[1]))
        g = self.turn(f)
        Dg = self.divisor(g[0])
        Dg.subtract(self.divisor(g[1]))
        out = Counter()
        for a, m in Df.items():
            for b, n in Dg.items():
                if a == b or not m or not n:
                    continue
                if a < b:
                    out[a, b] += m * n
                else:
                    out[b, a] -= m * n
        return {k: v for k, v in out.items() if v}


def symbols(F):
    """All orbits of nonconstant functions of t-degree <= 2, and the constant orbits."""
    p = F.p
    seen = {}
    polys = [nmod_poly(list(c), p) for k in range(3) for c in product(range(p), repeat=k + 1) if c[-1]]
    monic = [q for q in polys if int(q.coeffs()[-1]) == 1]
    for n in polys:
        for d in monic:
            if n.gcd(d) != F.one:
                continue
            f = F.norm(n, d)
            if F.special(f):
                continue
            k, s = F.canon(f)
            if k not in seen:
                seen[k] = f if s == 1 else None
    rep = {}
    for k in seen:
        n = nmod_poly(list(k[0]), p)
        d = nmod_poly(list(k[1]), p)
        rep[k] = (n, d)
    names = sorted(rep)
    return names, rep


class Column:
    def __init__(self, F, index):
        self.F, self.index = F, index

    def make(self, terms):
        """terms: list of (sign, function).  Returns a sparse column, or None if some argument is
        outside the list (degree > 2).  Arguments equal to 0, 1 or infinity are dropped; that is
        where a degenerate instance loses terms, so such instances are rejected."""
        col = Counter()
        for s, f in terms:
            if f is None or self.F.special(f):
                return None
            if self.F.degree(f) > 2:
                return None
            k, sg = self.F.canon(f)
            col[self.index[k]] += s * sg
        return {i: n for i, n in col.items() if n}


def abel(F, x, y):
    """[x] + [y] + [1 - xy] + [(1 - x)/(1 - xy)] + [(1 - y)/(1 - xy)]."""
    xy = F.mul(x, y)
    if xy is None or F.special(xy):
        return None
    a, b = F.turn(x), F.turn(y)
    c = F.turn(xy)
    if None in (a, b, c):
        return None
    return [(1, x), (1, y), (1, c), (1, F.div(a, c)), (1, F.div(b, c))]


def points(F):
    return list(range(F.p)) + [None]


def family0(F):
    """Degree-1 tetrahedra: sum_i (-1)^i [cross(x_0..^x_i..x_4)] with x_0 = t."""
    for quad in combinations(points(F), 4):
        xs = ['t', *quad]
        yield [((-1) ** i, F.cross(*[xs[j] for j in range(5) if j != i])) for i in range(5)]


def lines(F):
    """Each line of P(k[t]_{<=2}) once, as a pair of basis vectors (a0, a1, a2)."""
    p = F.p
    pts = [v for v in product(range(p), repeat=3) if any(v)]
    pts = [v for v in pts if v[[i for i in range(3) if v[i]][0]] == 1]     # first nonzero = 1
    seen, out = set(), []
    for u, v in combinations(pts, 2):
        span = set()
        for lam, mu in product(range(p), repeat=2):
            if lam or mu:
                w = tuple((lam * u[i] + mu * v[i]) % p for i in range(3))
                j = [i for i in range(3) if w[i]][0]
                inv = pow(w[j], -1, p)
                span.add(tuple(c * inv % p for c in w))
        key = frozenset(span)
        if key not in seen:
            seen.add(key)
            out.append((u, v))
    return out


def family1(F):
    """Pencil tetrahedra.  On the line spanned by A, B a point is [z : 1] -> z A + B (z = None: A);
    t is sent to the point vanishing at t, z(t) = -B(t)/A(t).  Pull back family0 along z."""
    p = F.p
    for u, v in lines(F):
        A = nmod_poly(list(u), p)
        B = nmod_poly(list(v), p)
        if A.gcd(B).degree() > 0:          # a tangent line: its relations are family0
            continue
        z = F.norm(-B, A)

        def pull(x1, x2, x3, x4):
            # cross ratio with the entry 't' replaced by the function z(t)
            def lift(a):
                return z if a == 't' else (None if a is None else F.norm(F.c(a), F.one))

            def diff(a, b):
                if a is None or b is None:
                    return (F.one, F.one)
                fa, fb = lift(a), lift(b)
                fa = fa if fa is not None else (F.zero, F.one)
                fb = fb if fb is not None else (F.zero, F.one)
                return (fa[0] * fb[1] - fb[0] * fa[1], fa[1] * fb[1])
            n1, d1 = diff(x1, x3)
            n2, d2 = diff(x2, x4)
            n3, d3 = diff(x1, x4)
            n4, d4 = diff(x2, x3)
            num, den = n1 * n2 * d3 * d4, d1 * d2 * n3 * n4
            if num == 0 or den == 0:
                return None
            return F.norm(num, den)
        for quad in combinations(points(F), 4):
            xs = ['t', *quad]
            yield [((-1) ** i, pull(*[xs[j] for j in range(5) if j != i])) for i in range(5)]


def family2(F):
    """Split reduction: x = r(t; z1, w1, u), y = r(t; z2, w2, u)."""
    P1 = points(F)
    for z1, z2, w1, w2, u in product(P1, repeat=5):
        if len({z1, w1, u}) < 3 or len({z2, w2, u}) < 3 or {z1, z2} & {w1, w2}:
            continue
        x = F.cross('t', u, z1, w1)
        y = F.cross('t', u, z2, w2)
        terms = abel(F, x, y)
        if terms:
            yield terms


def irreducible_quadratics(F):
    p = F.p
    for b, c in product(range(p), repeat=2):
        if all((r * r + b * r + c) % p for r in range(p)):
            yield nmod_poly([c, b, 1], p)


def family3(F):
    """Mixed relation: x = P/(l_a l_b), y = l_a/l_d."""
    p = F.p
    for P in irreducible_quadratics(F):
        for a, b, d in product(range(p), repeat=3):
            if a == d:
                continue
            x = F.norm(P, F.lin(a) * F.lin(b))
            y = F.norm(F.lin(a), F.lin(d))
            terms = abel(F, x, y)
            if terms:
                yield terms


def every_five(F, funcs):
    """Every instance [f] - [g] + [g/f] - [(1 - 1/f)/(1 - 1/g)] + [(1 - f)/(1 - g)] among funcs."""
    for f in funcs:
        for g in funcs:
            if F.key(f) == F.key(g):
                continue
            a = F.div(g, f)
            om = lambda s: F.turn(F.inv(s))
            b = F.div(om(f), om(g))
            c = F.div(F.turn(f), F.turn(g))
            yield [(1, f), (-1, g), (1, a), (-1, b), (1, c)]


def rank_mod(rows_iter, ncols, chunk=1500):
    """Rank over F_ELL of the given sparse rows (dicts), by chunked row reduction."""
    basis = []
    buf = []

    def flush():
        nonlocal basis, buf
        if not buf:
            return
        M = nmod_mat(len(basis) + len(buf), ncols, ELL)
        for r, row in enumerate(basis + buf):
            for j, v in (row.items() if isinstance(row, dict) else enumerate(row)):
                if v:
                    M[r, j] = v % ELL
        R, rk = M.rref()
        basis = [[int(R[r, j]) for j in range(ncols)] for r in range(rk)]
        buf = []
    for row in rows_iter:
        buf.append(row)
        if len(buf) >= chunk:
            flush()
    flush()
    return len(basis)


def field(p, every=False, certify=None):
    F = Field(p)
    names, rep = symbols(F)
    index = {k: i for i, k in enumerate(names)}
    N = len(names)
    const = [i for i, k in enumerate(names) if len(k[0]) <= 1 and len(k[1]) <= 1]
    J = [F.J2(rep[k]) for k in names]
    rowkeys = sorted(set().union(*J))
    rindex = {r: i for i, r in enumerate(rowkeys)}
    Jrows = [dict() for _ in rowkeys]
    for j, col in enumerate(J):
        for r, v in col.items():
            Jrows[rindex[r]][j] = v
    rJ = rank_mod(Jrows, N)
    kernel = N - rJ

    mk = Column(F, index)
    fams = {"F0": family0(F), "F1": family1(F), "F2": family2(F), "F3": family3(F)}
    cols, report = {}, {}
    for name, gen in fams.items():
        made = rejected = 0
        for terms in gen:
            col = mk.make(terms)
            if col is None:
                rejected += 1
                continue
            acc = Counter()
            for i, n in col.items():
                for r, v in J[i].items():
                    acc[r] += n * v
            assert not +acc and not -acc, (name, "J2 does not vanish", terms)
            if col:
                cols.setdefault(tuple(sorted(col.items())), name)
                made += 1
        report[name] = dict(instances=made, rejected=rejected)
    for name in fams:
        report[name]["distinct_columns"] = sum(1 for v in cols.values() if v == name)
    S = [dict(c) for c in cols] + [{i: 1} for i in const]
    rS = rank_mod(S, N)
    out = dict(field=f"F_{p}", symbols=N, constants=len(const), primes=len({a for r in rowkeys for a in r}),
               rank_J2=rJ, kernel=kernel, families=report, rank_S=rS, gap_bound=kernel - rS)
    # how much each family is needed: drop one family at a time
    drops = {}
    for name in fams:
        Sd = [dict(c) for c, fam in cols.items() if fam != name] + [{i: 1} for i in const]
        drops[name] = kernel - rank_mod(Sd, N)
    out["gap_without"] = drops
    if every:
        funcs = []
        for k in names:
            for g, _ in F.orbit(rep[k]):
                funcs.append(g)
        funcs = list({F.key(g): g for g in funcs}.values())
        extra = {}
        n_all = 0
        for terms in every_five(F, funcs):
            col = mk.make(terms)
            if col:
                n_all += 1
                extra.setdefault(tuple(sorted(col.items())), 1)
        Sall = [dict(c) for c in extra] + [{i: 1} for i in const]
        out["all_five_term"] = dict(instances=n_all, distinct_columns=len(extra),
                                    gap_bound=kernel - rank_mod(Sall, N))
    if certify:
        sys.path.insert(0, str(HERE))
        import encabulator
        folder = Path(certify)
        folder.mkdir(parents=True, exist_ok=True)
        Jd = [[row.get(j, 0) for j in range(N)] for row in Jrows]
        Sd = [[c.get(i, 0) for c in S] for i in range(N)]
        reply = encabulator.gap(Jd, Sd, N, folder=folder, out=folder / "gap.json")
        out["engine"] = {k: v for k, v in reply.items()
                         if k in ("gap", "rank_J", "rank_S", "kernel_dimension", "checked")}
        (folder / "symbols.json").write_text(json.dumps([list(map(list, k)) for k in names]))
    return out


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("field")
    f.add_argument("p", type=int)
    f.add_argument("--all", action="store_true")
    f.add_argument("--certify", metavar="DIR")
    a = ap.parse_args()
    if a.cmd == "field":
        assert a.p % 2, "the proof needs characteristic != 2"
        print(json.dumps(field(a.p, every=a.all, certify=a.certify)), flush=True)


if __name__ == "__main__":
    main()
