"""Recover the extra factor, then minimize the support of a detected relation.

Replaying the signed search requires SymPy only. Regeneration enumerates a
fresh alphabet before consulting the saved lists and uses the RE2 backend.
"""
import argparse
import json
import sys
from itertools import combinations
from pathlib import Path

from sympy import Matrix, eye, zeros

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "campaign6"))
from engine import Engine, pack
from pilot import check_lift


def signed_closure(letters):
    """Include both signs of each variable, ignoring polynomial unit signs."""
    def orient(p):
        return p if p.leading_coefficient() > 0 else -p

    from pilot.pilot import x, y, z
    known = {str(p) for p in letters}
    images = {}
    for p in letters:
        for i in (x, -x):
            for j in (y, -y):
                q = orient(p.compose(i, j, z))
                if str(q) not in known:
                    images[str(q)] = q
    return letters + [images[name] for name in sorted(images)]


def enumerate_cases():
    # The archived extension is not an input to this search.
    from pilot import pilot as gen
    letters = gen.wide
    extended = signed_closure(letters)
    print("New factors from signs:", [str(p) for p in extended[len(letters):]], flush=True)
    for alphabet in (letters, extended):
        _, keys, A, B, _, relations, _ = gen.design(4, alphabet)
        yield dict(letters=list(map(str, alphabet)), symbols=keys,
                   relations=[[kind, args] for kind, args, _ in relations]), A, B


def discover(D, z):
    """Find the smallest subset whose exterior kernel pairs with z.

    Single appearances of a row rule out a relation with all coefficients
    nonzero. Any smaller support has already been tested. Only a rank
    gain after appending z certifies a useful subset.
    """
    supports = [
        frozenset(i for i, t in enumerate(D[:, j]) if t) for j in range(D.cols)
    ]
    assert all(supports[j] or not z[j] for j in range(D.cols))
    live = [j for j, s in enumerate(supports) if s]
    counts = []
    for size in range(1, 5):
        counts.append(0)
        for cols in combinations(live, size):
            if not any(z[j] for j in cols):
                continue
            counts[-1] += 1
            seen, repeated = set(), set()
            for j in cols:
                repeated.update(seen & supports[j])
                seen.update(supports[j])
            if seen != repeated:
                continue
            M = D[:, cols]
            if len(M.rref()[1]) < len(M.col_join(z[:, cols]).rref()[1]):
                return list(cols), counts
    raise AssertionError("No direction in the four-column search")


def parity_rows(D, z):
    """Find rows whose sum equals z mod 2. Carry witnesses through XOR."""
    def bits(row):
        return sum((int(x) % 2) << j for j, x in enumerate(row))

    basis = {}
    for i in range(D.rows):
        v, rows = bits(D[i, :]), 1 << i
        while v:
            j = v.bit_length() - 1
            if j not in basis:
                basis[j] = v, rows
                break
            v ^= basis[j][0]
            rows ^= basis[j][1]
    v, rows = bits(z), 0
    while v:
        a, b = basis[v.bit_length() - 1]
        v ^= a
        rows ^= b
    selected = [i for i in range(D.rows) if rows & (1 << i)]
    assert all(x % 2 == 0 for x in z - sum((D[i, :] for i in selected), zeros(1, D.cols)))
    return selected


def integers(rows):
    return Matrix([[int(t) for t in row] for row in rows])


def smith_check(M, cert):
    # Both matrices in this example have full possible rank and unit factors.
    U, V = [integers(cert[k]) for k in ("left", "right")]
    assert U * integers(cert["left_inverse"]) == eye(M.rows)
    assert V * integers(cert["right_inverse"]) == eye(M.cols)
    assert cert["diagonal"] == ["1"] * min(M.shape)
    assert U*M*V == eye(M.rows, M.cols)
    return V


def lattice(M, prior):
    if prior is None:
        from encabulator_mcp.profiles import lattice_smith, lattice_homology
        s = lattice_smith(matrix=pack(M))
        h = lattice_homology(outgoing=pack(M), incoming=s["kernel_basis"])
        assert lattice_smith(matrix=pack(M), certificate=s["certificate"]) == s
        assert lattice_homology(outgoing=pack(M), incoming=s["kernel_basis"],
                                certificate=h["certificate"]) == h
    else:
        s, h = prior["smith"], prior["homology"]
    assert s["verified"] and s["rank"] == M.rows == M.cols-1
    v = integers(s["kernel_basis"])
    assert v == smith_check(M, s["certificate"])[:, -1:]
    assert (M*v).is_zero_matrix
    assert h["verified"] and h["cycle_rank"] == h["boundary_rank"] == 1
    assert h["free_rank"] == 0 and not h["torsion"]
    smith_check(M, h["certificate"]["outgoing"])
    smith_check(v, h["certificate"]["incoming"])
    return v, dict(smith=s, homology=h)


def run(generate):
    fresh = list(enumerate_cases()) if generate else []
    evidence = json.loads((HERE / "pilot/evidence.json").read_text())
    old, new = evidence["cases"][-2:]
    ids, B = check_lift.build(old)
    ext, C = check_lift.build(new)
    for (spec, A, relations), case, matrix in zip(fresh, [old, new], [B, C]):
        assert all(spec[key] == case[key] for key in spec)
        assert relations == matrix and (A*matrix).is_zero_matrix
    assert set(ids) < set(ext)
    assert len(fresh) == (2 if generate else 0)
    inside = [ext[check_lift.parse(k)] for k in old["symbols"]]
    outside = sorted(set(range(C.rows)) - set(inside))
    assert len(inside) == 102 and len(outside) == 54
    restricted = {tuple(C[inside, j]) for j in range(C.cols) if not any(C[outside, j])}
    assert restricted == {tuple(B[:, j]) for j in range(B.cols)}

    target = old["checks"][0]
    b = check_lift.vector(B.rows, target["target"])
    ell = check_lift.vector(B.rows, target["dual_relative"])
    assert (ell.T*B).is_zero_matrix and ell.dot(b) == 1
    assert all(ell[i] == 0 for i in old["base_indices"])
    D, z = C[outside, :], ell.T*C[inside, :]
    cols, counts = discover(D, z)
    assert len(cols) == 4
    M = D[:, cols]
    rows = list(M.T.rref()[1])
    path = HERE / "search.json"
    frozen = None if generate else json.loads(path.read_text())
    engine = Engine(None if generate else frozen["linear"])
    block = M[rows, :]
    assert engine.call(block)["rank"] == 3
    v, records = lattice(block, None if generate else frozen["lattice"])
    assert (M*v).is_zero_matrix
    d = (z[:, cols]*v)[0]
    if d < 0:
        v, d = -v, -d
    assert d == 2
    parity = parity_rows(D, z)
    direction = C[inside, cols]*v
    # Return to the *original* target with old columns after dividing by 2.
    correction, obstruction = engine.solve(B, b - direction/d)
    assert obstruction is None
    lifted = zeros(C.rows, 1)
    for i, t in zip(inside, B*correction, strict=True):
        lifted[i] = t
    lifted += C[:, cols]*v/d
    assert lifted[inside, :] == b and lifted[outside, :].is_zero_matrix
    assert engine.used == set(engine.records)
    result = dict(columns=cols, weights=pack(v), rows=rows, parity=parity,
                  counts=counts, lattice=records, linear=engine.records,
                  correction=[[i, str(x)] for i, x in enumerate(correction) if x])
    if generate:
        path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    else:
        assert result == frozen
    print("PASS. Minimum detected support", cols, "with weights", list(v))
    print("PASS. Exterior kernel pairs in 2Z. Achieved 2. Original target recovered with",
          len(result["correction"]), "old columns and four new ones.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true", help="regenerate search.json using RE2")
    run(parser.parse_args().generate)
