"""Rebuild the formal three-fibre graph modulo translations and check its odd gap.

    .venv/bin/python -B roadmap/elliptic_switch.py
    .venv/bin/python -B roadmap/elliptic_switch.py --both --generate /tmp/pencil-switch

The ordinary run checks all odd square boundaries, finds independent columns,
and reconstructs both archived input matrices. Use --both for the even part.
See SWITCHES.md for specialization, the geometric hypotheses and the limits.

Only the two unmarked entries of the selected fibre are interchangeable in
a switch. All lists carry the sign of permutations of the three fibres.
"""
import argparse
from collections import Counter
from pathlib import Path
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

import encabulator
from elliptic_sums import certify

STORED = Path(__file__).resolve().parent / "evidence" / "pencil-switch"


class Label(tuple):
    """Integer coefficients of six independent labels, ordered lexicographically."""
    def __add__(self, other):
        return Label(a+b for a, b in zip(self, other, strict=True))

    def __neg__(self):
        return Label(-a for a in self)

    def __sub__(self, other):
        return self + (-other)


def canonical(fibres, marks):
    """Sort the rows with their chosen marks. Translate the least point to zero."""
    rows = tuple(tuple(sorted(row)) for row in fibres)
    assert len({x for row in rows for x in row}) == 9
    assert len({a+b+c for a, b, c in rows}) == 1
    assert all(x in row for x, row in zip(marks, rows, strict=True))
    sign = (-1)**sum(a > b for a, b in combinations(rows, 2))
    t = min(rows)[0]
    order = sorted(range(3), key=rows.__getitem__)
    q = tuple(tuple(x-t for x in rows[i]) for i in order)
    return (q, tuple(marks[i]-t for i in order)), sign


def switch(q, x, i, r):
    """Reorient along the lift of r at x[i], reversing the two other marks."""
    j, k = (i+1) % 3, (i+2) % 3
    assert r in q[i] and r != x[i]
    rows = [None]*3
    rows[i] = tuple(a for a in q[i] if a != r) + (x[j]+x[k]-r,)
    for u, v in ((j, k), (k, j)):
        rows[u] = (x[u],) + tuple(x[v]+a-r for a in q[v] if a != x[v])
    return tuple(tuple(sorted(row)) for row in rows)


def graph():
    e = [Label(int(i == j) for i in range(6)) for j in range(6)]
    start = tuple((a, b, -a-b) for a, b in zip(e[::2], e[1::2], strict=True))
    (initial, _), _ = canonical(start, e[::2])
    queue = [initial]
    orientation = {initial: 1}
    adjacent, squares = {}, set()
    for q in queue:
        for x in product(*q):
            edge = q, x
            adjacent[edge] = set()
            for i, row in enumerate(q):
                for r in row:
                    if r == x[i]:
                        continue
                    rows = switch(q, x, i, r)
                    other, sign = canonical(rows, x)
                    if other[0] not in orientation:
                        orientation[other[0]] = sign*orientation[q]
                        queue.append(other[0])
                        assert len(queue) <= 80
                    assert orientation[other[0]] == sign*orientation[q]
                    adjacent[edge].add((other, sign))
                    # The same switch at the other mark of the common pair.
                    y = list(x)
                    y[i], = set(row)-{x[i], r}
                    y = tuple(y)
                    assert switch(q, y, i, r) == rows
                    fourth, parity = canonical(rows, y)
                    assert sign == parity
                    square = {edge: 1, (q, y): -1, other: -sign, fourth: sign}
                    assert len(square) == 4
                    if min(square) == edge:
                        squares.add(tuple(sorted(square.items())))
    assert (len(queue), len(adjacent), len(squares)) == (80, 2160, 3240)
    # One component. Its remaining H0 class is odd, so forgetting the
    # fibre-triple end of the incidence map would give a different test.
    for q in queue:
        rows = tuple(tuple(-a for a in row) for row in q)
        (v, _), sign = canonical(rows, tuple(row[0] for row in rows))
        assert orientation[v]*sign == -orientation[q]
    # Triple vertices are connected components of switches, retaining signs.
    triple = {}
    for edge in sorted(adjacent):
        if edge in triple:
            continue
        triple[edge] = edge, 1
        component = [edge]
        for u in component:
            assert len(adjacent[u]) == 6
            for v, sign in adjacent[u]:
                target = edge, triple[u][1]*sign
                assert (u, sign) in adjacent[v]
                if v not in triple:
                    triple[v] = target
                    component.append(v)
                assert triple[v] == target
        assert len(component) == 8
    return triple, sorted(squares)


def matrices(triple, squares, sign_mode=-1):
    """Return dense integer lists J and S, for the requested inversion sign."""
    assert sign_mode in (-1, 1)
    inverse = {}
    for q, x in triple:
        rows = tuple(tuple(-a for a in row) for row in q)
        inverse[q, x] = canonical(rows, tuple(-a for a in x))
    assert all(v != u and inverse[v] == (u, p) for u, (v, p) in inverse.items())
    edges = [u for u in sorted(triple) if u < inverse[u][0]]
    index = {u: i for i, u in enumerate(edges)}

    def boundary(edge, value, out):
        t, sign = triple[edge]
        out[0, edge[0]] += value
        out[1, t] -= value*sign

    # Use full vertex coordinates for e + sign_mode * inversion(e).
    rows = {(0, e[0]) for e in triple} | {(1, t) for t, _ in triple.values()}
    assert len(rows) == 350 and len(edges) == 1080
    J = {v: [0]*len(edges) for v in rows}
    for i, e in enumerate(edges):
        v, sign = inverse[e]
        col = Counter()
        boundary(e, 1, col)
        boundary(v, sign_mode*sign, col)
        for key, value in col.items():
            J[key][i] = value

    cols = set()
    for sq in squares:
        check, col = Counter(), Counter()
        for u, value in sq:
            boundary(u, value, check)
            v, sign = inverse[u]
            if u in index:
                col[index[u]] += value
            else:
                col[index[v]] += sign_mode*sign*value
        assert not any(check.values())
        # Retain each square and its negative only once.
        lead = col[min(col)]
        assert abs(lead) == 1
        cols.add(tuple(sorted((i, lead*x) for i, x in col.items())))
    assert len(cols) == 1620
    S = [[0]*len(cols) for _ in edges]
    for j, col in enumerate(sorted(cols)):
        for i, value in col:
            S[i][j] = value
        assert all(sum(row[i]*value for i, value in col) == 0 for row in J.values())
    return [J[k] for k in sorted(J)], S


def independent(matrix, prime=2147483647):
    """Choose independent input vectors modulo a prime. Each also raises the rational rank."""
    basis = {}
    for k, values in enumerate(matrix):
        row = {j: v % prime for j, v in enumerate(values) if v}
        while row:
            i = min(row)
            if i not in basis:
                factor = pow(row[i], -1, prime)
                basis[i] = {j: (v*factor) % prime for j, v in row.items()}
                yield k
                break
            factor = row[i]
            for j, v in basis[i].items():
                row[j] = (row.get(j, 0) - factor*v) % prime
                if not row[j]:
                    del row[j]


def transversal_operator(triple):
    """Rebuild the unmarked switch sum in QUARTIC-SWITCH §5 independently."""
    from flint import fmpz_mat
    fibres = sorted({q for q, x in triple})
    index = {q: i for i, q in enumerate(fibres)}
    zero = Label([0]*6)
    size = len(fibres)
    total = fmpz_mat(size, size)
    inversion = fmpz_mat(size, size)
    identity = fmpz_mat(size, size)
    for j, q in enumerate(fibres):
        identity[j, j] = 1
        negative = tuple(tuple(-a for a in row) for row in q)
        (v, _), sign = canonical(negative, tuple(row[0] for row in negative))
        inversion[index[v], j] = sign
        for r in product(*q):
            shift = sum(q[0], zero)-sum(r, zero)
            rows = tuple(tuple(a+shift if a == b else a for a in row)
                         for row, b in zip(q, r, strict=True))
            (v, _), sign = canonical(rows, tuple(b+shift for b in r))
            total[index[v], j] += sign
    odd = identity-inversion
    assert inversion**2 == identity and odd*total == total*odd
    projector = (total**2-9*identity)*odd  # 2*720 times the odd projection
    assert (total-27*identity)*projector == fmpz_mat(size, size)
    assert projector**2 == 1440*projector and projector.rank() == 1
    assert odd.rank() == 40


def run(folder=None, both=False, engine=False):
    triple, squares = graph()
    transversal_operator(triple)
    print("80 fibre triples, 270 marked triples, 2160 incidences, 3240 squares")
    J, S = matrices(triple, squares)
    j = list(independent(J))
    s = list(independent(zip(*S, strict=True)))
    assert (len(j), len(s)) == (174, 906) and len(j)+len(s) == len(J[0])
    # JS=0 was checked on every column. These two lower bounds exhaust C1.
    basis = [[row[k] for k in s] for row in S]
    if engine or folder is not None:
        certify(J, basis, (174, 906, 0), folder)
    if folder is None:
        for name, a in (("J", J), ("S", basis)):
            data = encabulator.sparse(a, len(a[0]))[0]+b"\n"
            assert (STORED/(name+".json")).read_bytes() == data
    print("odd: 1080 incidences, 1620 square columns, ranks 174 and 906, gap 0")
    if both:
        from flint import fmpz_mat
        J, S = matrices(triple, squares, 1)
        a, b = fmpz_mat(J).rank(), fmpz_mat(S).rank()
        assert (a, b) == (175, 869)
        print(f"even: ranks {a} and {b}, gap {len(S)-a-b}")
    return len(j), len(s)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", type=Path)
    parser.add_argument("--engine", action="store_true")
    parser.add_argument("--both", action="store_true")
    args = parser.parse_args()
    run(args.generate, args.both, args.engine)
