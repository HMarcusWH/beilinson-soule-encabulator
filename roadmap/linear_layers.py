"""BS104–106. Run python3 -IB roadmap/linear_layers.py [--engine /path/to/RE2].
Solve every simultaneous singleton equation in the four-dimensional cube
source. Test an incompatible specialization and loss of rank at x=2.
"""
import argparse
from itertools import permutations
import json
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

sf = runpy.run_path(str(Path(__file__).with_name("split_fillings.py")))
# A label J is its five-bit mask. D acts along these three directions.
ACTIVE = {3: 1, 7: 2, 15: 3}
SINGLE = (1, 2, 4, 8, 16)
OTHER = [j for j in range(1, 31) if j not in SINGLE]


def diagonal(r, x, changed=False):
    return [x] + list(range(2, r)) + [r + int(changed)]


def equations(r, x, changed):
    """E maps an entry of a singleton matrix to every incident square.
    The orientation is D_left C_high - C_low D_right.
    """
    left, right = diagonal(r, x), diagonal(r, x, changed)
    E = {(a, b, u, v): {} for a in SINGLE for b in range(8)
         for u in range(r) for v in range(r)}
    faces = set()
    for a in SINGLE:
        for j in OTHER:
            if a & j != a:
                continue
            axis = 1 << (j.bit_count() - 2)
            for b in range(8):
                if b & axis:
                    continue
                faces.add((a, j, b))
                p = ACTIVE.get(j, 0)
                for u in range(r):
                    for v in range(r):
                        f = (a, j, b, u, v)
                        E[a, b | axis, u, v][f] = left[u]**p
                        E[a, b, u, v][f] = -right[v]**p
    assert len(faces) == 280
    return E


def predicted(r, x, changed, generic_only=False):
    left, right = diagonal(r, x), diagonal(r, x, changed)
    cols = []
    for a in SINGLE:
        for u in range(r):
            for v in range(r):
                if a != 16 and (left[u] != right[v] or (generic_only and u != v)):
                    continue
                cols.append({(a, b, u, v): 1 for b in range(8)})
    return cols


def certify(r, x, changed, generic_only, re2):
    E = equations(r, x, changed)
    cols = predicted(r, x, changed, generic_only)
    assert all(not sf["combine"](E, v) for v in cols)
    if re2:
        out = re2["coverage"](list(E), cols, E)
        assert out["rank_A"] == len(cols)
        return out["wanted"], out["missing"]
    count = sum(1 for _ in sf["cycles"](list(E), E))
    return count, count-len(cols)


def parity(p):
    return sf["parity"](p)


def fundamental():
    """Formal commuting D and Y on a single nondegenerate maximal flag.
    All other flags have an identity edge in every permutation.
    """
    letters = ((1, 0), (0, 1), (0, 2), (0, 3))
    z = {tuple(letters[i] for i in p): parity(p) for p in permutations(range(4))}
    out = {}
    for w, c in z.items():
        faces = [w[1:]]
        for j in range(3):
            faces.append(w[:j]+(sf["add"](w[j], w[j+1]),)+w[j+2:])
        faces.append(w[:-1])
        for j, f in enumerate(faces):
            sf["axpy"](out, {f: c}, (-1)**j)
    assert not out
    return len(z)


def check(re2=None, full=False):
    assert fundamental() == 24
    results = {}
    for r in ((3, 5, 9, 17) if full else (3, 5)):
        good = certify(r, -1, False, False, re2)
        jump = certify(r, 2, False, True, re2)
        wrong = certify(r, -1, True, False, re2)
        expect = 4*r + r*r
        assert good == (expect, 0) and jump == (expect+8, 8)
        assert wrong == (expect-4, 0)
        # Equality of linear images alone misses the determinant obstruction.
        all_bad = predicted(r, -1, True)
        assert all(not any(a == 1 and (u == r-1 or v == r-1)
                           for a, b, u, v in col) for col in all_bad)
        all_good = predicted(r, -1, False)
        assert all(any((a, 0, u, u) in col for col in all_good)
                   for a in SINGLE for u in range(r))
        results[r] = (good, jump, wrong)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine")
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check(sf["engine"](args.engine) if args.engine else None, args.full)))
