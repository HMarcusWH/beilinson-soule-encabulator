"""Check the cyclic-pencil lift over Z[zeta,1/3] in HESSIAN.md.

.venv/bin/python -B roadmap/elliptic_hessian.py
"""

from itertools import permutations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from elliptic_quartic import sign
from flint import fmpz_mat

# Encode (a+b*zeta)/3.
O = (0, 0)
E = (3, 0)
Z = (0, 3)
PH = (E, Z, (-3, -3))
L = (2, 1)  # 1/(1-zeta)
B = tuple(tuple(((-1, 1) if i == j else (-1, -2)) for j in range(3)) for i in range(3))
A = tuple(row + (O,) for row in B) + ((L, L, L, E),)


def dot(row, col):
    x = y = 0
    for (a, b), (c, d) in zip(row, col, strict=True):
        x += a * c - b * d
        y += a * d + b * c - b * d
    assert x % 3 == y % 3 == 0
    return (x // 3, y // 3)


def mul(g, h):
    cols = list(zip(*h, strict=True))
    return tuple(tuple(dot(row, col) for col in cols) for row in g)


def perm(p, scales=None):
    if scales is None:
        scales = [E] * len(p)
    return tuple(tuple(scales[i] if p[i] == j else O for j in range(len(p))) for i in range(len(p)))


def negate(m):
    return tuple(tuple((-a, -b) for a, b in row) for row in m)


def generated(n, gens, N):
    g = perm(range(n))
    todo = [g]
    chars = {g: 1}
    for v in todo:
        for h, s in gens:
            r = mul(v, h)
            if r not in chars:
                todo.append(r)
                assert len(todo) <= N
                chars[r] = s * chars[v]
            assert chars[r] == s * chars[v]
    assert len(chars) == N
    return chars


def three():
    U = {perm(p, s): sign(p) for p in permutations(range(3)) for s in product(PH, repeat=3)}
    I = perm(range(3))
    D = perm(range(3), (E, Z, PH[2]))
    G = generated(
        3,
        [(perm((1, 0, 2)), -1), (perm((1, 2, 0)), 1), (perm(range(3), (Z, E, E)), 1), (B, 1)],
        1296,
    )
    U.update({negate(h): -s for h, s in U.items()})
    assert all(G[h] == s for h, s in U.items())
    assert mul(mul(B, B), B) == I and U[mul(mul(mul(B, B), D), B)] == 1
    # Double switch with the opposite ordering within every row gives B^2.
    assert mul(B, B) == tuple(tuple((a - b, -b) for a, b in row) for row in B)
    # Every two different unmarked classes are joined by a single B step.
    all_moves = {mul(mul(perm(range(3), s), B), g) for s in product(PH, repeat=3) for g in U}
    assert set(G) - set(U) == all_moves


def canonical(g):
    cols = tuple(zip(*g, strict=True))
    return tuple(sorted(cols)), sign(cols)


def orbit4():
    G = generated(4, [(perm((1, 0, 2, 3)), 1), (perm((1, 2, 3, 0)), 1), (A, 1)], 576)
    assert mul(mul(A, A), A) == perm(range(4))
    return list(G)


def form(col):
    row = col[:3]
    if not any(t != O for t in row):
        return "zero"
    k = next(t for t in row if t != O)
    a, b = k
    # After multiplication by tau = 1-zeta, a single-entry column
    # has a unit times tau. For three entries it has units.
    assert a * a - a * b + b * b == (9 if O in row else 3)
    assert row.count(O) in (0, 2)
    assert (a+b) % 3 == 0
    coeff = [dot([k], [s]) for s in PH]
    return "".join("-" if t == O else str(coeff.index(t)) for t in row)


def four():
    G = orbit4()
    labels = sorted({canonical(v)[0] for v in G})
    assert len(labels) == 24

    def vec(v):
        q, s = canonical(v)
        w = [0] * 24
        w[labels.index(q)] = s
        return w

    relations = set()
    for v in G:
        a = mul(v, A)
        relations.add(
            tuple(x + y + z for x, y, z in zip(vec(v), vec(a), vec(mul(a, A)), strict=True))
        )
        relations.add(tuple(x + y for x, y in zip(vec(v), vec(negate(v)), strict=True)))
    assert fmpz_mat(list(relations)).rank() == 20
    I = perm(range(4))
    keep = {canonical(v)[0] for v in (I, negate(I), A, negate(A))}
    assert len(keep) == 4
    planes = {q: {form(col) for col in q} for q in labels}
    assert set.union(*planes.values()) == {
        "zero",
        "0--",
        "-0-",
        "--0",
        "011",
        "020",
        "002",
        "022",
        "010",
        "001",
        "012",
        "021",
    }
    assert planes[canonical(A)[0]] == {"zero", "011", "020", "002"}
    for case in ("001", "010", "022"):
        rows = list(relations)
        for i, q in enumerate(labels):
            if q not in keep and planes[q] & {"zero", case}:
                rows.append([int(i == j) for j in range(24)])
        rows.extend([vec(I), vec(A)])
        rhs = [0] * (len(rows) - 2) + [1, -1]
        aug = [list(r) + [v] for r, v in zip(rows, rhs, strict=True)]
        r = fmpz_mat(rows).rank()
        assert r == fmpz_mat(aug).rank() == 23
        print("extra plane", case, "consistent rank", r)
    return len(G), len(labels)


def run():
    three()
    return four()


if __name__ == "__main__":
    print(run())
