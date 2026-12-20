"""Necessary projection factors for the six-vertex simple matchings."""
from star import chart, four, det, twist, fac, poly, edges, T, combinations, lru_cache, union, conditions, profiles, Counter, R, x, y, z, sig, norm, orbit
from multiprocessing import get_context
import os, json


def forbid(b, t):
    W = chart(b, t)
    V = [four(w) for w in W]
    old = V[0] + V[1][:4]
    new = [u[:3] for u in V[2:]]
    bad = set()
    for L in new:
        for i, j in combinations(range(len(old + L)), 2):
            if i >= len(old) or j >= len(old) or L is new[0]:
                a, c = ((old + L)[i], (old + L)[j])
                for h in range(6):
                    d = det(a, twist(h, c))
                    assert d
                    bad.update(fac(d))
    return bad


def clauses(E):
    return [D for D in E.values()] + [{(e, p, q, h): M for e, D in E.items() if i in e for (p, q, h), M in D.items() if (p, q)[e.index(i)] == a} for i in T for a in range(3)]


def prepare(b, t):
    E, bad = conditions(b, t)
    bad |= forbid(b, t)
    C = [M - bad for D in clauses(E) if (M := union(D)) is not None]
    assert C
    C.sort(key=lambda m: (len(m), sorted(m)))
    return (E, bad, C)


@lru_cache(90000)
def resultant(f, g, i):
    a = poly(f).resultant(poly(g), i)
    assert a
    return a


def first(b, t):
    E, bad, C = prepare(b, t)
    common = set.intersection(*C)
    assert all((sum((a > 0 for a in poly(f).degrees())) < 2 for f in common))
    live = []
    ex = Counter()
    for f in sorted(C[0] - common):
        d = poly(f).degrees()
        if sum((a > 0 for a in d)) < 2:
            continue
        L = [M for M in C if f not in M]
        i = min((j for j in (2, 1) if d[j] > 0))
        ex['first'] += 1
        ex['pairs'] += len(L[0])
        factors0 = set()
        for g in sorted(L[0]):
            factors0.update(fac(resultant(f, g, i)))
        H = {h for h in factors0 - bad if sum((n > 0 for n in poly(h).degrees())) == 2}
        ex['project'] += len(H)
        for M in L[1:]:
            if not H:
                break
            H = {h for h in H if any((not resultant(f, g, i) % poly(h) for g in sorted(M)))}
        for h in sorted(H):
            live.append([f, i, h])
    return [b, t, dict(ex), live]


def job(args):
    return first(*args[:2])
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign15'))
from incidence import read, record, Engine
from sympy import Matrix, Rational
import flint as fl


def proof(b, t, f, i, h, native):
    # Every genuine match has a vanishing factor. Intersect the six lists
    # with the candidate projection and require a unique factor per pair.
    E, bad, C = prepare(b, t)
    forced = set()
    for M in E.values():
        hits = [(indices, g) for indices, V in M.items() for g in V if g not in bad and (g == f or not resultant(f, g, i) % poly(h))]
        assert len(hits) == 1
        forced.add(hits[0][1])
    assert len(forced) == 3
    F = list(map(poly, sorted(forced)))
    # Search for an explicit certificate of x=y after inverting x.
    J = [(j, x ** a * y ** c * z ** (s - a - c)) for s in range(5) for a in range(s + 1) for c in range(s - a + 1) for j in range(len(F))]
    target = x * x * (x - y)
    polys = [m * F[j] for j, m in J]
    L = [p.to_dict() for p in polys + [target]]
    M = Matrix([[Rational(str(p.get(key, 0))) for p in L] for key in sorted({k for p in L for k in p})])
    right = M[:, -1]
    D = M[:, :-1]
    sol, err = native.solve(D, right)
    assert err is None and D * sol == right
    H = [R.constant(0) for _ in F]
    for v, (j, m) in zip(sol, J):
        H[j] += m * fl.fmpq(int(v.p), int(v.q))
    assert sum((a * d for a, d in zip(H, F))) == target
    assert sum((a * d for a, d in zip(H[1:], F[1:]))) != target
    print('forced', D.shape, 'identity', sum((bool(v) for v in sol)), 'nonzero coefficients')
    return [sorted(forced), list(map(str, H))]


def signed_matrix(b, t):
    # Verify normalized generic row signs separately by taking actual orbits.
    W = chart(b, t)
    rows = []
    for i, w in enumerate(W):
        for j, r in enumerate(four(w)):
            for u, vec in rows:
                H = [s for a, c, s in orbit(r) if not det((a, c), u)]
                if H:
                    assert len(H) == 1
                    vec[i] += (-1) ** j * H[0]
                    break
            else:
                vec = [0] * 6
                vec[i] = (-1) ** j
                rows.append((r, vec))
    return Matrix([v for _, v in rows])


def main(generate):
    save = '../campaign20/simple.json.gz'
    native = Engine(None if generate else read(save)[0])
    out = []
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        for b, t, D, S in pool.imap(job, list(profiles())):
            out.append((b, t, D, S))
    assert len(out) == 162
    total = [sum((D[j] for b, t, D, S in out)) for j in ('first', 'pairs', 'project')]
    print('profiles', len(out), 'factors, pairs, projections', total, flush=True)
    (b, t, f, i, h), = [(b, t, f, i, h) for b, t, D, S in out for f, i, h in S]
    result = proof(b, t, f, i, h, native)
    for b, t, D, S in out + [(0, (0, 0, 0, 0), {}, [])]:
        M = signed_matrix(b, t)
        A = M[:9, :]
        v = Matrix([1, -sig(b), -1, 1, -1, 1])
        assert (A * v).is_zero_matrix
        assert native.call(A)['rank'] == 5
        assert M.rows <= 24
        assert native.call(M)['rank'] == (6 if b else 5)
        if not b:
            assert M.rows == 15 and (M * v).is_zero_matrix
    assert native.used == set(native.records)
    data = json.loads(json.dumps([native.records, out, result]))
    if generate:
        record(save, data)
    else:
        assert data == read(save)
    print('simple residuals 0, native records', len(native.records))

if __name__ == '__main__':
    main('--generate' in sys.argv)
