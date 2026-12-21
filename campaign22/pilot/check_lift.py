"""Independent check of the old obstruction and new certificate with SymPy only."""
import ast
import json
import operator
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from sympy import Matrix, QQ, Rational, zeros
from sympy.polys.fields import field

F, x, y = field("x,y", QQ)
one = F.one


def read(node):
    if isinstance(node, ast.Name):
        return {"x": x, "y": y}[node.id]
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return F(node.value)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -read(node.operand)
    assert isinstance(node, ast.BinOp)
    if isinstance(node.op, ast.Pow):
        assert isinstance(node.right, ast.Constant) and 0 <= node.right.value <= 4
        return read(node.left)**node.right.value
    op = {ast.Add: operator.add, ast.Sub: operator.sub,
          ast.Mult: operator.mul, ast.Div: operator.truediv}[type(node.op)]
    return op(read(node.left), read(node.right))


@lru_cache(None)
def parse(s):
    return read(ast.parse(s.replace("^", "**"), mode="eval").body)


def relation(kind, params):
    if kind == "three":
        a, = params
        assert a and a != one
        return [(1, a), (1, 1-a), (1, 1-1/a), (-1, one)]
    assert kind == "twenty-two"
    a, b, c = params
    assert a and b and c
    terms = [(-3, one), (1, -a*b*c)]
    for i, j, k in [(a, b, c), (b, c, a), (c, a, b)]:
        u = 1-i+i*k
        w = 1-k+k*j
        assert u and w
        terms.extend([(1, u), (1, u/(k*i)), (1, w/(u*j)), (-1, u/k),
                      (1, -w*i/u), (-1, w/(u*j*k)), (1, i)])
    return terms


def build(test):
    ids = {}
    for i, s in enumerate(test["symbols"]):
        f = parse(s)
        assert f and f != one and f not in ids
        ids[f] = ids[1/f] = i
    B = zeros(len(test["symbols"]), len(test["relations"]))
    for j, (kind, args) in enumerate(test["relations"]):
        for weight, f in relation(kind, list(map(parse, args))):
            if f != one:
                B[ids[f], j] += weight
    return ids, B


def divisors(f):
    v = defaultdict(int)
    for sign, p in [(1, f.numer), (-1, f.denom)]:
        content, factors = p.factor_list()
        assert abs(content) == 1
        for g, n in factors:
            v[str(g)] += sign*n
    return v


def tensor(f):
    u, v = divisors(f), divisors(1-f)
    # Represent a wedge by the full antisymmetric array, including both orders.
    q = defaultdict(int)
    for a, m in u.items():
        for b, n in v.items():
            for c, p in u.items():
                q[a, b, c] += m*n*p
                q[b, a, c] -= m*n*p
    return q


def vector(length, entries):
    v = zeros(length, 1)
    for j, a in entries:
        assert 0 <= j < length and not v[j]
        v[j] = Rational(a)
    return v


def check():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    data = json.loads(Path(__file__).with_name("evidence.json").read_text())
    old, new = data["cases"][-2:]
    ids, B = build(old)
    ext, C = build(new)
    assert B.shape == (102, 61) and C.shape == (156, 116)
    assert len(B.rref()[1]) == 48 and len(C.rref()[1]) == 81
    assert set(ids) < set(ext)
    for case, M in [(old, B), (new, C)]:
        cols = [tensor(parse(s)) for s in case["symbols"]]
        rows = sorted(set().union(*cols))
        A = Matrix([[col.get(i, 0) for col in cols] for i in rows])
        assert (A*M).is_zero_matrix
        assert len(A.rref()[1]) == case["rank"]
    t = old["checks"][0]
    b = vector(B.rows, t["target"])
    ell = vector(B.rows, t["dual_relative"])
    assert (ell.T*B).is_zero_matrix and ell.dot(b) == 1
    assert all(ell[i] == 0 for i in old["base_indices"])
    assert all("x" in s or ell[i] == 0 for i, s in enumerate(old["symbols"]))
    lift = data["lift"]
    v = vector(C.cols, lift["solution"])
    target = zeros(C.rows, 1)
    for j, s in enumerate(old["symbols"]):
        target[ext[parse(s)]] = b[j]
    assert target == vector(C.rows, lift["target"]) == C*v
    assert (A*target).is_zero_matrix
    extra = sorted(set(ext.values()) - {ext[f] for f in ids})
    assert extra == lift["exterior_rows"] and len(extra) == 54
    assert (C[extra, :]*v).is_zero_matrix
    v[lift["removed_index"]] = 0
    assert not (C[extra, :]*v).is_zero_matrix
    print("PASS. Rebuilt 177 columns, both tensor ranks, dual and lift. Mutation rejected.")


if __name__ == "__main__":
    check()
