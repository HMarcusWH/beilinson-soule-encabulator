"""Interpolation controls for the marked plane cubic argument."""
from incidence import Engine, read, record
from sympy import Matrix
import sys


def main(generate):
    save = 'cubic.json.gz'
    native = Engine(None if generate else read(save)[0])
    # The affine equation is v^2 = u^3 - 4u + 1.
    assert 4 * (-4)**3 + 27 != 0
    points = [(u, s*v) for u, v in [(-2, 1), (-1, 2), (0, 1), (2, 1)] for s in (1, -1)]
    points.append((3, -4))
    exps = [(i, j) for i in range(4) for j in range(4 - i)]
    coeff = {(0, 2): 1, (3, 0): -1, (1, 0): 4, (0, 0): -1}
    v = Matrix([coeff.get(e, 0) for e in exps])
    A = Matrix([[u**i * w**j for i, j in exps] for u, w in points])
    assert (A*v).is_zero_matrix
    checks = []
    for n in range(2, 10):
        M = A[:n, :]
        assert native.call(M)['rank'] == M.rank() == n
        checks.append(n)
    # Replacing the ninth point by the point at infinity loses uniqueness.
    infinity = Matrix([[int(j == 3) for i, j in exps]])
    D = A[:8, :].col_join(infinity)
    assert (D*v).is_zero_matrix and native.call(D)['rank'] == D.rank() == 8
    assert native.used == set(native.records)
    out = [native.records, checks, D.rank()]
    if generate:
        record(save, out)
    else:
        assert out == read(save)
    print('smooth cubic, ranks', checks, 'special ninth point', D.rank())


if __name__ == '__main__':
    main(sys.argv[1:] == ['--generate'])
