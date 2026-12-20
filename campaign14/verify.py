"""Independent verifier for the pure five-word certificates. No search module imports."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import gzip, json
from flint import fmpq as Q, fmpq_poly as P
here = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError('Assertions required')


def symbol(n, d):
    assert n and d and (n != d)
    u = n.gcd(d)
    n, d = (n // u, d // u)

    def normalized(a, b):
        x = b.leading_coefficient()
        return (tuple(((int(k.p), int(k.q)) for k in (a / x).coeffs())), tuple(((int(k.p), int(k.q)) for k in (b / x).coeffs())))
    representatives = {}
    for a, b, h in [(n, d, 1), (d, n, -1), (d - n, d, -1), (d, d - n, 1), (n, n - d, -1), (n - d, n, 1)]:
        k = normalized(a, b)
        if k in representatives and representatives[k] != h:
            return (None, 0)
        representatives[k] = h
    k = min(representatives)
    return (k, representatives[k])


@lru_cache(120000)
def column(word):
    L = [(P([Q(x), Q(y)]), P([Q(z), Q(t)])) for x, y, z, t in word]
    assert len(L) == 5

    def det(i, j):
        a, b = L[i]
        c, d = L[j]
        return a * d - b * c
    assert all((det(i, j) for i in range(5) for j in range(i)))
    m = [i for i, (a, b) in enumerate(L) if a[1] or b[1]]
    assert len(m) <= 3 and all((L[i][0][0] * L[i][1][1] != L[i][0][1] * L[i][1][0] for i in m))
    # Check slopes independently in both projective fibers.
    for e in [0, 1]:
        labels = set()
        for i, (a, b) in enumerate(L):
            j = e if i in m else 0
            assert a[j] or b[j]
            labels.add(str(a[j] / b[j]) if b[j] else 'inf')
        assert 3 <= len(labels) <= 4
    out = Counter()
    for i in range(5):
        a, b, c, d = [j for j in range(5) if i != j]
        k, h = symbol(det(a, c) * det(b, d), det(a, d) * det(b, c))
        out[k] += h * (-1) ** i
    return tuple(((k, h) for k, h in out.items() if h))


@lru_cache(None)
def target(s, r, scale='1'):
    s, r = (Q(s), Q(r))
    assert r not in (0, 1) and s not in (0, 1) and (r != s)
    A = (1 - s) / (1 - r)
    q = A * r
    z = P([0, Q(scale)])
    out = Counter()
    k, h = symbol(z * (z - s), A * (z - r))
    out[k] += h
    for m, i, j in [(-1, 0, 1), (-1, s, q), (1, r, 1), (-1, s, 1), (1, s, r), (1, r, q), (-1, 0, q), (1, 0, r)]:
        k, h = symbol(z - i, P([j - i]))
        out[k] += m * h
    return tuple(((k, h) for k, h in out.items() if h))


def check(goal, data):
    D = Counter()
    for s, r, c, *scale in goal:
        for k, m in target(s, r, *scale):
            D[k] -= Q(c) * m
    assert any(D.values())
    for c, w in data:
        assert Q(c)
        for k, m in column(tuple(map(tuple, w))):
            D[k] += Q(c) * m
    assert not any(D.values()), sum((bool(x) for x in D.values()))
    return len(data)

if __name__ == '__main__':
    data = json.load(gzip.open(here / 'words.json.gz'))
    total = 0
    for S, eqs in data:
        n = sum((check(*a) for a in eqs))
        total += n
        print(len(S), len(eqs), n, 'terms', flush=True)
    import copy
    for j in range(4):
        goal, C = copy.deepcopy(data[0][1][0])
        if j == 0:
            C.pop()
        if j == 1:
            C[0][0] = str(-Q(C[0][0]))
        if j == 2:
            C[0][1][0] = C[0][1][1]
        if j == 3:
            goal[0][0] = goal[0][1]
        try:
            check(goal, C)
        except AssertionError:
            pass
        else:
            raise AssertionError('mutation accepted')
    print(total, 'terms checked, four mutations rejected')
