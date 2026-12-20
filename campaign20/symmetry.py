"""Close a five-word prefix by face matching or a quadratic involution."""
from multiple import pair, poly, orbit, I, O, U, y, eq
from finish import rational, recover, omit, cross
from links import subst, subpair
from complete import same


def get(path):
    W = list(pair(1))
    v = [1, -1]
    for sel, h in path:
        (a, b, c), (r, s, d) = sel[:2]
        W.append([I, O, U, (poly(a), poly(b)), orbit((poly(r), poly(s)))[h][:2]])
        v.append(-c)
    return (W, v)


def action(g, W, v):
    # Exchange each possible deleted position with the last one.
    for slot in (4, 3, 2, 1, 0):
        A = list(W[0])
        A[slot], A[4] = (A[4], A[slot])
        r, s = [cross(*A[:3], u) for u in A[3:]]
        H = subst(g, r, s, *g.degrees())
        factors = [h for h, m in H.factor()[1] if not subst(h, r, s, *h.degrees()) % g]
        h, = factors
        if h.degrees()[1] != 2:
            continue
        # The second root over the fixed first coordinate.
        a = h.derivative(1).derivative(1) / 2
        t = subpair((y * a - h.derivative(1), a), r, s)
        assert t[1] % g and (not eq(t, s, g)) and (not subst(h, r, t, *h.degrees()) % g)
        X, Y = (subpair(r, r, t), subpair(s, r, t))
        assert all((z[1] % g for z in [X, Y])) and (not subst(g, X, Y, *g.degrees()) % g)
        assert eq(subpair(r, X, Y), r, g) and eq(subpair(s, X, Y), t, g)
        L = [w[:3] + [subpair(b, X, Y) for b in w[3:]] for w in W]
        images = [0, 1, 3, 2, 4]
        if all((same(w, W[j], g) == v[i] * v[j] for i, (w, j) in enumerate(zip(L, images)))):
            return ['involution', slot, str(h), [str(a) for a in X + Y]]
    raise AssertionError(str(g))


def close(entry):
    f, path = entry
    W, v = get(path)
    if f:
        g = poly(f)
        return ['rational'] if rational(g) else action(g, W, v)
    for index, S in enumerate(recover(None, W, 0, 1)):
        answer = [0] * 5
        for n in range(6):
            w = omit(S, n)
            for i, V in enumerate(W):
                sign = same(w, V, None)
                if sign:
                    answer[i] += (-1) ** n * sign
                    break
        if answer == v or answer == [-t for t in v]:
            return ['five faces', index, answer]
    raise AssertionError('no five-face match')
