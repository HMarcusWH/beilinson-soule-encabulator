"""Replay the rational example of FOUR-MARKS §§1–2.

    .venv/bin/python -B roadmap/four_marks.py --engine

Check the interpolation, signed face matrix and split endpoints. The optional
Encabulator 2 certificate tests the kernel for these four columns only.
"""
import argparse
from fractions import Fraction as Q
from itertools import combinations

from flint import fmpz_mat

import encabulator

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def interpolate(u, v, fu, fv, t):
    return ((v - t) * fu + (t - u) * fv) / (v - u)


def slopes(q, a, reverse):
    u, v, *_ = q
    values = {t: 1 / (t - a) for t in q}
    residual = [values[t] - interpolate(u, v, values[u], values[v], t) for t in q]
    assert residual[:2] == [0, 0] and all(residual[2:])
    if reverse:
        # Divide by the modification polynomial and exchange the summands.
        residual = [0, 0] + [(t - u) * (t - v) / r for t, r in zip(q[2:], residual[2:])]
    return tuple(r / residual[-1] for r in residual)


def check(engine=False):
    q = tuple(map(Q, range(4)))
    a, b = Q(4), Q(9, 5)
    assert slopes(q, a, True) == slopes(q, b, False) == (0, 0, 2, 1)
    assert slopes(q, a, True) != slopes(q, b + 1, False)

    # Order a,b before the common four, so all remaining face lists are ordered.
    # Columns are T_a,T_b,F(a,Q),F(b,Q). Separate simple and split outputs.
    rows, split = {}, {}
    for j, p in enumerate((a, b)):
        for i in range(5):
            marks = (p,) + q
            face = marks[:i] + marks[i + 1:]
            sign = (-1)**i
            f = rows.setdefault(("F", face), [0] * 4)
            end = split.setdefault(face, [0] * 4)
            f[j + 2] -= sign
            end[j + 2] += sign
            if i == 0:
                rows.setdefault(("R", face), [0] * 4)[j] -= sign
                end[j] += sign
            else:
                f[j] += sign - (-sign)  # modification minus reversed forgetting
    J = list(rows.values())
    S = [[1], [-1], [2], [-2]]
    matrix, relation = fmpz_mat(J), fmpz_mat(S)
    assert matrix.rank() == 3 and matrix * relation == fmpz_mat(len(J), 1)
    for i in range(4):
        wrong = fmpz_mat(S)
        wrong[i, 0] = -wrong[i, 0]
        assert matrix * wrong != fmpz_mat(len(J), 1)
    coefficients = {f: sum(v * w[0] for v, w in zip(row, S)) for f, row in split.items()}
    assert coefficients[q] == 0
    for triple in combinations(q, 3):
        assert abs(coefficients[(a,) + triple]) == 2
        assert coefficients[(a,) + triple] == -coefficients[(b,) + triple]
    assert sum(bool(v) for v in coefficients.values()) == 8
    if engine:
        result = encabulator.gap(J, S, 4)
        assert result["checked"] and result["gap"] == 0
        assert (result["rank_J"], result["rank_S"]) == (3, 1)
    print(f"faces={len(J)} columns=4 rank=3 kernel=1 nonzero_projections=8 engine={engine}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    check(parser.parse_args().engine)
