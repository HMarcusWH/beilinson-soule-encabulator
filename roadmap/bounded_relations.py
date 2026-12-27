"""Replay BOUNDED-RELATIONS across the eight faces of a four-cube.

    python3 -IB roadmap/bounded_relations.py --engine ../Riemann-Encabulator-2

Use a common four-edge graph cycle and independently moved triple lifts.
Check full signed boundaries, including the exterior rows, and pole costs.
"""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from active_cubes import horizontal
from uniform_generation import (add, apply, inverse, load_engine, mul,
                                relation, sym)

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def budget(g, j):
    h = 2*g+j-1

    def radius(s, i):
        t = (h+4*g-2+s+i+1)//2
        degree = 2*t-i-s
        assert degree >= h+4*g-2 and degree-1 > h+4*g-4
        return 2*t+2*g-1-i

    u, v = (max(radius(s, i) for i in (0, 1)) for s in (j-1, j))
    assert u == v-1 and v == 8*g+2*j-3
    a, b = (2*u+v)//2, (2*u+v+1)//2
    table = [(v, a, b), (a, u, b), (u, u, u)]
    cost = max(max(sum(row), 2*max(row)) for row in table)
    assert b == 12*g+3*j-5 and cost == 32*g+8*j-14
    return v, b, cost


def lift(index):
    labels, products = Counter(), Counter()
    for i, j in product(range(2), repeat=2):
        a = (1+4*index+i,)
        b = (3+4*index+j,)
        t = (60+2*i+j,)
        h = mul(a, t, inverse(b))
        sign = (-1)**(i+j)
        labels.update(sym(h, sign))
        products.update(relation(h, b, sign))
        products.update(relation(a, t, -sign))
    return add(labels), add(products)


def difference(left, right):
    return add(left, {row: -c for row, c in right.items()})


def boundary(chain):
    return apply({(face, w): {(f, w): s for f, s in horizontal(face)}
                  for face, w in chain}, chain)


def check(engine=None):
    for g, j in product(range(1, 257), (3, 4)):
        budget(g, j)
    faces = dict(horizontal("****"))
    base, common = lift(0)
    target, solved = {}, {}
    residual, glue = {}, {}
    for i, (face, s) in enumerate(faces.items(), 1):
        single, products = lift(i)
        correction = difference(products, common)
        assert correction == difference(single, base)
        target.update({(face, w): s*c for w, c in single.items()})
        solved.update({(face, w): s*c for w, c in correction.items()})
        residual[face] = {(face, f, w): a*c for f, a in horizontal(face)
                          for w, c in base.items()}
        for name in residual[face]:
            glue[name] = {name[1:]: 1}
    outside = boundary(target)
    assert outside and boundary(solved) == outside and not boundary(outside)
    assert difference(target, solved) == boundary({("****", w): c for w, c in base.items()})
    bad = {k: v for k, v in solved.items() if k[0] != next(iter(faces))}
    assert boundary(bad) != outside
    missing = dict(faces)
    missing.pop(next(iter(missing)))
    assert not apply(glue, apply(residual, faces))
    assert apply(glue, apply(residual, missing))
    if engine:
        d = {f: dict(horizontal(f)) for f in faces}
        report = engine.coverage(list(faces), [faces], d)
        assert report["wanted"] == 1 and not report["missing"]
        for x, verdict in [(faces, "joint_cancellation_only"), (missing, "failed_cycle")]:
            assert engine.joint_cancellation(residual, glue, x)["status"] == verdict
    return budget(1, 3), budget(1, 4), len(faces), len(outside)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    print(f"budgets_faces_exterior={check(tool)} B9_B10={bool(tool)}")
