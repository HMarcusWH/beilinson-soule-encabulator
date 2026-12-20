"""Campaign 3 section 14 on the positive control: uniform (symbolic) boundary formulas.

The Steinberg curve and the bilinearity curve are realised over the function field Q(c), resp.
Q(a1,a2,b) (Singular ring parameters), i.e. at the *generic point* of the parameter space, and their
boundaries computed exactly there.  An identity of cycles over the generic point holds for every
specialisation outside a proper Zariski-closed subset of parameters (where face dimensions or
multiplicities jump); the exceptional set is not computed here, which is why the per-instance
certificates of k2-certificates.json remain the authority for concrete targets.

This is a *rediscovery* of Totaro's computation (Totaro 1992, Nesterenko-Suslin 1989): the uniform
formulas d(Steinberg_c) = (c, 1-c) and d(Bil) = (a1,b) + (a2,b) - (a1a2,b) modulo degenerate cycles.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cycle_algebra as CA   # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "campaign3" / "certificates"


def point(n, taus):
    """Point of box^n with tau-coordinates given as Singular expressions num/den over the field."""
    gens = [f"({den})*u{i}-({num})" for i, (num, den) in enumerate(taus, 1)]
    out = CA.sing(CA.ring_decl("T", CA.uvars(n)) + f"\nideal P_c=std(ideal({','.join(gens)}));\n"
                  + CA._gens_block("c"))
    return CA.parse_gens(out, "c")


def tau(num, den):        # t = num/den -> tau = t/(t-1) = num/(num-den)
    return (num, f"({num})-({den})")


def steinberg():
    CA.COEFF = "(0,c)"
    CA._CACHE.clear()
    cyc, dim = CA.graph_cycle("pt", 3, 2, ["s"], [("s", "1"), ("1-s", "1"), ("s-c", "s")])
    bd = CA.boundary(cyc)
    expected = point(2, [tau("c", "1"), tau("1-c", "1")])
    return {"family": "Steinberg (s, 1-s, 1-c/s) over Q(c)", "dim": dim,
            "boundary": {" ; ".join(k): str(v) for k, v in bd.terms.items()},
            "expected": {" ; ".join(expected): "1"},
            "verified": dict(bd.terms) == {expected: 1}}


def bilinear():
    CA.COEFF = "(0,a,e,b)"      # e plays a2
    CA._CACHE.clear()
    g = ("(s-a)*(s-e)", "(s-a*e)*(s-1)")
    cyc, dim = CA.graph_cycle("pt", 3, 2, ["s"], [("s", "1"), ("b", "1"), g])
    bd = CA.boundary(cyc)
    exp = {point(2, [tau("a", "1"), tau("b", "1")]): 1, point(2, [tau("e", "1"), tau("b", "1")]): 1,
           point(2, [tau("a*e", "1"), tau("b", "1")]): -1}
    return {"family": "bilinearity (s, b, (s-a1)(s-a2)/((s-a1a2)(s-1))) over Q(a1,a2,b)", "dim": dim,
            "boundary": {" ; ".join(k): str(v) for k, v in bd.terms.items()},
            "expected": {" ; ".join(k): str(v) for k, v in exp.items()},
            "verified": dict(bd.terms) == exp}


if __name__ == "__main__":
    res = {"steinberg": steinberg(), "bilinear": bilinear(),
           "scope": "generic point of parameter space; exceptional specialisations not enumerated",
           "status": "REDISCOVERY of Totaro / Nesterenko-Suslin; positive control only"}
    CA.COEFF = "0"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "k2-symbolic.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
