"""Measure exterior recovery on three copies of the common-source boundary.

    python3 -IB roadmap/source_copies.py --engine ../Riemann-Encabulator-2

The CLI constructs the actual Chinese remainder lifts. The short regression
uses their incidence pattern. The source is a boundary. See EXTERIOR-EXCHANGE.md.
"""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_source import Q, data, last, left, pl, skip, split
from source_factorization import Basis, apply, axpy, load_engine, scaled
from source_torus import compact

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def difference(u, v):
    return axpy(dict(u), v, -1)


def experiment(old, new, engine=None):
    """Retain the exterior rows and the pointed terms of each recovered chain."""
    assert len(old) == 6 and len(new) == 90
    assert len(set((0,)+old+new)) == 97
    lifts = [new[j:j+5] for j in range(0, len(new), 5)]
    changes, original, targets = [], [], []
    for copy in range(3):
        target = {}
        for i, g in enumerate(old):
            u = lifts[6*copy+i]
            axpy(target, Q(0, u), (-1)**i)
            for j, v in enumerate(u):
                sub = skip(u, j)
                changes.append(difference(Q(v, (g,)+sub), Q(v, (0,)+sub)))
            if copy:
                changes.append(difference(Q(g, lifts[i]), Q(g, u)))
            else:
                original.append(difference(Q(g, skip(old, i)), Q(g, u)))
        targets.append(target)
    assert all(not last(u) for u in changes+original+targets)
    rank = engine.rank if engine else lambda cols: len(Basis(cols))
    assert rank(targets) == 3

    def recover(columns, complete):
        raw = list(map(left, columns))
        exterior, tails = zip(*(split(c) for c in raw))
        basis = Basis(exterior)
        images = [apply(tails, v) for v in basis.kernel]
        for v, y in zip(basis.kernel, images):
            assert not left(axpy(apply(columns, v), y, 1)) and not last(y)
        image = Basis(images)
        assert rank(raw) == len(basis) + rank(images)
        hits = len(image) + 3 - rank(images+targets)
        assert hits == 2 + int(complete)
        for t in targets:
            remainder, w = image.reduce(difference(t, targets[0]))
            assert not remainder and apply(images, w) == difference(t, targets[0])
            assert (not image.reduce(t)[0]) == complete
            if engine:
                rhs = scaled(left(t), -1)
                solution = engine._solve(raw, rhs)
                assert (solution is not None) == complete
                if complete:
                    assert apply(raw, solution) == rhs
        return len(columns), len(basis), len(image), hits

    none = recover(changes, False)
    partial = {recover(changes+skip(original, j), False) for j in range(6)}
    assert len(partial) == 1
    return none, partial.pop(), recover(changes+original, True)


def check(root=None):
    f, t, h = data(3)
    assert pl.degree(h) == 4053 and pl.degree(h) > 2*max(map(pl.degree, t))
    ids = compact()
    assert ids(h) == 0
    return experiment(tuple(map(ids, f)), tuple(map(ids, t)), load_engine(root) if root else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    result = check(parser.parse_args().engine)
    assert result == ((102, 90, 12, 2), (107, 95, 12, 2), (108, 95, 13, 3))
    print("columns, exterior rank, recovery rank, directions covered", result)
