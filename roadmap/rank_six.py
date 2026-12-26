"""Oriented relative boundaries at a type-one rank-six vertex.

    .venv/bin/python -B roadmap/rank_six.py
    .venv/bin/python -B roadmap/rank_six.py --engine
    .venv/bin/python -B roadmap/rank_six.py --generate /tmp/rank-six

The relative equations remember exactly the panels through the fixed vertex.
The engine computes ker J / im S over Q with S the alternating apartment.
The full cycle in FILLINGS.md also retains the opposite panels. No incidence
outside the star is assumed in the lower bound. Generation requires a new directory.
"""
import argparse
from collections import Counter, defaultdict, deque
from itertools import permutations

from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

import encabulator


def apartment(n):
    flags = list(permutations(range(n)))
    panels = defaultdict(list)
    sign = []
    for i, flag in enumerate(flags):
        sign.append((-1)**sum(x > y for j, x in enumerate(flag) for y in flag[j+1:]))
        # In a decreasing lattice chain starting at degree one, the successive
        # vertices have types 1,0,n-1,...,2. A prefix is the set removed.
        faces = tuple(frozenset(flag[:j]) for j in range(1, n))
        for j in range(n-1):
            t = (-j) % n
            panels[t, faces[:j]+faces[j+1:]].append(i)
    edges = []
    for (t, _), cells in panels.items():
        i, j = cells
        assert sign[i] == -sign[j]
        edges.append((i, j, (-1)**t))
    return sign, edges


def boundary(edges, x):
    return [s*(x[i]+x[j]) for i, j, s in edges]


def sparsest(edges, ncols, rhs):
    """Solve using a spanning tree. Check every edge and minimize over the shift."""
    assert len(edges) == len(rhs)
    graph = defaultdict(list)
    for (i, j, s), y in zip(edges, rhs, strict=True):
        graph[i].append((j, s*y))
        graph[j].append((i, s*y))
    queue = deque([0])
    x, signs = {0: 0}, {0: 1}
    while queue:
        i = queue.popleft()
        for j, total in graph[i]:
            if j in x:
                if x[i]+x[j] != total or signs[i]+signs[j]:
                    return None
            else:
                x[j], signs[j] = total-x[i], -signs[i]
                queue.append(j)
    assert len(x) == ncols
    shift, freq = Counter(-x[i]*signs[i] for i in x).most_common(1)[0]
    sol = [x[i]+shift*signs[i] for i in range(ncols)]
    assert boundary(edges, sol) == rhs
    assert sum(v == 0 for v in sol) == freq
    return sol


def check(n, engine, folder=None):
    sign, edges = apartment(n)
    size = len(sign)
    assert not any(boundary(edges, sign))
    x = [i*s for i, s in enumerate(sign)]
    y = boundary(edges, x)
    solution = sparsest(edges, size, y)
    assert all(y) and solution == x
    # Exercise ties, repeated values and a corrupted panel.
    repeated = [(i % 3)*s for i, s in enumerate(sign)]
    sol = sparsest(edges, size, boundary(edges, repeated))
    assert sol.count(0) == size//3
    for i in (0, len(y)//2, len(y)-1):
        bad = y.copy()
        bad[i] += 1
        if sparsest(edges, size, bad) is not None:
            raise ValueError(f"Accepted corrupted panel {i}")
    if engine or n == 6:
        J = [[0]*size for _ in edges]
        for row, (i, j, s) in zip(J, edges, strict=True):
            row[i] = row[j] = s
        S = [[s] for s in sign]
        options = {}
        if n == 6:
            if folder:
                folder.mkdir(parents=True, exist_ok=False)
                options = dict(folder=folder, out=folder / "gap.json")
            else:
                stored = Path(__file__).resolve().parent / "evidence" / "rank-six"
                for name, rows, columns in (("J", J, size), ("S", S, 1)):
                    assert (stored / f"{name}.json").read_bytes() == encabulator.sparse(rows, columns)[0] + b"\n"
        if engine or options:
            result = encabulator.gap(J, S, size, **options)
            assert result["checked"] and result["gap"] == 0
            assert (result["rank_J"], result["rank_S"]) == (size-1, 1)
            print(f"Encabulator rank={result['rank_J']} kernel=1 gap=0")
    print(f"n={n} chambers={size} panels={len(edges)} minimum={size-1} corruptions=3")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    parser.add_argument("--generate", type=Path, help="write the rank-six matrices and certificate to a new directory")
    args = parser.parse_args()
    for rank in (3, 4, 5, 6):
        check(rank, args.engine, args.generate)
