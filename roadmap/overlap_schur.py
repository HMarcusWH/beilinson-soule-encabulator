"""RE2 integral compression for the signed prism and the primitive coefficients.

    python3 -IB roadmap/overlap_schur.py --engine RE2 --solver SOLVER [--lean LEAN]

Use implementation/solver-63 at 57e603a. Only the displayed integer complexes
are submitted to the formal checker. See FLAG-OVERLAPS.md.
"""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def systems():
    # The five reoriented switches on one four-simplex. Interior faces occur twice.
    switches = [[int(i == j)-int(i == j+1) for j in range(5)] for i in range(6)]
    yield "prism", switches, [1]*6, [1, 0, 0, 0, 0, -1], True
    yield "omit terminal", switches, [1]*6, [1, 0, 0, 0, 0, 0], False
    # i, D, W in that order. The column signs are fixed by the primitive boundary.
    relations = [[-2, -3], [1, 0], [0, 1]]
    yield "two witnesses", relations, [1, 2, 3], [1, 1, -1], True
    yield "exterior square alone", relations, [1, 2, 3], [0, 0, 1], False


def check(engine, solver, lean=None):
    spec = spec_from_file_location("composition", engine/"companions/discovery/composition.py")
    c = module_from_spec(spec)
    spec.loader.exec_module(c)
    native = c.backend(solver.resolve())
    for name, matrix, quotient, target, inside in systems():
        n = len(matrix[0])
        assert all(sum(a*b for a, b in zip(quotient, col)) == 0 for col in zip(*matrix))
        coefficient = sum(a*b for a, b in zip(quotient, target))
        assert (coefficient == 0) == inside
        request = c.read(engine/"companions/solver/examples/composition/integral_schur.json")
        request["objective"]["formal"] = bool(lean)
        subject = request["objects"][request["subject"]]
        subject.update(weights=[[0]*n, [0]*(n+1), [1]], index=None, pivot=None,
                       differentials=[[list(map(str, row)) for row in matrix],
                                      [list(map(str, quotient))]], rhs=list(map(str, target)))
        ans = c.solve(request, native, lean=lean)
        assert ans["status"] == "checked" and ans["objective_met"], ans.get("status")
        proof = ans["proof"]
        verified = c.v.check(request, proof, lean=lean)
        assert verified == ans["verification"] and verified["formal"] == bool(lean)
        response = verified["conclusion"]
        assert response["image_member"] is inside and response["cancelled"] == n
        reduced = response["reduced"]
        assert list(map(len, reduced["weights"])) == [0, 1, 1]
        assert reduced["differentials"][1] in ([[str(1)]], [[str(-1)]])
        replay = native("composition", "check", dict(request=request, candidate=proof["candidate"]))
        assert replay["status"] == "checked" and replay["conclusion"] == response
        print(name, "cancelled", n, "member", inside, "coefficient", coefficient,
              "formal", bool(lean), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, required=True)
    parser.add_argument("--solver", type=Path, required=True)
    parser.add_argument("--lean", type=Path)
    opts = parser.parse_args()
    check(opts.engine.resolve(), opts.solver, opts.lean)
