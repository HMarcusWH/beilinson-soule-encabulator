"""Independently reconstruct the 324-term target, all five-cube faces and the raw solve.

    python3 -IB roadmap/replay_pencils.py [directory-with-chain-and-full-solve]

No imports from the search or the original target generator.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")


def sign(values):
    return (-1)**sum(x > y for x, y in combinations(values, 2))


def reference():
    # Factor the determinant into three differences and a Vandermonde
    # in X_i + 1/X_i, then multiply by the eight linear factors of D.
    unit = [(0, int(i == 1), int(i == 2), int(i == 3)) for i in (1, 2, 3)]
    factors = [[(e, 1), (tuple(-x for x in e), -1)] for e in unit]
    for i, j in combinations(range(3), 2):
        factors.append([(tuple(t*x for x in unit[k]), m)
                        for k, m in ((i, -1), (j, 1)) for t in (1, -1)])
    for mask in product((0, -1), repeat=3):
        factors.append([((1, 0, 0, 0), 1), ((0, *mask), -1)])
    poly = {(-4, 2, 2, 2): 1}
    for terms in factors:
        nxt = Counter()
        for p, v in poly.items():
            for e, m in terms:
                nxt[tuple(x+y for x, y in zip(p, e))] += m*v
        poly = {p: v for p, v in nxt.items() if v}
    # Use the first two orbits for the roots, the last for the final pair.
    z = Counter()
    for (s, a, b, x), v in poly.items():
        y = s-x
        if not min(a, s-a) < min(b, s-b) < x < y:
            continue
        S = (a, b, x, y)
        z["T", tuple(sorted((a, b))), tuple(sorted(S))] += sign(S)*v
        for dropped, held, coeff in ((x, y, v), (y, x, -v)):
            U = (0, a, b, held)
            if len(set(U)) == 4:
                z["F", a+b-dropped, tuple(sorted(U))] += sign(U)*coeff
    return {k: v for k, v in z.items() if v}


def column(kind, data, S):
    assert kind in ("F", "T", "Q", "P", "R") and len(S) == len(set(S)) == 5
    assert tuple(sorted(S)) == S and all(type(x) is int for x in S)
    if kind == "F":
        assert type(data) is int
    elif kind in ("Q", "T"):
        assert all(type(x) is int for x in data)
    if kind in ("P", "R"):
        X, Y, w = data
        assert all(type(x) is int for x in X+Y+(w,))
        assert len(X) == len(Y) == 3 and sum(X) == sum(Y) and len(set(X+Y+(w,))) == 7
        assert set(S) <= set(X+Y+(w,)) and ((w in S) == (kind == "P"))
        if kind == "P":
            assert len(set(S) & set(X)) == len(set(S) & set(Y)) == 2
    if kind == "Q":
        t, p = data
        assert t in S
    if kind == "T":
        assert len(data) == 2 and data[0] <= data[1]
    result = Counter()
    for x in S:
        U = tuple(y for y in S if y != x)
        eps = sign((x,)+U)
        if (kind == "Q" and x == t) or (kind == "P" and x == w):
            if kind == "P":
                t = sum(U)-sum(X)
                p = sum(i for i in Y if i in U)
                result["R", data, U] += eps
            assert t not in U
            q = sum(U)-p
            choices = [(t, p), (t, q)]
            if p == q and U[0]+U[-1] == p:
                choices.append((p-t, p))
            result["J", min(choices), U] -= eps
        elif kind == "Q":
            for y in (p-x, sum(S)-t-p-x):
                result["T", tuple(sorted((t, y))), U] += eps
        else:
            result[kind, data, U] -= eps
            if kind == "P":
                pair = set(X if x in X else Y)-{x}
                result["T", tuple(sorted(pair)), U] += eps
            elif kind == "R":
                result["F", sum(Y)-w-x, U] += eps
            elif kind == "T" and x not in data:
                result["F", sum(data)-x, U] += eps
    return result


def frozen(v):
    return tuple(map(frozen, v)) if isinstance(v, list) else v


def replay(chain):
    labels = [(kind, frozen(d), tuple(S)) for kind, d, S, v in chain]
    assert len(labels) == 557 and labels == sorted(set(labels))
    cols = [column(*key) for key in labels]
    z = reference()
    rows = sorted(set(z).union(*cols))
    index = {x: i for i, x in enumerate(rows)}
    actual = Counter()
    entries = []
    for j, col in enumerate(cols):
        c = Fraction(chain[j][-1])
        assert c
        for r, m in col.items():
            actual[r] += c*m
            entries.append([index[r], j, str(m)])
    assert {k: v for k, v in actual.items() if v} == z
    assert (len(rows), len(entries), len(z)) == (1796, 3751, 324)
    A = dict(format="encabulator/sparse-matrix-v1", rows=len(rows), columns=len(cols),
             entries=sorted(entries))
    b = dict(format="encabulator/sparse-vector-v1", length=len(rows),
             entries=sorted([index[k], str(v)] for k, v in z.items()))
    return A, b


def verify(folder):
    chain = json.loads((folder/"chain.json").read_text())
    A, b = replay(chain)
    for name, body in (("matrix.json", A), ("target.json", b)):
        assert json.loads((folder/name).read_text()) == body, name
    solution = json.loads((folder/"solve.json").read_text())["certificate"]["solution"]
    assert solution == [[i, entry[-1]] for i, entry in enumerate(chain)]
    print(A["rows"], A["columns"], len(A["entries"]), len(b["entries"]))
    print("Signed boundary, matrix, target and solution match")


if __name__ == "__main__":
    verify(Path(sys.argv[1]) if len(sys.argv) > 1 else
           Path(__file__).resolve().parent/"evidence/pencil-solve/full")
