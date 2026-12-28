"""Run python3 -IB roadmap/cyclic_frames.py [--engine /path/to/RE2].

Exact matrix conventions from elliptic_hessian.py. Here the coefficients
also have to control directions with multiplicities, after changing frames.
Exhaust all nonexceptional patterns of vanishing directions.
"""
import argparse
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

SF = runpy.run_path(str(Path(__file__).with_name("split_fillings.py")))
sign = SF["parity"]

# Encode (a+b*zeta)/3.
O = (0, 0)
E = (3, 0)
Z = (0, 3)
PH = (E, Z, (-3, -3))
L = (2, 1)  # 1/(1-zeta)
B = tuple(tuple(((-1, 1) if i == j else (-1, -2)) for j in range(3)) for i in range(3))
A = tuple(row + (O,) for row in B) + ((L, L, L, E),)


def dot(row, col):
    x = y = 0
    for (a, b), (c, d) in zip(row, col, strict=True):
        x += a * c - b * d
        y += a * d + b * c - b * d
    assert x % 3 == y % 3 == 0
    return (x // 3, y // 3)


def mul(g, h):
    cols = list(zip(*h, strict=True))
    return tuple(tuple(dot(row, col) for col in cols) for row in g)


def perm(p, scales=None):
    if scales is None:
        scales = [E] * len(p)
    return tuple(tuple(scales[i] if p[i] == j else O for j in range(len(p))) for i in range(len(p)))


def negate(m):
    return tuple(tuple((-a, -b) for a, b in row) for row in m)


def generated(n, gens, N):
    g = perm(range(n))
    todo = [g]
    chars = {g: 1}
    for v in todo:
        for h, s in gens:
            r = mul(v, h)
            if r not in chars:
                todo.append(r)
                assert len(todo) <= N
                chars[r] = s * chars[v]
            assert chars[r] == s * chars[v]
    assert len(chars) == N
    return chars


def three():
    U = {perm(p, s): sign(p) for p in permutations(range(3)) for s in product(PH, repeat=3)}
    I = perm(range(3))
    D = perm(range(3), (E, Z, PH[2]))
    G = generated(
        3,
        [(perm((1, 0, 2)), -1), (perm((1, 2, 0)), 1), (perm(range(3), (Z, E, E)), 1), (B, 1)],
        1296,
    )
    U.update({negate(h): -s for h, s in U.items()})
    assert all(G[h] == s for h, s in U.items())
    assert mul(mul(B, B), B) == I and U[mul(mul(mul(B, B), D), B)] == 1
    # Double switch with the opposite ordering within every row gives B^2.
    assert mul(B, B) == tuple(tuple((a - b, -b) for a, b in row) for row in B)
    # Every two different unmarked classes are joined by a single B step.
    all_moves = {mul(mul(perm(range(3), s), B), g) for s in product(PH, repeat=3) for g in U}
    assert set(G) - set(U) == all_moves
    return G, U


def canonical(g):
    cols = tuple(zip(*g, strict=True))
    return tuple(sorted(cols)), sign(cols)


def orbit4():
    G = generated(4, [(perm((1, 0, 2, 3)), 1), (perm((1, 2, 3, 0)), 1), (A, 1)], 576)
    assert mul(mul(A, A), A) == perm(range(4))
    return list(G)


def form(col):
    row = col[:3]
    if not any(t != O for t in row):
        return "zero"
    k = next(t for t in row if t != O)
    a, b = k
    # After multiplication by tau = 1-zeta, a single-entry column
    # has a unit times tau. For three entries it has units.
    assert a * a - a * b + b * b == (9 if O in row else 3)
    assert row.count(O) in (0, 2)
    assert (a+b) % 3 == 0
    coeff = [dot([k], [s]) for s in PH]
    return "".join("-" if t == O else str(coeff.index(t)) for t in row)

def lift_ranks(mod):
    # Solve the signed coefficient problem in the right S4 cosets.
    group = orbit4()
    labels = sorted({canonical(g)[0] for g in group})
    assert len(labels) == 24

    def index(g):
        q, s = canonical(g)
        return labels.index(q), s

    relations = set()
    for g in group:
        a = mul(g, A)
        for eq in [(g, negate(g)), (g, a, mul(a, A))]:
            r = [0] * len(labels)
            for h in eq:
                i, s = index(h)
                r[i] += s
            relations.add(tuple(r))

    eye = perm(range(4))
    keep = {index(g)[0] for g in [eye, negate(eye), A, negate(A)]}
    assert len(keep) == 4
    cols = {c for g in group for c in zip(*g, strict=True)}
    assert cols == {tuple((-x, -y) for x, y in c) for c in cols}
    counts = Counter(form(c) for c in cols)
    assert counts.pop("zero") == 2
    assert all(n % 2 == 0 for n in counts.values())
    counts = Counter({k: n // 2 for k, n in counts.items()})
    assert len(counts) == 11 and sum(counts.values()) == 15
    assert counts["012"] == counts["021"] == 3 and not counts["000"]

    def rank(rows):
        cols = [{j: x for j, x in enumerate(r) if x} for r in rows]
        if mod:
            return mod["rank"](cols)
        return len(cols) - sum(1 for _ in SF["cycles"](range(len(cols)), dict(enumerate(cols))))

    assert rank(sorted(relations)) == 20
    for extra in ("001", "010", "022"):
        rows = [list(r) + [0] for r in sorted(relations)]
        for i, q in enumerate(labels):
            if i not in keep and any(form(col) in ("zero", extra) for col in q):
                rows.append([int(j == i) for j in range(24)] + [0])
        for g, b in ((eye, 1), (A, -1)):
            i, s = index(g)
            rows.append([s * int(j == i) for j in range(24)] + [b])
        assert rank([r[:-1] for r in rows]) == rank(rows) == 23
        trial = counts.copy()
        del trial[extra]
        yield trial


def columns(g):
    return tuple(zip(*g, strict=True))


def frames_and_transfers(patterns):
    group, signed = three()
    frames = sorted({tuple(sorted(map(form, columns(g)))) for g in group})
    assert len(frames) == 4 and len(set().union(*frames)) == 12
    axes = tuple(sorted(map(form, columns(perm(range(3))))))
    assert {g for g in group if tuple(sorted(map(form, columns(g)))) == axes} == set(signed)
    # Directions transformed by g act on actual subgroups, up to phase and sign.
    # Their representatives are columns of group matrices, in the same scale.
    reps = {form(c): c for g in group for c in columns(g)}
    assert all(c in [tuple(dot([t], [s]) for t in reps[form(c)])
                     for s in PH + tuple((-a, -b) for a, b in PH)]
               for c in {c for g in group for c in columns(g)})
    changes = set()
    transfers = {}
    for g in group:
        ray = {v: form(tuple(dot(row, c) for row in g)) for v, c in reps.items()}
        image = tuple(frames.index(tuple(sorted(ray[v] for v in f))) for f in frames)
        changes.add(image)
        a = frames.index(tuple(sorted(ray[v] for v in axes)))
        b = frames.index(tuple(sorted(ray[v] for v in map(form, columns(B)))))
        key = tuple(sorted((a, b)))
        for p in patterns:
            powers = tuple(sorted((ray[k], v) for k, v in p.items()))
            transfers.setdefault(key, set()).add(powers)
    assert len(changes) == 12
    assert all(sign(h) == 1 for h in changes)
    swaps = [perm(p) for p in permutations(range(3)) if sign(p) == -1]
    assert all(all(tuple(sorted(map(form, columns(mul(g, u))))) ==
                   tuple(sorted(map(form, columns(u)))) for u in group)
               for g in swaps)
    return frames, transfers


def local_tests(frames, transfers):
    # List the bad directions at a character. A mixed set consists of one
    # axis and three phase rows with a single fixed ratio at the other slots.
    cases = {frozenset()}
    for f in frames:
        for n in (1, 2):
            cases.update(map(frozenset, combinations(f, n)))
    for i, a in enumerate(("0--", "-0-", "--0")):
        j, k = (u for u in range(3) if u != i)
        for r in range(3):
            mixed = {x for f in frames for x in f
                     if "-" not in x and (int(x[j]) - int(x[k])) % 3 == r}
            cases.add(frozenset(mixed | {a}))
    checks = 0
    for bad in sorted(cases, key=sorted):
        for (i, j), rules in transfers.items():
            direct = bad.intersection(frames[i] + frames[j])
            required = [direct] if len(bad) != 2 or direct else [{x} for x in bad]
            for want in required:
                assert any(Counter({x: n for x, n in rule if x in bad}) ==
                           Counter(want) for rule in rules)
                checks += 1
    assert len(transfers) == 6 and len(cases) == 34
    return len(cases), checks


def noncyclic():
    """Exact doubling and incidence test of CYCLIC-FRAMES section 7."""
    from fractions import Fraction as Q

    def line(c):
        return -12*c**2, -8*c**3, c**4+18*c**2-23

    # After clearing the displayed powers of c by cancellation, the
    # identities have separate degrees at most six in x and four in c.
    for c, x in product(range(1, 6), range(7)):
        a, b, d = line(c)
        u = Q(3*x*x-1, 2*c)
        X = u**2-2*x
        Y = u*(x-X)-c
        f = x**3-x+1-c*c
        assert a*X+b*Y+d == 9*f*(3*x**3-3*x-3-c*c)
        assert 4*c*c*X-(3*x*x+(c*c-9)*x+1) == 9*x*f
    for c in (1, 2, 3):
        assert 4-27*(1-c*c)**2 != 0
        t = Q(c*c-9, 3)
        assert t**3-t+1-c*c != 0
    (a, b, c), (d, e, f), (g, h, i) = map(line, (1, 2, 3))
    det = a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)
    assert det == -41664
    return det


def check(mod=None):
    patterns = list(lift_ranks(mod))
    return local_tests(*frames_and_transfers(patterns)), noncyclic()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", type=Path)
    args = ap.parse_args()
    print(check(SF["engine"](args.engine) if args.engine else None))
