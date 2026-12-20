"""Generate candidate completions from two boundary rows. Inspect a forced third match."""
from itertools import combinations
from pairs import I, O, U, X, Y, o, y, comparisons, factors, four, orbit


def transforms(L, ids):
    for i, j in combinations(ids, 2):
        a, b = L[i]
        for k, (u, v, t) in enumerate(orbit(L[j])):
            if a * v == b * u:
                continue
            yield ((i, j, k), [I, O, U, L[i], (u, v)])


def pair(t):
    return ([I, O, U, X, Y], [I, O, U, X, [(o - y, o), (o, o - y)][t]])


def scan(t, same):
    W, V = pair(t)
    L = four(W) + four(V)
    p, e = comparisons(L)
    bad = {q for a, b in L for k in (a, b, a - b) for q in factors(k)}
    extra = set()
    generics = []
    trials = 0
    for tag, T in transforms(L, [0, 1, 2, 5, 6, 7]):
        trials += 1
        i, j, h = tag
        good = True
        for a, b in four(T)[:3]:
            for k in [0, 1, 2, 5, 6, 7]:
                if k == i or k == j:
                    continue
                for u, v, s in orbit(L[k]):
                    d = a * v - b * u
                    if not d:
                        good = False
                    else:
                        extra.update(factors(d))
        if not good:
            assert same(T, W, None) or same(T, V, None)
            generics.append(tag)
    assert trials == 90
    extra -= set(e) | bad
    assert (len(e), len(extra), len(generics)) == (129, 1233, 6)
    return set(e) | extra
