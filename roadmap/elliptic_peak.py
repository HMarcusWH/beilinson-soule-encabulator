"""A change of lift removing one high switch. See HIGH-SWITCHES.md.

    .venv/bin/python -B roadmap/elliptic_peak.py
    .venv/bin/python -B roadmap/elliptic_peak.py --generate /tmp/peak-switch

Reconstruct the signed orbit and every two-slot marginal. Solve with
Encabulator 2 in a new directory or substitute the archived rational solve.
"""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat

import encabulator
from elliptic_marked import orbit, coordinates, ZERO
from elliptic_switch import Label, canonical

STORED = Path(__file__).parent / "evidence" / "peak-switch"


def inputs():
    basis, index, _ = coordinates(orbit())
    e = [Label(int(i == j) for j in range(6)) for i in range(6)]
    start = tuple((a, b, -a-b) for a, b in zip(e[::2], e[1::2], strict=True))
    flag, parity = canonical(start, [q[2] for q in start])
    initial, sign = index[flag]
    scores = {}
    largest = 0
    for (q, x), (column, _) in index.items():
        total = sum(q[0], ZERO)
        forms = [a+a+a-total for a in x]
        largest = max(largest, *(sum(map(abs, form)) for form in forms))
        v = [-sum(form) for form in forms]
        score = 6*sum(z*z for z in v)+sum(v)**2
        assert scores.setdefault(column, score) == score
    assert largest == 10
    assert Counter(scores.values()) == {972: 15, 567: 180, 324: 180, 243: 120, 0: 45}
    assert scores[initial] == 972
    rows = []
    for q in basis:
        for i, j in combinations(range(3), 2):
            for a, b in product(q[i], q[j]):
                row = [0]*540
                for x in product(*q):
                    if x[i] == a and x[j] == b:
                        k, s = index[q, x]
                        row[k] += s
                rows.append(row)
    assert len(rows) == 1080
    rhs = [0]*len(rows)
    for k in sorted(scores):
        if scores[k] == 972:
            rows.append([int(i == k) for i in range(540)])
            rhs.append(parity*sign*int(k == initial))
    return rows, rhs


def substitute(rows, rhs, solution):
    coeff = [(j, Fraction(v)) for j, v in solution]
    assert len({j for j, v in coeff}) == len(coeff)
    assert all(0 <= j < 540 and v for j, v in coeff)
    actual = [sum(v*r[j] for j, v in coeff if r[j]) for r in rows]
    assert actual[:1080] == rhs[:1080], "nonzero two-slot marginal"
    assert actual[1080:] == rhs[1080:], "wrong leading coordinate"
    return len(coeff)


def run(folder=None):
    if folder is not None and folder.exists():
        raise FileExistsError(folder)
    rows, rhs = inputs()
    data = encabulator.sparse(rows, 540)[0]+b"\n"
    vector = dict(format="encabulator/sparse-vector-v1", length=len(rhs),
                  entries=[[i, str(v)] for i, v in enumerate(rhs) if v])
    target = (json.dumps(vector, separators=(",", ":"))+"\n").encode()
    if folder is not None:
        folder.parent.mkdir(exist_ok=True, parents=True)
        with TemporaryDirectory(dir=folder.parent) as tmp:
            a, b, out = (Path(tmp, name+".json") for name in ("matrix", "target", "solve"))
            a.write_bytes(data)
            b.write_bytes(target)
            encabulator.run("solve", a, b, "--out", out)
            assert encabulator.check(out, a, b)["replay"]["verdict"] == "solution"
            substitute(rows, rhs, json.loads(out.read_bytes())["certificate"]["solution"])
            folder.mkdir(exist_ok=False)
            for path in (a, b, out):
                path.rename(folder/path.name)
    else:
        folder = STORED
    assert (folder/"matrix.json").read_bytes() == data
    assert (folder/"target.json").read_bytes() == target
    solution = json.loads((folder/"solve.json").read_bytes())["certificate"]["solution"]
    count = substitute(rows, rhs, solution)
    ranks = fmpz_mat(rows[:1080]).rank(), fmpz_mat(rows).rank()
    assert ranks == (496, 511)
    print("peak switch: ranks", *ranks, "solution terms", count)
    return ranks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", type=Path)
    run(parser.parse_args().generate)
