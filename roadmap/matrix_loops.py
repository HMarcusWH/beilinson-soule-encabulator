"""Replay the elliptic matrix family and local obstruction tests.

    python3 -IB roadmap/matrix_loops.py --engine ../Riemann-Encabulator-2

Full column ranks after reduction certify the characteristic-zero jet tests.
The remaining matrices are rational. B4, B9 and B10 are optional rechecks.
"""
import argparse
from collections import Counter
from fractions import Fraction
import importlib.util
from itertools import product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stable_flags import apply, load_engine

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def modular_rank(rows, p):
    pivots = {}
    for b in rows:
        v = list(b)
        for i in range(len(v)):
            if not v[i] % p:
                continue
            if i not in pivots:
                inv = pow(v[i], -1, p)
                pivots[i] = [x*inv % p for x in v]
                break
            v = [(x-v[i]*y) % p for x, y in zip(v, pivots[i])]
    return len(pivots)


def jets(s, d, mid, n, p, root):
    # w = t / cube_root(-17). At u=2,1/2, w is a cube root of 1.
    # Up through index three only the linear correction to (1-rho*x^2)^(j/3)
    # occurs, since x = u + 1/u - 5/2 vanishes at both centres.
    basis = [(i, j) for j in range(3) for i in range(d+1)
             if 3*i-2*j >= n and 3*i+2*j <= 3*d+n]
    rho = pow(17*s*s, -1, p)
    rows = []
    for a in (2, pow(2, -1, p)):
        slope = (1-pow(a, -2, p)) % p
        square = [0, 0, slope*slope, 2*slope*pow(a, -3, p)]
        for k, v in enumerate((0, mid, d)):
            for r in range(v if a == 2 else d-v):
                def entry(i, j):
                    power = [comb(i, b)*pow(a, i-b, p) % p for b in range(r+1)]
                    correction = sum(power[b]*square[r-b] for b in range(r+1))
                    return ((power[r]-rho*j*pow(3, -1, p)*correction)*pow(root, k*j, p)) % p
                rows.append([entry(i, j) for i, j in basis])
    assert len(rows) == 3*d and basis
    return modular_rank(rows, p), len(basis)


def trace_tests():
    p, root = 1009, 374
    assert all(p % j for j in range(2, 32))
    assert (root**2+root+1) % p == 0
    count, largest = 0, 0
    for s, d, n in product((1, 2, 3), range(1, 5), (-1, 0, 1)):
        for mid in range(d+1):
            rank, size = jets(s, d, mid, n, p, root)
            assert rank == size, (s, d, mid, n, rank, size)
            count += 1
            largest = max(largest, size)
    return count, largest


def cells(d, width=3):
    # State 0,1,2 denotes a vertex, 3,4 an edge starting at 0,1.
    return sorted(t for t in product(range(5), repeat=width) if sum(a >= 3 for a in t) == d)


def boundary(t):
    col, sign = {}, 1
    for i, a in enumerate(t):
        if a >= 3:
            for j in (0, 1):
                col[t[:i]+(a-3+j,)+t[i+1:]] = (2*j-1)*sign
            sign *= -1
    return col


def signed_orbit(t, subgroup=None):
    # Translation by the all-ones vector, and inversion with label sign.
    mask = tuple(int(a >= 3) for a in t)
    low = tuple(a-3*b for a, b in zip(t, mask))
    rev = tuple(-x-b for x, b in zip(low, mask))
    def normalize(v):
        if subgroup is None:
            return tuple(x-min(v) for x in v)
        start = tuple(a-v[-1] for a in v[:-1])
        return min(tuple(a+b for a, b in zip(start, s)) for s in subgroup
                   if spread(tuple(a+b for a, b in zip(start, s))) <= 2)
    left, right = normalize(low), normalize(rev)
    s = (-1)**(1+sum(mask))
    if left == right and s == -1:
        return {}
    return {(mask, min(left, right)): 1 if left <= right else s}


def rank(cols):
    pivots = {}
    for c in cols:
        v = {i: Fraction(x) for i, x in c.items() if x}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = {j: x/v[i] for j, x in v.items()}
                break
            factor = v[i]
            for j, x in pivots[i].items():
                v[j] = v.get(j, 0)-factor*x
                if not v[j]:
                    del v[j]
    return len(pivots)


def combine(a, b, s):
    c = Counter(a)
    for k, x in b.items():
        c[k] += s*x
    return {k: x for k, x in c.items() if x}


def spread(t):
    return max(0, *t)-min(0, *t)


def subgroups(width):
    vectors = {t for t in product(range(-4, 5), repeat=width-1) if spread(t) <= 4}
    result = {frozenset({(0,)*(width-1)})}
    for v in vectors:
        line = {tuple(m*a for a in v) for m in range(-4, 5)}
        result.add(frozenset(vectors & line))
    if width == 3:
        # HNF basis (a,0), (b,c), with ac at most the maximum determinant.
        assert max(abs(u*y-v*x) for u, v in vectors for x, y in vectors) == 16
        for a in range(1, 17):
            for c in range(1, 16//a+1):
                for b in range(a):
                    result.add(frozenset((x, y) for x, y in vectors
                                         if y % c == 0 and (x-b*(y//c)) % a == 0))
    return sorted(result, key=lambda group: sorted(group))


def box(relative, engine, width=3, subgroup=None):
    edges, squares = cells(1, width), cells(2, width)
    following = {e: {("v", t): a for t, a in boundary(e).items()} for e in edges}
    if relative:
        for e in edges:
            following[e].update({("o", t): a for t, a in signed_orbit(e, subgroup).items()})
    first, generators = {}, []
    for f in squares:
        image = signed_orbit(f, subgroup) if relative else {}
        if not image:
            generators.append(boundary(f))
            continue
        (label, a), = image.items()
        if label in first:
            b, other = first[label]
            generators.append(combine(boundary(f), other, -a*b))
        else:
            first[label] = a, boundary(f)
    assert all(not apply(following, c) for c in generators)
    target = len(edges)-rank(following.values())
    assert rank(generators) == target
    if engine:
        result = engine.coverage(edges, generators, following)
        assert [result[k] for k in ("wanted", "covered", "missing")] == [target, target, 0]
        bad = dict(generators[0])
        bad[next(iter(bad))] *= -1
        try:
            engine.coverage(edges, [bad], following)
        except engine.Rejected:
            pass
        else:
            raise AssertionError("B9 accepted a reversed incidence")
    return len(edges), len(squares), len(generators), target


def graph_check(root, cols, coeff):
    path = root / "verification" / "check_graph_periods.py"
    spec = importlib.util.spec_from_file_location("graph_periods", path)
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    targets = sorted(set().union(*cols.values()))
    period = [[cols[i].get(t, 0) for i in cols] for t in targets]
    edges, walks = [], {}
    for i in cols:
        steps = []
        for j in range(4):
            edge = f"e{i}.{j}"
            edges.append(dict(id=edge, tail=f"{i}.{j}", head=f"{i}.{(j+1)%4}"))
            steps.append([edge, 1])
        walks[str(i)] = steps
    goal = dict(format=tool.GOAL, level_id="four-ordered-pairs",
                vertices=[e["tail"] for e in edges], edges=edges, walks=walks,
                cycle_basis=list(walks), cycle_quotient=None, actions={}, relators=[],
                sector="all", period_map=dict(matrix=period, target_dimension=len(targets)),
                known_zero_loops=[dict(chain=[[str(i), c] for i, c in coeff.items()],
                                       reason="computed")], target_relations=[],
                transgression=None, primitive_map=None, premises=[])
    r = tool.evaluate(goal)
    assert [r[k] for k in ("rank_D", "cycles", "image_dimension",
                            "kernel_dimension", "zero_loop_span")] == [12, 4, 3, 1, 1]
    try:
        tool.evaluate(dict(goal, cycle_basis=list(walks)[:-1]))
    except tool.Rejected:
        pass
    else:
        raise AssertionError("B4 accepted an incomplete cycle basis")


def matrices(root, engine):
    # Evaluate at seven distinct nonzero values of y. Clearing the
    # denominators, the identities below have degree at most four.
    half = Fraction(1, 2)

    def tr(g):
        return g[0]+g[3]

    def inv(g):
        a, b, c, d = g
        assert a*d-b*c == 1
        return d, -b, -c, a

    def mm(g, h):
        return tuple(g[i]*h[j]+g[i+1]*h[j+2] for i in (0, 2) for j in (0, 1))

    a, c = (1, 1, 0, 1), (1, 2, 0, 1)
    for y in map(Fraction, range(1, 8)):
        b = (2, 0, y, half)
        ab, bc = mm(a, b), mm(b, c)
        abc = mm(ab, c)
        assert abc == mm(a, bc)
        pairs = [(a, b), (ab, c), (b, c), (a, bc)]
        cols = {}
        for i, (g, h) in enumerate(pairs):
            x1, x2, x3 = tr(g), tr(h), tr(mm(g, h))
            f = x1*x1+x2*x2+x3*x3-x1*x2*x3-4
            assert f == tr(mm(mm(g, h), mm(inv(g), inv(h))))-2
            assert f == (1, 4, 4, 1)[i]*y*y
            out = Counter()
            for g0, sign in ((g, 1), (h, 1), (mm(g, h), -1)):
                if g0 not in (a, b, c):
                    s = (tr(g0)-5*half)/y
                    assert s in (1, 2, 3)
                    out[int(s)] += sign
            cols[i] = dict(out)
        assert cols == {0: {1: -1}, 1: {1: 1, 3: -1}, 2: {2: -1}, 3: {2: 1, 3: -1}}
        for s in (1, 2, 3):
            g = mm((1, s, 0, 1), b)
            w = (1, -s, Fraction(-3, s), -1)
            assert mm(w, g) == mm(inv(g), w)
            assert (g[0]-2)*(g[3]-2)-g[1]*g[2] == -2*s*y
        # The conjugate tuple has the original traces and two-letter
        # traces. The mixed product with the unshifted B has a pole.
        v = (1/y, 0, 0, y)
        old = (a, b, c)
        shifted = [mm(mm(v, g), inv(v)) for g in old]
        assert [tr(g) for g in shifted] == [tr(g) for g in old]
        assert [tr(mm(g, h)) for g in old for h in old] == [
            tr(mm(g, h)) for g in shifted for h in shifted]
        assert tr(mm(shifted[0], b)) == 5*half+1/y
    # The four boundary edges of one square survive distinctly.
    labels = [tuple(signed_orbit(e)) for e in boundary((3, 3, 0))]
    assert all(labels) and len(set(labels)) == 4
    coeff = {0: 1, 1: 1, 2: -1, 3: -1}
    wrong = dict(coeff)
    wrong[3] = 1
    assert rank(cols.values()) == 3 and not apply(cols, coeff) and apply(cols, wrong)
    if root:
        graph_check(root, cols, coeff)
        split = {i: {(i, t): x for t, x in col.items()} for i, col in cols.items()}
        glue = {k: {k[1]: 1} for col in split.values() for k in col}
        r = engine.joint_cancellation(split, glue, coeff)
        assert r["status"] == "joint_cancellation_only" and len(r["Hx"]) == 6
        assert engine.joint_cancellation(split, glue, wrong)["status"] == "failed_cycle"


def check(root=None):
    engine = load_engine(root) if root else None
    matrices(root, engine)
    answers = []
    for width in (2, 3):
        ordinary = box(False, engine, width)
        results = [box(True, engine, width, group) for group in subgroups(width)]
        dims = [r[3] for r in results]
        answers.append((ordinary, len(results), min(dims), max(dims)))
    return trace_tests(), box(True, engine), tuple(answers)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    print(f"jets_boxes={check(args.engine)} B4_B9_B10={bool(args.engine)}")
