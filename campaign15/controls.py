"""Known six-boundary circuits over a curve, including one with two four-row words."""
from incidence import read, record, Engine, closure
from pairs import I, O, U, X, Y, x, y, o, four, det, R
from realize import plan, explore, Field, canonical, profile
from sympy import Matrix
from realize import normalized as normalized_column
from third import pair, transforms
import flint as fl
import sys


def control(a, engine):
    g = y * y - x ** 3 + x
    six = [I, O, U, X, Y, a]
    words = [six[:i] + six[i + 1:] for i in [3, 4, 0, 1, 2, 5]]
    P = Field(g, sum(map(four, words), []))
    D = [P.column(w) for w in words]
    deg = list(map(len, D))
    assert deg == ([4, 4, 5, 5, 5, 5] if a == (o * 3, o) else [5] * 6)
    if deg[0] == 5:
        assert len(profile(D)) == 15
        crossing = [sum((bool(mask & h) and bool((63 ^ mask) & h) for h in profile(D).values())) for mask in range(64) if 2 <= mask.bit_count() <= 4]
        assert min(crossing) == 8
    M = Matrix(canonical(D))
    assert M.rank() == 5 and (M * Matrix([-1, 1, 1, -1, 1, -1])).is_zero_matrix
    assert engine.call(M)['rank'] == 5
    L = [[i for i in range(6) if h >> i & 1] for h in profile(D).values()]
    steps = plan(deg, L, list(range(6)))
    counts = [0] * 7
    systems = {}
    hits = []
    explore(P, D[:2], steps, counts, systems, hits, [])
    assert len(hits) == 96 and 5 in systems.values()
    # Check that the actual input support, up to column signs, was recovered.
    wanted = sorted((normalized_column(v) for v in D[2:]))

    def lookup(tag):
        i, j, t = tag
        return next((v for v, k in P.options(i, j) if k == tag))
    assert any((sorted((normalized_column(lookup(k)) for k in h)) == wanted for h in hits))
    print('positive', P.calls, counts, len(hits), len(systems), flush=True)
    for m, r in systems.items():
        assert engine.call(Matrix(m))['rank'] == r
    return counts


def four_controls(engine):
    old = read('../campaign14/curves.json.gz')[1]
    total = 0
    for r in old:
        if r[2] != 'tested' or not r[-1]:
            continue
        g = fl.fmpq_mpoly(r[1], R)
        W, V = pair(r[0])
        L = four(W) + four(V)
        catalog = dict(transforms(L, range(10)))
        P = Field(g, L)
        # Compare these positive controls directly with no modular keys.
        P.pt = None
        A, B = (P.column(W), P.column(V))
        for tag1, tag2 in r[-1]:
            D = [A, B, P.column(catalog[tuple(tag1)]), P.column(catalog[tuple(tag2)])]
            L4 = [[i for i in range(4) if h >> i & 1] for h in profile(D).values()]
            steps = plan(list(map(len, D)), L4, list(range(4)))
            systems = {}
            hits = []
            explore(P, D[:2], steps, [0] * 5, systems, hits, [])
            assert hits and 3 in systems.values()
            for m, rank in systems.items():
                assert engine.call(Matrix(m))['rank'] == rank
            total += 1
    assert total == 18
    print('recovered all', total, 'four-column controls without modular filters')
    return total


def five_control(engine):
    # The odd four-cycle on the first four labels merges the last two faces.
    S = [I, O, U, (-o, o), X, (x + o, o - x)]
    for i, j in enumerate([3, 2, 0, 1, 5]):
        a, b = S[i]
        assert not det((a + b, b - a), S[j])
    words = [S[:i] + S[i + 1:] for i in range(6)]
    P = Field(y - x * x, sum(map(four, words), []))
    D = [P.column(w) for w in words]
    assert D[4] == {i: -v for i, v in D[5].items()}
    assert list(map(len, D)) == [5, 5, 5, 5, 4, 4]
    L = [[i for i in range(5) if h >> i & 1] for h in profile(D[:5]).values()]
    assert len(closure(L, [4])) == 5
    M = Matrix(canonical(D[:5]))
    assert M.rank() == engine.call(M)['rank'] == 4
    assert (M * Matrix([1, -1, 1, -1, 2])).is_zero_matrix
    print('five-word example of rank four with one algebraic face')
    return [list(map(int, r)) for r in M.tolist()]


def main(generate):
    save = 'controls.json.gz'
    native = Engine(None if generate else read(save)[0])
    rows = [control(a, native) for a in [(o * 3, o), (x + y + o, o)]]
    rows.append(four_controls(native))
    rows.append(five_control(native))
    assert native.used == set(native.records)
    out = [native.records, rows]
    if generate:
        record(save, out)
    else:
        assert out == read(save)

if __name__ == '__main__':
    main(sys.argv[1:] == ['--generate'])
