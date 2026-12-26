"""Rebuild SUMS.md. The gap is only modulo explicit fixed-sum five-cube fillings.

Use --engine to certify ranks, --generate PATH to store a new odd replay.
Run with assertions enabled, as in .venv/bin/python -B roadmap/elliptic_sums.py.
"""
import argparse
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat

import encabulator


def parity(seq):
    return (-1)**sum(x > y for x, y in combinations(seq, 2))


def templates(points, centres, mod):
    for s in centres:
        pairs = [(x, mod(s-x)) for x in points if x < mod(s-x) and mod(s-x) in points]
        for triple in combinations(pairs, 3):
            yield s, triple


def exterior(triple):
    """Expand a wedge of three distinct orbit differences in sorted basis."""
    col = Counter()
    for bits in product(range(2), repeat=3):
        q = tuple(pair[i] for pair, i in zip(triple, bits, strict=True))
        col[tuple(sorted(q))] += (-1)**sum(bits)*parity(q)
    return col


def component(triple):
    """First of the three cyclic C columns using (6)."""
    (t, u), (a, b), (c, d) = triple
    return Counter({(t, a, c, d): 1, (t, b, c, d): -1,
                    (u, a, c, d): -1, (u, b, c, d): 1})


def clean(d):
    return {k: v for k, v in d.items() if v}


def boundary(column, mod):
    """Direct T and F parts of dC, including triple identifications (3)."""
    top, low = Counter(), Counter()
    for (a, b, x, y), v in column.items():
        marks = a, b, x, y
        assert len(set(marks)) == 4
        for i in range(4):
            q = marks[:i]+marks[i+1:]
            coef = v * (-1)**i * parity(q)
            ordered = tuple(sorted(q))
            if i < 2:
                t, other = marks[1-i], marks[i]
                partner = min(other, mod(x+y-other))
                top[(t, partner), ordered] -= coef
            else:
                # The three choices of two marked roots agree.
                top[(), ordered] -= coef
                low[mod(a+b-marks[i]), ordered] += coef
    return clean(top), clean(low)


def check_cube(triple, mod):
    # Compare (8) after cancelling the two J faces, with its cyclic parameters.
    col = exterior(triple)
    parts = [component(triple[i:]+triple[:i]) for i in range(3)]
    for p in parts:
        top, _ = boundary(p, mod)
        assert top == {((), row): v for row, v in col.items()}
    for i in range(3):
        (t, u), (a, b), (c, d) = triple[i:]+triple[:i]
        five = Counter()
        for z, sign in ((t, 1), (u, -1)):
            for p, q, r, s in ((a, b, c, d), (c, d, a, b)):
                five[z, p, r, s] += 2*sign
                five[z, q, r, s] -= 2*sign
        expected = Counter()
        for j, k in ((i, 2), ((i+2) % 3, -2)):
            for (p, q, r, s), v in parts[j].items():
                if p in (t, u):
                    expected[p, q, r, s] += k*v
                else:
                    expected[q, p, r, s] -= k*v
        assert five == expected and boundary(five, mod) == ({}, {})


def matrices(points, centres, mod, odd):
    """J is the boundary, S the two differences per triple, after optional projection."""
    blocks = list(templates(points, centres, mod))
    columns, fillings = [], []
    for s, triple in blocks:
        check_cube(triple, mod)
        col = exterior(triple)
        if odd:
            reversed_pairs = [tuple(mod(-x) for x in pair) for pair in triple]
            pairs = [tuple(sorted(pair)) for pair in reversed_pairs]
            dest = mod(-s), tuple(sorted(pairs))
            assert dest in blocks
            sign = parity(pairs)
            for pair in reversed_pairs:
                sign *= parity(pair)
            if dest < (s, triple):
                continue
            if dest == (s, triple):
                assert pairs == list(triple) and sign == -1
            else:
                for k, v in exterior(dest[1]).items():
                    col[k] -= sign*v
        columns.extend([col]*3)
        base = len(columns)-3
        fillings.extend([{base: 2, base+2: -2}, {base+1: 2, base: -2}])
    rows = list(combinations(points, 3))
    J = [[col[t] for col in columns] for t in rows]
    S = [[col.get(i, 0) for col in fillings] for i in range(len(columns))]
    return J, S


def graph_check():
    """Check the orbit labels for the loops from PARITY §7."""
    def mult(a, b):
        p, q, r, s = a
        u, v, w, z = b
        return p*u+q*w, p*v+q*z, r*u+s*w, r*v+s*z

    def inv(a):
        p, q, r, s = a
        assert p*s-q*r == 1
        return s, -q, -r, p

    def shear(n):
        return 1, 0, n, 1

    P, Q = (0, -1, 1, 1), (0, -1, 1, -1)
    x = y = shear(0)
    labels = []
    for j in range(6):
        if j == 3:
            assert x == (-1, 0, 0, -1) and y == shear(0)
        labels.append(mult(y, inv(x)))
        x, y = mult(x, P), mult(y, Q)
    assert x == y == shear(0)
    assert labels == [shear(0), shear(2), (-1, -2, 0, -1),
                      (-1, 0, 0, -1), (-1, 0, -2, -1), (1, 2, 0, 1)]
    counts = Counter()
    for n in range(1, 33):
        for r in labels:
            a = mult(shear(10*n), r)
            for u, v in ((a, inv(a)), (inv(a), a)):
                triple = u, u, v
                for i in range(3):
                    counts[triple[i:]+triple[:i]] += 1
    for n in range(1, 33):
        a = shear(10*n+2)
        assert counts[a, a, inv(a)] == 1
    print("graph: 32 separating labels")


def nine_sum_vector(odd=True):
    """Expand SUMS (4) independently as a Laurent polynomial in T,X1,X2,X3."""
    from itertools import permutations
    poly = Counter()
    for perm in permutations((1, 2, 3)):
        for signs in product((-1, 1), repeat=3):
            exp = tuple(2+i*j for i, j in zip(perm, signs, strict=True))
            poly[-4, *exp] += parity(perm)*signs[0]*signs[1]*signs[2]
    for mask in product((0, 1), repeat=3):
        tmp = Counter()
        for (s, a, b, c), v in poly.items():
            tmp[s+1, a, b, c] += v
            tmp[s, a-mask[0], b-mask[1], c-mask[2]] -= v
        poly = clean(tmp)
    assert {s for s, *xyz in poly} == set(range(-4, 5))
    assert all(-5 <= i <= 5 for key in poly for i in key[1:])
    assert all(poly.get(tuple(-i for i in key)) == -v for key, v in poly.items())
    vector, expanded = [], Counter()
    for s, triple in templates(range(-5, 6), range(-4, 5), int):
        a, b, c = (pair[0] for pair in triple)
        value = poly.get((s, a, b, c), 0)
        for t, coeff in exterior(triple).items():
            for perm in permutations(t):
                expanded[s, *perm] += parity(perm)*value*coeff
        if not odd or s <= 0:
            vector.extend((value, 0, 0))
    assert clean(expanded) == poly
    return vector


def f_boundary(chain):
    """DEFECT §2. The differential on F is negative alternating deletion."""
    out = Counter()
    for (t, marks), v in chain.items():
        for i in range(len(marks)):
            out[t, marks[:i]+marks[i+1:]] -= (-1)**i*v
    return clean(out)


def nine_sum_cycle():
    """Return the full first-slot C chain and its odd F correction (DEFECT §3)."""
    vector = nine_sum_vector(odd=False)
    blocks = templates(range(-5, 6), range(-4, 5), int)
    chain = Counter()
    for (_, triple), v in zip(blocks, vector[::3], strict=True):
        for (a, b, x, y), w in component(triple).items():
            # The last pair already has x < y. Sort the two roots separately.
            chain[min(a, b), max(a, b), x, y] += parity((a, b))*w*v
    chain = clean(chain)
    top, low = boundary(chain, int)
    assert not top and low and not f_boundary(low)
    # Cone at the inversion-fixed mark 0. Prepending it twice gives zero.
    correction = {(t, tuple(sorted((0,)+s))): parity((0,)+s)*v
                  for (t, s), v in low.items() if 0 not in s}
    assert f_boundary(correction) == {k: -v for k, v in low.items()}
    # Under inversion both C pairs reverse, as does the four-mark list in F.
    assert all(chain[-b, -a, -y, -x] == -v for (a, b, x, y), v in chain.items())
    assert all(correction[-t, tuple(-i for i in reversed(s))] == -v
               for (t, s), v in correction.items())
    return chain, correction


def certify(J, S, ranks, folder):
    """Replay the actual files before publishing a new directory."""
    def compare(result):
        if not result["checked"] or (result["rank_J"], result["rank_S"], result["gap"]) != ranks:
            raise ValueError(f"Encabulator disagrees with FLINT, expected {ranks}")

    if folder is None:
        compare(encabulator.gap(J, S, len(J[0])))
        return
    if folder.exists():
        raise FileExistsError(folder)
    folder.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=folder.parent) as tmp:
        j, s, gap = (Path(tmp, name + ".json") for name in ("J", "S", "gap"))
        compare(encabulator.gap(J, S, len(J[0]), folder=tmp, out=gap))
        for path, matrix in ((j, J), (s, S)):
            if path.read_bytes() != encabulator.sparse(matrix, len(matrix[0]))[0] + b"\n":
                raise ValueError(f"Generated {path.name} differs from the computed matrix")
        if not gap.is_file() or not gap.stat().st_size:
            raise ValueError("Missing or empty gap.json")
        replay = encabulator.check(gap, j, s)
        if not replay["checked"] or replay["kind"] != "gap" or replay["replay"]["gap"] != ranks[2]:
            raise ValueError("Generated gap.json failed replay")
        folder.mkdir(exist_ok=False)
        for path in (j, s, gap):
            path.rename(folder / path.name)


def run(points, centres, mod, title, engine=False, folder=None, odd=False):
    J, S = matrices(points, centres, mod, odd)
    j, s = fmpz_mat(J), fmpz_mat(S)
    assert j*s == fmpz_mat(j.nrows(), s.ncols())
    rank_j, rank_s = j.rank(), s.rank()
    gap = j.ncols()-rank_j-rank_s
    assert rank_s == s.ncols()
    if odd:
        if gap != 1:
            raise ValueError(f"Expected Z9-odd gap 1, got {gap}")
        nine_sum_cycle()
        witness = fmpz_mat([[v] for v in nine_sum_vector()])
        assert j*witness == fmpz_mat(j.nrows(), 1)
        assert fmpz_mat([a+b for a, b in zip(S, witness.tolist(), strict=True)]).rank() == rank_s+1
    if engine or folder is not None:
        certify(J, S, (rank_j, rank_s, gap), folder)
    if odd and folder is None:
        stored = Path(__file__).parent / "evidence" / "odd-sums"
        for name, a in (("J", J), ("S", S)):
            assert (stored/(name+".json")).read_bytes() == encabulator.sparse(a, len(a[0]))[0]+b"\n"
    print(f"{title} rows={len(J)} columns={j.ncols()} rank_J={rank_j} rank_S={rank_s} gap={gap}")
    return gap


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", action="store_true")
    parser.add_argument("--generate", type=Path)
    args = parser.parse_args(argv)
    graph_check()
    for n in (6, 7, 8, 9):
        run(range(n), range(n), lambda a: a % n, f"C{n}", args.engine)
    for r in (3, 4):
        gap = run(range(-5, 6), range(-r, r+1), int, f"Z{2*r+1}", args.engine)
        assert gap == r-3
    run(range(-5, 6), range(-4, 5), int, "Z9-odd", args.engine, args.generate, odd=True)


if __name__ == "__main__":
    main()
