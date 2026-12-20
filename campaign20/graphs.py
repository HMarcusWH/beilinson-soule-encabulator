"""Connected degree-five pairings with no small cut. Return canonical growth orders."""
from itertools import permutations, combinations
from functools import lru_cache
N = range(6)
edges = list(combinations(N, 2))
triangles = [[edges.index(e) for e in combinations(t, 2)] for t in combinations(N, 3)]
relabel = [[edges.index(tuple(sorted((p[i], p[j])))) for i, j in edges] for p in permutations(N)]


def patterns():
    seen = set()

    def gen(k, d, L):
        if k == len(edges):
            if any(d) or L in seen:
                return
            if max((sum((L[e] for e in t)) for t in triangles)) > 5:
                return
            C = {tuple((L[i] for i in p)) for p in relabel}
            seen.update(C)
            yield C
            return
        i, j = edges[k]
        for c in range(d[i] if j == 5 else 0, min(3, d[i], d[j]) + 1):
            D = d.copy()
            D[i] -= c
            D[j] -= c
            yield from gen(k + 1, D, L + (c,))
    yield from gen(0, [5] * 6, ())


def plan(L):
    return tuple((tuple((L[edges.index((j, i))] for j in range(i))) for i in range(1, 6)))


def order(C):

    def weight(L):
        T = tuple(map(sum, plan(L)))
        return (min(T) >= 2, T, L)
    return max(C, key=weight)


def catalog():
    return sorted((order(C) for C in patterns()))


def code(L):
    return ''.join(map(str, L))

if __name__ == '__main__':
    for L in catalog():
        print(code(L), list(map(sum, plan(L))))
