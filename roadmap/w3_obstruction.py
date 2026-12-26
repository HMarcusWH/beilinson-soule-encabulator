"""Check the C4 functional against the fixed-centre split assertion in SPLIT-OBSTRUCTION.md.

    .venv/bin/python -B roadmap/w3_obstruction.py

Evaluate the eleven directed terms on 64 normalized inputs, then independently
evaluate all 256 formal columns in w3torus, including inadmissible tuples.
Check three-term relations, degree one, and the explicit witness on Z x C2.
"""
from itertools import product

import w3torus as torus


def pair(i, j):
    return tuple(sorted((i % 4, j % 4)))


def square(X):
    return int(X[0] == X[1])


def local(X, Y):
    """Value on <{P,X};Y>."""
    return 0 if X == Y else -(1 + square(X)) * square(Y)


def split(X, Y, Z):
    """Value on <{X,Y};Z> on a line through P."""
    return 0 if len({X, Y, Z}) < 3 else 8 - 12 * square(Z)


def normalized(u, v, w):
    """Compute local and split values separately on q=(0,u,v,w)."""
    t, d, r, z = v + w, u - v, 2*u - v, u + w
    X, Y, Z = pair(0, z), pair(d, t), pair(u, w)
    value = (local(pair(u, z), pair(t, r)) + local(X, Z)
             - local(pair(d, z), pair(w, r)) - local(X, Y) - local(Y, X)
             + local(pair(0, u), pair(v, d)) + local(pair(u, d), pair(0, r))
             + local(pair(u, t), pair(v, z)) - local(pair(u, u), pair(v, r))
             + local(Y, Z) - local(pair(0, t), pair(v, w)))
    return value, split(X, Y, Z)


def evaluate(G, key, phi):
    """Apply the functional to one w3torus symbol after projecting the labels."""
    if torus.is_degree_one(G, key):
        return 0
    (x, y), z = key

    def image(point):
        return pair(phi(point[1]), phi(point[2]))

    if z == torus.P:
        X, Y = image(x), image(y)
        return -local(X, Y) - local(Y, X)
    if torus.P in (x, y):
        return local(image(y if x == torus.P else x), image(z))
    return split(image(x), image(y), image(z))


def main():
    nonzero = {}
    for u, v, w in product(range(4), repeat=3):
        value, target = normalized(u, v, w)
        assert value == target, (u, v, w, value, target)
        if value:
            nonzero[u, v, w] = value
    assert nonzero == {(1, 2, 1): -4, (1, 3, 3): 8, (2, 1, 2): -4,
                       (2, 3, 2): -4, (3, 1, 1): 8, (3, 2, 3): -4}, nonzero

    C = torus.Group([4])
    values = {k: evaluate(C, k, lambda a: a[0]) for k in torus.symbols(C)}
    for ((x, y), z), value in values.items():
        assert value + values[torus.symbol_key(y, z, x)] + values[torus.symbol_key(z, x, y)] == 0
    # Admissibility need not survive projection. Check every formal tuple.
    for q in product(C.elements(), repeat=4):
        col = torus.e_column(C, torus.e_points(C, *q))
        normalized_q = tuple((a[0] - q[0][0]) % 4 for a in q[1:])
        local_sum = sum(c * values[k] for k, c in col.items() if torus.P in (*k[0], k[1]))
        assert local_sum == nonzero.get(normalized_q, 0), q
        assert sum(c * values[k] for k, c in col.items()) == 0, q

    A = torus.Group([0, 2], 1)
    X = torus.pair_of(A, (0, 0), (0, 0))
    Y = torus.pair_of(A, (0, 1), (0, 1))
    Z = torus.pair_of(A, (-1, 0), (1, 0))
    key = torus.symbol_key(X, Y, Z)
    assert key in torus.symbols(A)
    assert evaluate(A, key, lambda a: a[0] + 2*a[1]) == 8
    print("OK: 64 normalized cases, 256 C4 tuples, witness = 8")


if __name__ == "__main__":
    main()
