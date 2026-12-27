"""Check the cost and chain formulas of UNIFORM-GENERATION.

    python3 -IB roadmap/uniform_generation.py --engine ../Riemann-Encabulator-2

B9 checks the whole cycle space of a bipartite graph. B10 checks the
edge labels after projecting two graph cycles to one square. The group
calculation is formal, with both endpoint stabilizers present.
"""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stable_flags import apply, load_engine

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def costs():
    radius = {}
    for s, i in product((2, 3), (0, 1)):
        t = 4 if (s, i) == (2, 0) else 5
        assert 2*t-i-s >= 6 and 2*t-i-s-1 > 4
        radius[s] = max(radius.get(s, 0), 2*t+1-i)
    u, v = radius[2], radius[3]
    assert (u, v) == (10, 11)
    change = (2*u+v)//2
    cross = (2*u+v+1)//2
    table = [(v, change, cross), (change, u, cross), (u, u, u), (u, u, u)]
    triangles = table + [(w, 0, w) for row in table for w in row[1:]]
    return v, max(map(max, triangles)), max(max(sum(a), 2*max(a)) for a in triangles)


def inverse(word):
    return tuple(-i for i in reversed(word))


def mul(*words):
    a = []
    for w in words:
        for i in w:
            if a and a[-1] == -i:
                a.pop()
            else:
                a.append(i)
    return tuple(a)


def sym(w, sign=1):
    # The individual letters above 100 are vertex stabilizers.
    if not w or (len(w) == 1 and abs(w[0]) > 100):
        return Counter()
    return Counter({w: sign}) if w < inverse(w) else Counter({inverse(w): -sign})


def add(*terms):
    out = Counter()
    for c in terms:
        out.update(c)
    return {i: a for i, a in out.items() if a}


def relation(g, h, sign=1):
    return add(sym(g, sign), sym(h, sign), sym(mul(g, h), -sign))


def edge(side, i, j):
    ax, ay = (1+10*side+i,), (5+10*side+j,)
    t = (40+3*(i % 2)+(j % 3),)
    if side:
        ax, ay, t = ay, ax, inverse(t)
    r = (101+24*side+8*i+2*j,)
    z = (r[0]+1,)
    s = mul(r, t, z)
    h = mul(ax, s, inverse(ay))
    parts = [relation(h, ay), relation(ax, s, -1), relation(r, t, -1),
             relation(mul(r, t), z, -1)]
    assert add(*parts) == add(sym(h), sym(ay), sym(ax, -1), sym(t, -1))
    assert add(*parts[:-1]) != add(*parts)
    # Check the three-pair replacement on the commuting pair t, t^2.
    g, p, c = t, mul(t, t), r
    assert relation(g, p) == add(relation(g, mul(p, c)), relation(p, c),
                                 relation(mul(g, p), c, -1))
    return add(*parts, sym(h, -1))


def check(engine=None):
    edges = list(product(range(3), range(4)))
    d = {(i, j): {i: -1, j+3: 1} for i, j in edges}
    basis = [{(0, 0): 1, (i, j): 1, (0, j): -1, (i, 0): -1}
             for i, j in product(range(1, 3), range(1, 4))]
    assert all(not apply(d, col) for col in basis)
    if engine:
        report = engine.coverage(edges, basis, d)
        assert (report["wanted"], report["covered"], report["missing"]) == (6, 6, 0)
        assert engine.coverage(edges, basis[1:], d)["missing"] == 1

    # Different vertices on a triple graph may project to the same vertex.
    # Reverse all edges on side 1, keeping their original coefficients.
    local, glue = {}, {}
    for side in range(2):
        for i, j in edges:
            residual = edge(side, i, j)
            local[side, i, j] = {(side, w): a for w, a in residual.items()}
            for w in residual:
                glue[side, w] = {w: 1}
    joint = 0
    for col in basis:
        x = {(side, *a): b for side in range(2) for a, b in col.items()}
        y = apply(local, x)
        assert all(40 <= abs(w[0]) <= 45 for side, w in y)
        assert not apply(glue, y)
        joint += bool(y)
        bad = dict(x)
        bad[next(iter(x))] *= -1
        assert apply(glue, apply(local, bad))
        if engine:
            status = "joint_cancellation_only" if y else "fixed_pencil_eligible"
            assert engine.joint_cancellation(local, glue, x)["status"] == status
            assert engine.joint_cancellation(local, glue, bad)["status"] == "failed_cycle"
    return costs(), len(local), len(basis), joint


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"bounds_edges_cycles_joint={check(tool)} B9_B10={bool(tool)}")
