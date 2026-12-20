"""Typed operator library for campaign 2 (section 2 of the continuation mission).

A *typed object* is a motivic cohomology group (or summand) with full provenance.
An *operator* has a source type, a target type, and an action on the alpha-summand
that is one of:
  - ("scalar", c)        : a proved/standard scalar action (exact rational c)
  - ("matrix", M)        : an exact block on a declared finite model of the summand
  - ("unknown", reason)  : no entries are known; the operator is NOT exported

Rules enforced here:
  * compositions are type-checked; ill-typed words raise TypeError;
  * an operator whose action is "unknown" cannot be turned into a matrix
    ("do not invent matrix entries");
  * no object is given a finite dimension unless it is a declared model
    (field `model_dimension` is None for every genuine motivic group).
"""
from dataclasses import dataclass, field, asdict
from fractions import Fraction as F


@dataclass(frozen=True)
class Obj:
    key: str
    base: str            # base field / scheme
    motive: str          # e.g. "M1(E)", "Q", "Q(1)[2]", "Sym2 M1(E)"
    degree: str          # cohomological degree p (symbolic allowed)
    weight: str          # twist q
    summand: str         # e.g. "h1-part"
    coefficients: str = "Q"
    interpretation: str = ""
    provenance: str = ""
    model_dimension: object = None   # None = unknown (never assumed finite)


@dataclass
class Op:
    key: str
    family: str          # A..K
    source: str
    target: str
    action: tuple        # ("scalar", c) | ("matrix", M) | ("unknown", why)
    status: str          # PROVED | STANDARD_INPUT_VERIFIED | STANDARD_INPUT_UNVERIFIED | ...
    justification: str
    citations: list = field(default_factory=list)


class TypeErrorBS(TypeError):
    pass


OBJECTS = {o.key: o for o in [
    Obj("alpha", "K", "M1(E)", "p<=0", "q>=2", "Hom(M1(E),Q(q)[p])",
        interpretation="BS-range h1-summand of H^p(E,Q(q)); OB-1 for q=2,p=0",
        provenance="Theorem H (P2), I-DEC"),
    Obj("alpha_L", "L (finite ext of K)", "M1(E_L)", "p<=0", "q>=2", "Hom(M1(E_L),Q(q)[p])",
        interpretation="base change of alpha", provenance="functoriality"),
    Obj("alpha_E2", "K", "M1(E')", "p<=0", "q>=2", "Hom(M1(E'),Q(q)[p])",
        interpretation="same group for an isogenous / correspondent curve E'"),
    Obj("tensor2", "K", "M1(E)^{(x)2}", "2p", "2q", "Hom(M1(E)^{(x)2},Q(2q)[2p])",
        interpretation="receives alpha (x) alpha"),
    Obj("sym2", "K", "Sym2 M1(E) = Q(1)[2]", "2p-2", "2q-1", "H^{2p-2}(K,Q(2q-1))",
        interpretation="Kunnemann/Kimura: Sym2 M1(E) ~ Q(1)[2]; group vanishes by BS for K (Borel if K number field)",
        provenance="I-KUN (unverified), I-BOREL"),
    Obj("alt2", "K", "Lambda2 M1(E)", "2p", "2q", "Hom(Lambda2 M1(E),Q(2q)[2p])",
        interpretation="no vanishing known"),
    Obj("HK", "K", "Q", "p'", "q'", "H^{p'}(K,Q(q'))",
        interpretation="motivic cohomology of the base; BS known for number fields (Borel)"),
    Obj("pair", "K", "Q", "1", "5", "H^1(K,Q(5))", interpretation="target of <alpha,gamma> (Lemma R)"),
    Obj("realD", "K tensor R", "-", "p", "q", "Deligne cohomology of E_R (h1-part)",
        interpretation="vanishes in BS range"),
    Obj("realL", "K", "-", "p", "q", "continuous l-adic cohomology (h1-part)",
        interpretation="vanishes in BS range"),
    Obj("fibre", "k(v) finite", "M1(E_v)", "p", "q", "Hom(M1(E_v),Q(q)[p])",
        interpretation="0 by Quillen/Harder/Soule for curves over finite fields"),
    Obj("model", "O_K[1/N]", "M1(model)", "p", "q", "h1-part of H^p(E_model,Q(q))",
        interpretation="regular proper model; localization iso to alpha (Campaign D)"),
    Obj("fnfield", "K(E)", "Q", "p", "q", "H^p(K(E),Q(q))", interpretation="function field group"),
]}


def _sc(c):
    return ("scalar", F(c))


def registry():
    """Operator families A..K with only the actions we can justify."""
    ops = [
        # A: [n] maps and pushforwards
        Op("mul_n_pull", "A", "alpha", "alpha", ("scalar_family", "n", "[n]^* acts on Hom(M1,-) by n"),
           "STANDARD_INPUT_UNVERIFIED", "[n]_* = n on M1(E) (Kunnemann/Deninger-Murre); alpha o [n]_* = n alpha",
           ["I-KUN"]),
        Op("mul_n_push", "A", "alpha", "alpha", ("scalar_family", "n", "[n]_* acts on alpha by n"),
           "STANDARD_INPUT_UNVERIFIED", "on the h1-summand [n]^*[n]_* = deg[n] = n^2 and [n]^* = n, so [n]_* = n",
           ["I-KUN"]),
        # B: Adams operations
        Op("psi_k", "B", "alpha", "alpha", ("scalar_family", "k^q", "psi^k = k^q on weight q"),
           "STANDARD_INPUT_VERIFIED", "Soule/Beilinson: H^p(X,Q(q)) = K^{(q)} eigenspace of psi^k with eigenvalue k^q",
           ["Kahn Handbook II.4 (definition of weight-q eigenspace)"]),
        # C: Chow-Kunneth projectors
        Op("pi1", "C", "alpha", "alpha", _sc(1), "STANDARD_INPUT_UNVERIFIED",
           "pi^1 is the identity on the h1-summand by definition of alpha", ["I-DEC"]),
        Op("pi0", "C", "alpha", "alpha", _sc(0), "STANDARD_INPUT_UNVERIFIED", "orthogonality", ["I-DEC"]),
        Op("pi2", "C", "alpha", "alpha", _sc(0), "STANDARD_INPUT_UNVERIFIED", "orthogonality", ["I-DEC"]),
        # D: maps on E x E
        Op("diag_pull", "D", "tensor2", "alpha", ("unknown", "Delta^* lands in H^{2p}(E,Q(2q)); its h1-part is not a scalar of alpha"),
           "OPEN", "cup product alpha cup alpha; h1-component has no known formula"),
        Op("swap", "D", "tensor2", "tensor2", ("scalar_on_alpha_tensor_alpha", "(-1)^p"),
           "PROVED", "tau o (alpha x alpha) = (-1)^p (alpha x alpha) from the Koszul sign of Q(q)[p] (P6, Prop K)"),
        Op("sym_proj", "D", "tensor2", "sym2", ("factor", "alpha x alpha factors through Sym2 when p even"),
           "CONDITIONAL", "depends on I-KUN (Sym2 M1(E) = Q(1)[2])", ["I-KUN"]),
        Op("addition", "D", "alpha", "alpha", ("unknown", "m^* on h1 is diagonal pullback: m^*|h1 = p1^* + p2^*; it leaves the h1(E)-summand of E only via E x E"),
           "STANDARD_INPUT_UNVERIFIED", "m_* on M1 is the sum map; no new constraint on alpha"),
        # E: isogeny graph and transposes
        Op("isog_phi", "E", "alpha_E2", "alpha", ("unknown", "alpha' o phi_*; entries depend on the unknown group of E'"),
           "STANDARD_INPUT_UNVERIFIED", "phi^t phi = deg phi; induces Hom(M1(E),.) ~ Hom(M1(E'),.) rationally"),
        # F: restriction / corestriction
        Op("res", "F", "alpha", "alpha_L", ("matrix_model", "Galois orbit model"), "STANDARD_INPUT_VERIFIED",
           "cor o res = [L:K]; res o cor = sum of conjugates", ["Kahn Handbook II.4 (transfers)"]),
        Op("cor", "F", "alpha_L", "alpha", ("matrix_model", "Galois orbit model"), "STANDARD_INPUT_VERIFIED",
           "as above"),
        # G: localization boundaries
        Op("loc_restrict", "G", "model", "alpha", ("iso", "kernel/cokernel in weight q-1 h1-groups of fibres of degree p-1 <= -1"),
           "STANDARD_INPUT_UNVERIFIED", "Levine localization over Dedekind base (P7, Prop D1)", ["I-LOC"]),
        Op("sp_v", "G", "model", "fibre", ("unknown", "restriction to a fibre; target group is 0, so this is the zero map"),
           "STANDARD_INPUT_UNVERIFIED", "target vanishes (Quillen/Harder; Soule)"),
        Op("gen_point", "G", "model", "fnfield", ("injective_unverified", "localization"), "STANDARD_INPUT_UNVERIFIED",
           "restriction to the generic point; injective by localization (I-LOC)"),
        # H: cup products
        Op("cup_gamma", "H", "alpha", "pair", ("zero_on_BS_range", "Lemma R"), "PROVED",
           "Lemma R (P5): the pairing kills BS-range classes over number fields given Borel injectivity"),
        # I: correspondences on tensor powers of h1
        Op("corr_tensor", "I", "tensor2", "tensor2", ("unknown", "End(M1^{(x)2}) = End(E x E) part; acts through Sym2/Lambda2 decomposition"),
           "STANDARD_INPUT_UNVERIFIED", "End(M1(E)) = End(E) (x) Q", ["I-END"]),
        # J: duality / evaluation
        Op("dual_eval", "J", "alpha", "HK", ("unknown", "M1(E)^vee = M1(E)(-1)[-2]; evaluation sends alpha to Hom(Q, M1(E)(q-1)[p-2]) = same group re-indexed"),
           "STANDARD_INPUT_UNVERIFIED", "duality is an isomorphism of Hom-groups, not a map to a known group"),
        # K: CM endomorphisms
        Op("cm_theta", "K", "alpha", "alpha", ("matrix_model", "F-module of rank 1 if alpha != 0: theta^2 = -d"),
           "STANDARD_INPUT_UNVERIFIED", "End(M1(E)) = End(E) (x) Q = imaginary quadratic F for CM", ["I-END"]),
    ]
    return {o.key: o for o in ops}


def compose(ops, word):
    """Type-check a word (rightmost first).  Returns (source, target) or raises."""
    cur_src = ops[word[-1]].source
    cur_tgt = ops[word[-1]].target
    for k in reversed(word[:-1]):
        o = ops[k]
        if o.source != cur_tgt:
            raise TypeErrorBS(f"ill-typed: {o.key} expects {o.source}, got {cur_tgt}")
        cur_tgt = o.target
    return cur_src, cur_tgt


def to_matrix(op, model_dim):
    """Export an operator's action on a declared model; refuses unknown entries."""
    kind = op.action[0]
    if kind == "scalar":
        c = op.action[1]
        return [[c if i == j else F(0) for j in range(model_dim)] for i in range(model_dim)]
    raise ValueError(f"refuse to invent matrix entries for {op.key}: action {kind}")


def dump():
    reg = registry()
    out = {
        "schema": "typed-operator-registry-v1",
        "objects": {k: asdict(v) for k, v in OBJECTS.items()},
        "operators": {},
        "notes": [
            "No motivic group is assigned a finite dimension; model_dimension=None throughout.",
            "Matrices appear only in declared finite *models*; their entries come from scalar facts listed here.",
            "Operators with action 'unknown' are never exported to the engine.",
        ],
    }
    for k, o in reg.items():
        d = asdict(o)
        d["action"] = [str(x) for x in o.action]
        out["operators"][k] = d
    return out
