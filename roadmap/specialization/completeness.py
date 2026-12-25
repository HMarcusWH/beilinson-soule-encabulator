"""Independent completeness check of the fan, without gfan's traversal.

For every integer w in a box, decide directly whether in_w(I) has points in the torus (its saturation
by abcuvw is not the unit ideal), using gfan _initialforms for in_w(I) and SymPy for the saturation.
Then check:  torus points  <=>  w lies in the relative interior of a listed cone, and the zero set
{j : <w, e_j> = 0} of that w is one of the listed (cone, Z) strata.
"""
import itertools
import json
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import strata as ST  # noqa: E402
import analyze as AN  # noqa: E402
import rigour as RG  # noqa: E402


def in_relint(w, R):
    """w = sum lam_i r_i with all lam_i > 0 (rays linearly independent: simplicial fan)."""
    if not R:
        return all(x == 0 for x in w)
    M = sp.Matrix([list(r) for r in R]).T
    sol = M.gauss_jordan_solve(sp.Matrix(w))
    try:
        lam, params = sol
    except Exception:
        return False
    if params.shape[0]:
        return False
    return all(x > 0 for x in lam)


def locate(w, rays, cones):
    hits = []
    for cone in cones:
        R = [rays[i] for i in cone]
        try:
            if in_relint(w, R):
                hits.append(cone)
        except ValueError:
            pass
    return hits


def main():
    box = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    data = json.loads((HERE / "strata.json").read_text())
    rays = [tuple(r) for r in data["rays"]]
    cones = sorted({tuple(s["cone"]) for s in data["strata"]})
    listed = {(tuple(s["cone"]), tuple(s["Z"])) for s in data["strata"]}
    bad = []
    n_in = 0
    for w in itertools.product(range(-box, box + 1), repeat=6):
        gens = AN.ideal_gens(ST.initial_ideal(w))
        torus = RG.saturated_gb(gens) != [1]
        hits = locate(w, rays, cones)
        if torus:
            n_in += 1
            Z = tuple(sorted(j for j, (_, _, e) in enumerate(ST.ARGS) if ST.dot(w, e) == 0))
            if len(hits) != 1 or (tuple(hits[0]), Z) not in listed:
                bad.append((w, hits, Z))
        elif hits:
            bad.append((w, hits, "no torus points"))
    report = {"box": box, "points": (2 * box + 1) ** 6, "in_tropical_variety": n_in, "mismatches": bad[:20],
              "n_mismatches": len(bad)}
    (HERE / f"completeness-box{box}.json").write_text(json.dumps(report) + "\n")
    print(json.dumps(report))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
