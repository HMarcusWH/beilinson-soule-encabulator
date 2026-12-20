"""Find a two-row recovery order, preferring short pairs with a rational compositum."""
from shapes import *


def plan(L, w, s):
    k = 6 - s
    V = list(map(set, masks(L)))
    G = []
    for a, b in combinations(range(k, 6), 2):
        J = V[a] & V[b]
        assert len(J) <= 1
        easy = False
        if J:
            i, = J
            easy = w[a] >= 0 and w[a] != i or (w[b] >= 0 and w[b] != i) or min(w[a], w[b]) >= 0
        U = V[a] | V[b]
        W = [a, b]
        t = []
        while len(W) < 6:
            poss = [(i >= k, len(V[i] & U), i) for i in N if i not in W and len(V[i] & U) >= 2]
            if not poss:
                break
            typ, n, j = max(poss)
            t.append((typ, n))
            W.append(j)
            U |= V[j]
        if len(W) == 6:
            G.append((easy, bool(J), t, W))
    if G:
        easy, shared, t, W = max(G)
        return ('rational' if easy else 'linked' if shared else 'free', W)
    return ('none', [])


def group(L, w, s):
    if weight(L, s)[0]:
        V = masks(L)
        S = set().union(*(set(v) for v in V[:6 - s]))
        H = set(range(6 - s, 6))
        for _ in range(s):
            j = next((i for i in H if len(S & set(V[i])) >= 2), None)
            if j is None:
                break
            S.update(V[j])
            H.remove(j)
        if not H:
            return ('ordinary', [])
    return plan(L, w, s)
