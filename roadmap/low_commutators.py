"""Replay LOW-COMMUTATORS on ordered pairs and signed finite grids.

    python3 -IB roadmap/low_commutators.py --engine ../Riemann-Encabulator-2

Retain every outside face in the B9 test and split faces before gluing for
B10. The grids test the lattice argument, without an arithmetic realization.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_loops import rank
from stable_flags import apply, load_engine

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def mul(g, h):
    a, b, c, d = g
    x, y, z, w = h
    return (a*x+b*z, a*y+b*w, c*x+d*z, c*y+d*w)


def inv(g):
    a, b, c, d = g
    assert a*d-b*c == 1
    return (d, -b, -c, a)


def tr(g):
    return g[0]+g[3]


def word_test():
    values = []
    for t in map(Fraction, range(24)):
        g = (2, 0, 0, Fraction(1, 2))
        h = (2, 1, t, (1+t)/2)
        for i in range(7):
            a, b, d = tr(g), tr(h), tr(mul(g, h))
            f = a*a+b*b+d*d-a*b*d-4
            assert f == -9*t/4 and tr(mul(g, inv(h))) == a*b-d
            j = tuple(x-y for x, y in zip(mul(g, h), mul(h, g)))
            assert j[0]*j[3]-j[1]*j[2] == -f
            for v, r in ((g, j), (h, j), (mul(g, h), mul(g, j))):
                assert mul(r, v) == mul(inv(v), r)
            if not t:
                assert g[2] == h[2] == 0
            g, h = h, mul(g, h)
        values.append(d)
    degree = 0
    while len(set(values)) > 1:
        values = [b-a for a, b in zip(values, values[1:])]
        degree += 1
    assert len(values) >= 2 and values[0]
    return degree


class Grid:
    """Cells use a centre index plus the *upper* faces in inactive positions."""
    def __init__(self, moduli, steps):
        self.moduli = moduli
        self.steps = steps
        self.points = set(product(*map(range, moduli)))
        self.two = {z for z in self.points if self.neg(z) == z}
        self.neighbors = {z: {self.move(z, i, s) for i in range(3) for s in (-1, 1)}
                          for z in self.points}

    def neg(self, z):
        return tuple(-x % m for x, m in zip(z, self.moduli))

    def move(self, z, i, sign):
        return tuple((x+sign*d) % m for x, d, m in zip(z, self.steps[i], self.moduli))

    def orbit(self, z, mask):
        # Reflection about centre zero switches upper and lower in each frozen axis.
        t = self.neg(z)
        for i in range(3):
            if i not in mask:
                t = self.move(t, i, -1)
        sign = (-1)**(1+len(mask))
        if z == t and sign < 0:
            return None, 0
        return (min(z, t), mask), (1 if z <= t else sign)

    def boundary(self, cell):
        z, mask = cell
        out = Counter()
        for j, i in enumerate(mask):
            face = mask[:j]+mask[j+1:]
            for p, s in ((z, 1), (self.move(z, i, -1), -1)):
                key, coeff = self.orbit(p, face)
                if coeff:
                    out[key] += (-1)**j*s*coeff
        return {k: a for k, a in out.items() if a}

    def enlarged(self, start):
        if self.points == self.two:
            shifted = {min(start)}
            for i in range(3):
                shifted |= {self.move(z, i, 1) for z in shifted}
            assert shifted == self.points
            return shifted
        return start.union(*(self.neighbors[z] for z in start))

    def components(self):
        # Any two centres outside the enlargement must have the same coefficient.
        count = 0
        for bits in product(range(2), repeat=len(self.two)):
            start = {z for z, bit in zip(sorted(self.two), bits) if bit}
            if not start:
                continue
            count += 1
            rest = self.points-self.enlarged(start)
            if not rest:
                continue
            seen, todo = set(), [min(rest)]
            while todo:
                z = todo.pop()
                if z not in start and z not in seen:
                    seen.add(z)
                    todo.extend(self.neighbors[z] | {self.neg(z)})
            assert rest <= seen
        return count

    def coverage(self, start, engine):
        assert start <= self.two
        cols = {z: self.boundary((z, (0, 1, 2))) for z in self.enlarged(start)}
        rows = set().union(*cols.values())
        nxt = {f: self.boundary(f) for f in rows}
        assert all(not apply(nxt, col) for col in cols.values())
        inside = set().union(*(cols[z] for z in start))
        wanted = len(inside)-rank([nxt[f] for f in inside])
        defects = []
        for points in (start, set(cols)):
            vectors = [cols[z] for z in sorted(points)]
            outside = [{k: a for k, a in col.items() if k not in inside} for col in vectors]
            defects.append(wanted-rank(vectors)+rank(outside))
            if engine:
                info = engine.coverage(sorted(inside), vectors, nxt)
                assert (info["wanted"], info["missing"]) == (wanted, defects[-1])
        assert defects[-1] == 0
        if engine and self.points == self.two:
            # One missing cube has its entire signed boundary on the initial squares.
            origin = (0, 0, 0)
            target = cols[origin]
            assert target and set(target) <= inside and origin not in start
            assert rank([cols[z] for z in start] + [target]) == rank([cols[z] for z in start])+1
            split = {f: {(f, e): a for e, a in nxt[f].items()} for f in target}
            glue = {k: {k[1]: 1} for col in split.values() for k in col}
            assert engine.joint_cancellation(split, glue, target)["status"] == "joint_cancellation_only"
            wrong = dict(target)
            wrong[next(iter(target))] *= -1
            assert engine.joint_cancellation(split, glue, wrong)["status"] == "failed_cycle"
        return wanted, *defects


def check(engine=None):
    basis = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    binary = Grid((2, 2, 2), basis)
    # Quotient by two-torsion has order two, with one, two or three counted axes.
    order_two = [Grid((4, 2, 2), ((1, 0, 0), (b, 1, 0), (c, 0, 1)))
                 for b, c in ((0, 0), (1, 0), (1, 1))]
    cyclic = Grid((10,), ((1,), (-1,), (1,)))
    mixed = Grid((6, 8, 2), basis)
    count = sum(g.components() for g in [binary, *order_two, cyclic, mixed])
    return (word_test(), count, binary.coverage(set(basis), engine),
            order_two[-1].coverage(order_two[-1].two, engine),
            cyclic.coverage(cyclic.two, engine), mixed.coverage(mixed.two, engine))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"degree_graphs_coverage={check(tool)} B9_B10={bool(tool)}")
