"""Variable covectors on a two-step elliptic torus in FLAG-OVERLAPS.md.

    .venv/bin/python -IB roadmap/overlap_covectors.py --engine ../Riemann-Encabulator-2

Compute integral determinants, then check separability, kernel rank and
disjointness by good reduction. Test transport and a nonzero doubling defect.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys
from flint import fmpz_poly, nmod_mat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from overlap_curve import P, CUBIC, poly, normalized, skip, load_engine
from source_torus import key, parity
from shared_faces import determinant

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


ZERO = fmpz_poly(), fmpz_poly()
X = fmpz_poly([0, 1])
H = X**3+17
DIAG = tuple(7**i for i in range(5))


def add(a, b, t=1):
    return a[0]+t*b[0], a[1]+t*b[1]


def mul(a, b):
    return a[0]*b[0]+H*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def total(v):
    c = ZERO
    for a in v:
        c = add(c, a)
    return c


def shear(v, t):
    w = add(total(v[:4]), v[4], -4)
    return tuple(add(a, w, t*X) for a in v)


def step(v, side):
    u = shear(v, -side)
    return shear(tuple(add(ZERO, a, b) for a, b in zip(u, DIAG)), side)


def covector(v, side):
    return shear(v, -side)[0] if side else v[4]


def columns():
    seed = 1261
    def draw():
        nonlocal seed
        seed = 48271*seed % 2147483647
        return seed % 97 + 1
    def var():
        return fmpz_poly([draw(), draw()]), fmpz_poly([draw()])
    for _ in range(16):
        # The two prescribed entries v_5 and (P^{-1} v)_1 are constant.
        a, b = (fmpz_poly([draw()]), ZERO[1]), (fmpz_poly([draw()]), ZERO[1])
        c, d, e = var(), var(), var()
        u = add(b, add(total([c, d, e]), a, -4), X)
        v = (u, add(e, u, -1), c, d, a)
        assert covector(v, 0) == a and covector(v, 1) == b
        yield v
    yield tuple(var() for _ in range(5))


BASE = tuple(columns())


@lru_cache(None)
def vertex(k):
    colour, side, crossed = k
    v = BASE[colour]
    if not crossed:
        return v
    z = step(v, side)
    assert covector(z, side) == add(ZERO, covector(v, side), 1 if side else 7**4)
    return z


@lru_cache(None)
def det(keys):
    if not keys:
        return fmpz_poly([1]), ZERO[1]
    result = ZERO
    r = len(keys)-1
    for i, k in enumerate(keys):
        result = add(result, mul(vertex(k)[r], det(skip(keys, i))), (-1)**(r+i))
    return result


@lru_cache(None)
def minor(keys):
    u, v = det(keys)
    c, d = (poly(*map(int, p.coeffs())) for p in (u, v))
    n = c*c-CUBIC*d*d
    assert n.degree() == (u*u-H*v*v).degree() >= 5
    assert n.gcd(n.derivative()).is_one() and n.gcd(d).is_one()
    return c, d, n


def holonomy():
    # The only candidate constant eigenvalues of D P D P^{-1} come from x=0.
    # Exclude every one at x=1 by exact arithmetic.
    v = [1, 1, 1, 1, -4]
    def entry(i, j):
        return DIAG[i]*sum((int(i == t)+v[t])*DIAG[t]*(int(t == j)-v[j])
                           for t in range(5))
    for a in DIAG:
        assert determinant([[entry(i, j)-int(i == j)*a*a for j in range(5)] for i in range(5)])


def check(engine=None):
    holonomy()
    counts, ranks, orders = Counter(), Counter(), Counter()
    seen, incidence = set(), []
    volume = 0
    for start in range(16):
        side = start >> 3
        for perm in permutations(range(4)):
            steps = tuple(tuple(int(j in perm[:i]) for j in range(4)) for i in range(5))
            word = tuple((start ^ sum(b << j for j, b in enumerate(p)), p) for p in steps)
            assert len(set(c for c, p in word)) == 5
            face = {key(skip(word, i)): (-1)**i for i in range(5)}
            incidence.append(face)
            sign = parity(perm)
            counts.update({f: sign*w for f, w in face.items()})
            volume += sign*determinant([[a*b for a, b in zip(p, (5, 5, 5, 10))]
                                        for p in steps[1:]])
            keys = tuple((c, side, p[3]) for c, p in word)
            # Ignore the central factors, which just rescale columns.
            full = ((16, 0, 0),)+keys
            c, d, n = minor(keys)
            assert normalized(n) not in seen
            seen.add(normalized(n))
            orders[n.degree()] += 1
            rest = [minor(skip(full, j)) for j in range(1, 6)]
            assert all(n.gcd(b).is_one() for _, _, b in rest)
            residue = [(u*d-v*c) % n for u, v, _ in rest]
            assert all(n.gcd(f).is_one() for f in residue)
            rows = [[int(f[i]) for i in range(n.degree())] for f in residue]
            assert all(nmod_mat(skip(rows, j), P).rank() == 4 for j in range(5))
            # The signed minor relation comes from the two transported covectors.
            z = poly()
            for j, (k, f) in enumerate(zip(keys, residue)):
                h, g = covector(vertex(k), side)
                assert g.is_zero() and h.degree() == 0
                z += f*((-1)**j*int(h[0]) % P)
            assert z.is_zero()
            ranks[nmod_mat(rows, P).rank()] += 1
    assert len(incidence) == 384 and len(counts) == 960 and not any(counts.values())
    if engine:
        assert engine.rank(incidence) == len(incidence)-1
    assert volume == 480000 and ranks == {4: 384}
    return len(seen), len(counts), volume, (2**4-2)*volume, dict(orders)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    path = parser.parse_args().engine
    print("determinants, faces, volume, defect, orders", check(load_engine(path) if path else None))
