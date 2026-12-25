"""Weight 3 at t-degree <= 2 over Q: does the one-variable family E(a, u, w) close the kernel?

The family (found over F_p by roadmap/w3deg2.py) is Goncharov's 22-term relation R(a, b, c) of KRS (41)
with a constant, b = g(t) a Mobius function of t, and c = u + w/b.  All 22 arguments then have
t-degree <= 2, and exactly one quadratic appears, Q = u b^2 + (w - u + 1) b - w (times the
denominator of g).  Over F_3 and F_5 the three-term relations and this family span ker J on all
symbols of t-degree <= 2.

Over Q the symbol set is infinite.  This script takes the arguments of all instances with a, u, w in a
finite set of rationals and g in a finite set of Mobius maps, closes the set under the three-term
relation, and reports dim ker J on that finite set S and the rank of the three-term and E columns.
A gap here may be a truncation effect, so the report also lists, for each gap vector, how many
irreducible quadratic primes it involves.

    .venv/bin/python -B roadmap/w3deg2_q.py BOX [MOBIUS]
"""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
import sys
import time

from flint import fmpq_poly, fmpq, nmod_mat

ELL = 2147483629


class QF:
    def __init__(self):
        self.t = fmpq_poly([0, 1])
        self.one = fmpq_poly([1])
        self.cache = {}

    def c(self, a):
        return fmpq_poly([fmpq(a.numerator, a.denominator) if isinstance(a, Fraction) else a])

    def norm(self, n, d):
        if n == 0:
            return None
        g = n.gcd(d)
        n, d = n / g, d / g
        n, d = fmpq_poly(n), fmpq_poly(d)
        lc = d.coeffs()[-1]
        return (n / lc, d / lc)

    def key(self, f):
        return (tuple(str(c) for c in f[0].coeffs()), tuple(str(c) for c in f[1].coeffs()))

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

    def is_const(self, f):
        return f[0].degree() <= 0 and f[1].degree() <= 0

    def ikey(self, f):
        return min(self.key(f), self.key(self.inv(f)))

    def D(self, f):
        out = Counter()
        for poly, s in ((f[0], 1), (f[1], -1)):
            if poly.degree() <= 0:
                continue
            k = self.key((poly, self.one))
            if k not in self.cache:
                self.cache[k] = []
                for q, e in poly.factor()[1]:
                    q = q / q.coeffs()[-1]
                    self.cache[k].append((tuple(str(c) for c in q.coeffs()), e))
            for q, e in self.cache[k]:
                out[q] += s * e
        return Counter({q: e for q, e in out.items() if e})

    def J(self, f):
        Df, Dg = self.D(f), self.D(self.turn(f))
        out = Counter()
        for a, m in Df.items():
            for b, n in Dg.items():
                if a == b:
                    continue
                lo, hi, s = (a, b, 1) if a < b else (b, a, -1)
                for c, r in Df.items():
                    out[lo, hi, c] += s * m * n * r
        return {k: v for k, v in out.items() if v}


def other(F, x, y):
    return F.norm(x[1] * y[1] + (x[0] - x[1]) * y[0], x[1] * y[1])


def rel22(F, a, b, c):
    v = [a, b, c]
    u = [other(F, v[i - 1], v[i]) for i in range(3)]
    if any(x is None for x in u):
        return None
    minus = F.norm(F.c(-1), F.one)
    out = []
    for i in range(3):
        A, B, C = v[i], v[(i + 1) % 3], v[i - 1]
        U, Wv = u[i], u[i - 1]
        Ui, Bi, Ci, Ai = F.inv(U), F.inv(B), F.inv(C), F.inv(A)
        out += [(1, U), (1, F.mul(F.mul(U, Ci), Ai)), (1, F.mul(F.mul(Wv, Ui), Bi)), (-1, F.mul(U, Ci)),
                (1, F.mul(F.mul(F.mul(minus, Wv), A), Ui)), (-1, F.mul(F.mul(F.mul(Wv, Ui), Bi), Ci)), (1, A)]
    out.append((1, F.mul(F.mul(F.mul(minus, a), b), c)))
    return out


def rank_mod(rows, ncols, chunk=800):
    basis, buf = [], []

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
        basis = [{j: int(R[r, j]) for j in range(ncols) if int(R[r, j])} for r in range(rk)]
        buf = []
    for row in rows:
        buf.append(row)
        if len(buf) >= chunk:
            flush()
    flush()
    return len(basis)


def run(box, mob):
    t0 = time.time()
    F = QF()
    vals = sorted({Fraction(n, d) for n in range(-box, box + 1) for d in range(1, box + 1)} - {0})
    avals = [x for x in vals if x not in (1, -1)]
    coeffs = range(-mob, mob + 1)
    mobius = []
    for al, be, ga, de in product(coeffs, repeat=4):
        if al * de - be * ga and (al, be, ga, de) > (0, 0, 0, 0):
            g = F.norm(F.c(al) * F.t + F.c(be), F.c(ga) * F.t + F.c(de))
            if g is not None and F.degree(g) == 1:
                mobius.append(g)
    mobius.append(F.norm(F.t, F.one))
    mobius = list({F.key(g): g for g in mobius}.values())
    instances = []
    syms = {}
    for a, u, w in product(avals, vals, vals):
        A = F.norm(F.c(a), F.one)
        for b in mobius:
            c = F.norm(F.c(u) * b[0] + F.c(w) * b[1], b[0])          # c = u + w/b
            if c is None or F.is_const(c):
                continue
            terms = rel22(F, A, b, c)
            if terms is None:
                continue
            ok = True
            col = Counter()
            for s, f in terms:
                if f is None:
                    ok = False
                    break
                if F.is_const(f):
                    continue
                assert F.degree(f) <= 2
                k = F.ikey(f)
                syms.setdefault(k, f)
                col[k] += s
            if ok:
                col = {k: n for k, n in col.items() if n}
                if col:
                    instances.append(col)
    # close under the three-term orbit
    for k, f in list(syms.items()):
        for g in (F.turn(f), F.turn(F.inv(f))):
            syms.setdefault(F.ikey(g), g)
    names = sorted(syms)
    index = {k: i for i, k in enumerate(names)}
    N = len(names)
    three = []
    for k in names:
        f = syms[k]
        c = Counter()
        for s, g in ((1, f), (1, F.turn(f)), (1, F.turn(F.inv(f)))):
            if not F.is_const(g):
                c[index[F.ikey(g)]] += s
        three.append({i: n for i, n in c.items() if n})
    cols = list({tuple(sorted((index[k], n) for k, n in c.items())): 1 for c in instances})
    Jrows = [F.J(syms[k]) for k in names]
    for c in cols:
        tot = Counter()
        for i, n in c:
            for kk, v in Jrows[i].items():
                tot[kk] += n * v
        assert not any(tot.values()), "a column is not closed"
    targets = sorted({k for r in Jrows for k in r})
    ti = {k: i for i, k in enumerate(targets)}
    rank_J = rank_mod(({ti[k]: v for k, v in r.items()} for r in Jrows), len(targets))
    r3 = rank_mod(iter(three), N)
    rall = rank_mod(iter(three + [dict(c) for c in cols]), N)
    quad = {q for k in names for q in F.D(syms[k]) if len(q) == 3}
    irr = sum(1 for q in quad)
    return {"box": box, "mobius": mob, "a_values": len(avals), "uw_values": len(vals), "maps": len(mobius),
            "instances": len(instances), "distinct_columns": len(cols), "symbols": N,
            "quadratic_primes": irr, "rank_J": rank_J, "kernel": N - rank_J, "rank_three_term": r3,
            "rank_all": rall, "gap": N - rank_J - rall, "seconds": round(time.time() - t0)}


if __name__ == "__main__":
    box = int(sys.argv[1])
    mob = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    print(json.dumps(run(box, mob)))
