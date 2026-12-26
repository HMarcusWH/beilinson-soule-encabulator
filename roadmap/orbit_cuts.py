"""Test the middle exactness in ORBIT.md §3 for cyclic determinant labels.

    .venv/bin/python -B roadmap/orbit_cuts.py
    .venv/bin/python -B roadmap/orbit_cuts.py --engine

The first command checks the composite and both ranks over Q using FLINT.
The second also generates and replays temporary Encabulator gap certificates.
Only the label complex H_0(R_4) -> H_0(R_3) -> H_0(R_2) is tested here.
"""
import argparse
from itertools import combinations, combinations_with_replacement, product

from flint import fmpz_mat

import encabulator


def matrices(n, m):
    """Return J (oriented cuts) and S (pairing differences) for B = Z/m."""
    labels = list(product(range(1, n), range(m)))

    def complement(x):
        return n - x[0], -x[1] % m

    def merge(x, y):
        return x[0] + y[0], (x[1] + y[1]) % m

    def partitions(size):
        for parts in combinations_with_replacement(labels, size):
            if sum(r for r, a in parts) == n and sum(a for r, a in parts) % m == 0:
                yield parts

    cuts = [x for x in labels if x < complement(x)]
    triples = list(partitions(3))
    # Multiplicity matters, and self-complementary cuts are zero over Q.
    J = [[t.count(x) - t.count(complement(x)) for t in triples] for x in cuts]

    def pairing(x, y, z, w):
        return (tuple(sorted((merge(x, y), z, w))),
                tuple(sorted((merge(z, w), x, y))))

    columns = set()
    for x, y, z, w in partitions(4):
        pairs = (pairing(x, y, z, w), pairing(x, z, y, w), pairing(x, w, y, z))
        for left, right in combinations(pairs, 2):
            col = tuple(left.count(t) - right.count(t) for t in triples)
            if any(col):
                columns.add(max(col, tuple(-v for v in col)))
    S = [list(row) for row in zip(*sorted(columns))] if columns else [[] for t in triples]
    return J, S


def check(n, m, engine=False):
    J, S = matrices(n, m)
    j, s = fmpz_mat(J), fmpz_mat(S)
    assert j * s == fmpz_mat(j.nrows(), s.ncols())
    rank_j, rank_s = j.rank(), s.rank()
    gap = j.ncols() - rank_j - rank_s
    assert gap == 0, (n, m, gap)
    if engine:
        result = encabulator.gap(J, S, j.ncols())
        assert result["checked"] and result["gap"] == gap
        assert (result["rank_J"], result["rank_S"]) == (rank_j, rank_s)
    print(f"n={n} m={m} cuts={j.nrows()} triples={j.ncols()} relations={s.ncols()} "
          f"rank_J={rank_j} rank_S={rank_s} gap={gap} engine={engine}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true", help="also check with encabulator-linear")
    args = parser.parse_args()
    for n in (4, 5, 6):
        check(n, 3, args.engine)
