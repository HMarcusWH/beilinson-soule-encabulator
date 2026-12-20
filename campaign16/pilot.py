"""Independent triangle budgets and prescribed-chart elliptic controls."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys
import flint as fl
from sympy import Matrix, Rational
if not __debug__:
    raise RuntimeError('Enable assertions')
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign15'))
from incidence import record
from incidence import read, Engine
from lift import examples, coord, add, neg, pencil, g
from pairs import cross, det, four, I, O, U, X
from realize import Field, canonical


def rank_check(m, expected, backend):
    assert m.rank() == expected
    if backend is None:
        return
    # Use a rational row basis only if necessary. Check the kernel on all rows.
    short = m if m.rows <= 24 else m[list(m.T.rref()[1]), :]
    answer = backend.call(short)
    assert answer['rank'] == expected
    if expected < m.cols:
        kernel = Matrix([[Rational(x) for x in row] for row in answer['kernel']])
        assert kernel.rank() == m.cols - expected and (m * kernel).is_zero_matrix


def triangle_survey(backend):
    """A support admitting a full rational vector has no edge of degree one.

    Each vertex link is a nonempty ordinary graph cycle, so v <= t.
    One choice of orientation for each triangle suffices over Q.
    """
    summary = Counter()
    for v in range(4, 8):
        edges = list(combinations(range(v), 2))
        triangles = list(combinations(range(v), 3))
        masks = [sum((1 << edges.index(e) for e in combinations(t, 2))) for t in triangles]
        vertices = [sum((1 << x for x in t)) for t in triangles]
        columns = []
        for t in triangles:
            column = [0] * len(edges)
            for i in range(3):
                column[edges.index(t[:i] + t[i + 1:])] = (-1) ** i
            columns.append(column)
        for size in range(v, 8):
            for support in combinations(range(len(triangles)), size):
                once = twice = used = 0
                for i in support:
                    twice |= once & masks[i]
                    once |= masks[i]
                    used |= vertices[i]
                if once != twice or used != 2 ** v - 1:
                    continue
                m = fl.fmpz_mat([columns[i] for i in support]).transpose()
                kernel, n = m.nullspace()
                # A finite union of proper coordinate subspaces cannot cover a Q-space.
                if not n or not all((any((kernel[i, j] for j in range(n))) for i in range(size))):
                    continue
                degree = max((sum((k in triangles[i] for i in support)) for k in range(v)))
                key = (v, size, n, degree)
                if not summary[key]:
                    rank_check(Matrix(m.tolist()), size - n, backend)
                summary[key] += 1
                assert size == 4 and degree == 3 or (size in (6, 7) and size - degree <= 2)
    assert summary == {(4, 4, 1, 3): 1, (5, 6, 1, 4): 10, (5, 7, 2, 5): 10}
    print('Triangle supports (vertices, faces, nullity, maximum degree)', dict(summary))


def budget_check():
    """Only checks the integer optimization after the mathematical restrictions."""
    rows = {}
    for h in range(7):
        designs = []
        for sizes in product((6, 7), repeat=h):
            if any((t > 4 + 5 - h for t in sizes)):
                continue
            for b in range(7):
                if sum(sizes) + 4 * b <= 25:
                    designs.append(2 * h + b)
        if designs:
            rows[h] = max(designs)
    assert rows == {0: 6, 1: 6, 2: 7, 3: 7}
    print('Upper bounds on added words by number of large groups', rows)


def point_key(point):
    a, b = point
    if not b:
        return (1, Rational(0))
    return (0, Rational(str(a)) / Rational(str(b)))


def projected_matrices(perms, labels, Y, cells):
    # The four controls supply the coordinate charts. A general field recognizer
    # would need to construct and certify these charts from the input itself.
    grid = {tuple(k): v for k, v in zip(labels, cells)}
    field = Field(g, [])
    field.pt = None
    ordinary, reduced = ([], [])
    for i, perm in enumerate(perms):
        side = [grid[j, perm[j]] for j in range(4) if j != i]
        a = [coord(None, p) for p in side]
        b = [coord(Y, p) for p in side]
        word = [I, O, U, cross(*a, X), cross(*b, pencil(Y))]
        triples = [(None, 1, a), (Y, -1, b)]
        for j, r in enumerate(side):
            p, q = side[:j] + side[j + 1:]
            d = add(Y, neg(add(p, q)))
            triple = [coord(d, v) for v in (neg(q), neg(p), r)]
            assert not det(cross(*triple, pencil(d)), four(word)[j]) % g
            triples.append((d, (-1) ** j, triple))
        col = defaultdict(int)
        for d, c, triple in triples:
            for j in range(3):
                u, v = map(point_key, (triple[j], triple[(j + 1) % 3]))
                assert u != v
                col[str(d), min(u, v), max(u, v)] += c * (1 if u < v else -1)
        ordinary.append(field.column(word))
        reduced.append({e: v for e, v in col.items() if v})
    return (Matrix(canonical(ordinary)), Matrix(canonical(reduced)))


def elliptic_controls(backend):
    grids = read('grids.json.gz')[1]
    expected = Matrix([1, -1, 1, -1])
    for number, (i, Y, cells) in enumerate(examples(), 1):
        perms, _, labels, _ = grids[i]
        m, n = projected_matrices(perms, labels, Y, cells)
        rank_check(m, 4, backend)
        rank_check(n, 3, backend)
        assert not (m * expected).is_zero_matrix and (n * expected).is_zero_matrix
        for j in range(4):
            altered = expected.copy()
            altered[j] *= -1
            assert not (n * altered).is_zero_matrix
        print('Control', number, m.shape, 'rank 4 ->', n.shape, 'rank 3')

if __name__ == '__main__':
    path = '../campaign16/pilot.json.gz'
    native = '--generate' in sys.argv
    backend = Engine(None if native else read(path))
    elliptic_controls(backend)
    triangle_survey(backend)
    budget_check()
    assert backend.used == set(backend.records)
    if native:
        record(path, backend.records)
    print('Distinct native systems', len(backend.used))
