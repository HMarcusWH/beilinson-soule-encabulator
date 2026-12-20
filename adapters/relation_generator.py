"""Countermodel-guided relation synthesis (campaign 3, sections 3-5).

A *setting* supplies typed primitives only:
  maps      name: (source_type, target_type, properties)
            properties may include
              target_zero   : status of "the target group is 0"
              injective     : status of "the map is injective on the source"
              scalar        : (c, status) for an endomorphism acting by c on the source group
              minpoly       : ((c0, c1, ...), status) polynomial identity sum c_k phi^k = 0
  start     the typed node of the class alpha.

The generator never receives a list of conclusions.  At each round it:
  1. builds the current exact model (coordinates = typed expression nodes, rows = admitted relations),
  2. computes ker R and a target-sensitive counterexample v (R v = 0, t v = 1),
  3. finds the expression nodes on which v is unconstrained and the primitives applicable to them,
  4. generates candidate expressions phi(X) and the relations derived from the primitive properties,
  5. scores each candidate relation on v (does it change ambiguity?), records its justification status,
  6. admits only justified relations (PROVED / STANDARD_INPUT_*), recomputes, and repeats,
and finally searches inclusion-minimal sufficient subsets of *all* generated relations (admitted or
not) with exact certificates t = lam R + sum mu_i C_i.
"""
from fractions import Fraction as F
from itertools import combinations
import json

import qlin as L

JUSTIFIED = {"PROVED", "STANDARD_INPUT_VERIFIED", "STANDARD_INPUT_UNVERIFIED"}


class Model:
    def __init__(self, start):
        self.nodes = [start]           # node = (expr, type)
        self.rows = []                 # (dict node_index -> coef, relation record)

    def idx(self, node):
        if node not in self.nodes:
            self.nodes.append(node)
        return self.nodes.index(node)

    def matrix(self, extra=()):
        n = len(self.nodes)
        R = []
        for r, _ in list(self.rows) + list(extra):
            v = [F(0)] * n
            for i, c in r.items():
                v[i] = F(c)
            R.append(v)
        return R

    def target(self):
        t = [F(0)] * len(self.nodes)
        t[0] = F(1)
        return t


def counterexample(model):
    n = len(model.nodes)
    R = model.matrix()
    ker = L.nullspace(R, n) if R else [[F(int(i == j)) for i in range(n)] for j in range(n)]
    t = model.target()
    for k in ker:
        tv = sum(a * b for a, b in zip(t, k))
        if tv != 0:
            return [x / tv for x in k], ker
    return None, ker


def target_sensitive_dim(model):
    """dim of the image of t on ker R (0 or 1): 1 iff alpha is not identified."""
    v, _ = counterexample(model)
    return 0 if v is None else 1


MAX_DEPTH = 3


def depth(expr):
    return expr.count("(")


def candidates(setting, model, v):
    """Typed candidate relations generated from primitives applied to nodes where v is nonzero
    (or to alpha).  Ill-typed applications are skipped before evaluation."""
    out = []
    focus = [i for i, x in enumerate(v) if x != 0] if v else [0]
    for i in focus:
        expr, typ = model.nodes[i]
        if depth(expr) >= MAX_DEPTH:
            continue
        for name, (src, tgt, props) in setting["maps"].items():
            if src != typ:
                continue                                   # type check
            node = (f"{name}({expr})", tgt)
            if "target_zero" in props:
                out.append({"kind": "target_zero", "rel": {node: 1}, "status": props["target_zero"],
                            "text": f"{name}({expr}) = 0  [target group vanishes]", "primitive": name, "from_node": expr})
            if "injective" in props:
                st = props["injective"]
                if "target_zero" in props and st not in JUSTIFIED:
                    st = "CIRCULAR"       # Proposition L: injective into a zero group <=> source is 0
                out.append({"kind": "injectivity", "rel": {(expr, typ): 1, node: -1}, "status": st,
                            "text": f"{expr} = {name}^-1({name}({expr}))  [injectivity of {name}]",
                            "primitive": name, "from_node": expr})
            if "scalar" in props:
                c, st = props["scalar"]
                out.append({"kind": "scalar", "rel": {node: 1, (expr, typ): -F(c)}, "status": st,
                            "text": f"{name}({expr}) = {c} {expr}", "primitive": name, "from_node": expr})
            if "minpoly" in props:
                coefs, st = props["minpoly"]
                rel, cur = {}, (expr, typ)
                for k, c in enumerate(coefs):
                    rel[cur] = rel.get(cur, 0) + F(c)
                    cur = (f"{name}({cur[0]})", tgt)
                out.append({"kind": "minpoly", "rel": rel, "status": st,
                            "text": f"P_{name}({name}) applied to {expr} = 0", "primitive": name, "from_node": expr})
    return out


def as_row(model, cand):
    return ({model.idx(node): c for node, c in cand["rel"].items()}, cand)


def evaluate(model, cand, v):
    """Score: change in rank, value on the (zero-extended) counterexample, target-sensitive drop."""
    probe = Model(model.nodes[0])
    probe.nodes = list(model.nodes)
    probe.rows = list(model.rows)
    r = as_row(probe, cand)
    n = len(probe.nodes)
    vv = list(v) + [F(0)] * (n - len(v))
    Cv = sum(F(c) * vv[i] for i, c in r[0].items())
    R0 = probe.matrix()
    R1 = probe.matrix([r])
    before = target_sensitive_dim(probe)
    probe.rows.append(r)
    after = target_sensitive_dim(probe)
    return {"Cv": str(Cv), "rank_gain": L.rank(R1) - L.rank(R0) if R0 else L.rank(R1),
            "target_sensitive_before": before, "target_sensitive_after": after,
            "new_coordinates": n - len(model.nodes)}


def run(setting, rounds=6):
    model = Model(setting["start"])
    trace = []
    pool = []                     # all generated candidates (for the minimal-subset analysis)
    seen = set()
    for rnd in range(rounds):
        v, ker = counterexample(model)
        if v is None:
            trace.append({"round": rnd, "event": "alpha identified", "nodes": [e for e, _ in model.nodes]})
            break
        cands = candidates(setting, model, v)
        new = []
        for c in cands:
            key = (c["text"])
            if key in seen:
                continue
            seen.add(key)
            c["score"] = evaluate(model, c, v)
            c["generated_from_counterexample"] = {model.nodes[i][0]: str(x) for i, x in enumerate(v) if x != 0}
            c["round"] = rnd
            pool.append(c)
            new.append(c)
        admitted = [c for c in new if c["status"] in JUSTIFIED]
        for c in admitted:
            model.rows.append(as_row(model, c))
        # also extend by nodes of non-admitted candidates (they stay unconstrained) so the next round
        # can apply primitives to them
        for c in new:
            for node in c["rel"]:
                model.idx(node)
        trace.append({"round": rnd, "counterexample_support": {model.nodes[i][0]: str(x) for i, x in enumerate(v) if x != 0},
                      "generated": len(new), "admitted": [c["text"] for c in admitted],
                      "not_admitted": [(c["text"], c["status"]) for c in new if c["status"] not in JUSTIFIED],
                      "ambiguity_dim_after": len(L.nullspace(model.matrix(), len(model.nodes))) if model.rows else len(model.nodes),
                      "alpha_identified_after": target_sensitive_dim(model) == 0})
        if not new:
            trace.append({"round": rnd, "event": "fixed point: no new candidates"})
            break
    return model, pool, trace


def minimal_sufficient(setting, pool, max_size=3):
    """Inclusion-minimal subsets S of generated relations with t in rowspan(S)."""
    model = Model(setting["start"])
    rows = [as_row(model, c) for c in pool]
    n = len(model.nodes)
    mats = []
    for r, c in rows:
        v = [F(0)] * n
        for i, x in r.items():
            v[i] = F(x)
        mats.append(v)
    t = model.target()
    found = []
    for k in range(1, max_size + 1):
        for S in combinations(range(len(rows)), k):
            if any(set(f) <= set(S) for f in found):
                continue
            sub = [mats[i] for i in S]
            if L.in_span(t, sub):
                found.append(S)
    out = []
    for S in found:
        sub = [mats[i] for i in S]
        mu = L.solve_left(t, sub)
        check = [sum(m * row[j] for m, row in zip(mu, sub)) for j in range(n)] == t
        statuses = [pool[i]["status"] for i in S]
        out.append({"relations": [pool[i]["text"] for i in S], "statuses": statuses,
                    "certificate_mu": [str(m) for m in mu], "certificate_verified": check,
                    "all_justified": all(s in JUSTIFIED for s in statuses)})
    necessary = None
    if found:
        necessary = sorted(set.intersection(*[set(pool[i]["text"] for i in S) for S in found]))
    return {"coordinates": [e for e, _ in model.nodes], "minimal_sets": out, "necessary_in_all": necessary,
            "min_cardinality": min((len(S) for S in found), default=None),
            "caveat": "minimal inside this generated library only; not a global statement about mathematics"}


# ------------------------------------------------------------------ settings (primitives only)
ALPHA = ("alpha", "H1(E)[q=2,p=0]")

OPEN_CASE = {
    "name": "OB-1: alpha in Hom(M1(E),Q(2)[0]), E/Q",
    "start": ALPHA,
    "maps": {
        "r_D": ("H1(E)[q=2,p=0]", "Deligne", {"target_zero": "STANDARD_INPUT_UNVERIFIED", "injective": "OPEN"}),
        "r_l": ("H1(E)[q=2,p=0]", "l-adic", {"target_zero": "STANDARD_INPUT_UNVERIFIED", "injective": "OPEN"}),
        "sp_v": ("H1(E)[q=2,p=0]", "H1(E_v)", {"target_zero": "STANDARD_INPUT_UNVERIFIED", "injective": "OPEN"}),
        "pair_gamma": ("H1(E)[q=2,p=0]", "H^1(Q,Q(5))", {"target_zero": "PROVED"}),        # Lemma R: image is 0
        "psi2": ("H1(E)[q=2,p=0]", "H1(E)[q=2,p=0]", {"scalar": (4, "STANDARD_INPUT_VERIFIED")}),
        "mul2": ("H1(E)[q=2,p=0]", "H1(E)[q=2,p=0]", {"scalar": (2, "STANDARD_INPUT_UNVERIFIED")}),
        "pi1": ("H1(E)[q=2,p=0]", "H1(E)[q=2,p=0]", {"scalar": (1, "STANDARD_INPUT_UNVERIFIED")}),
        "res_L": ("H1(E)[q=2,p=0]", "H1(E_L)", {"injective": "STANDARD_INPUT_VERIFIED"}),
        "to_model": ("H1(E)[q=2,p=0]", "H1(model)", {"injective": "STANDARD_INPUT_UNVERIFIED"}),
        "to_fnfield": ("H1(E)[q=2,p=0]", "H^0(Q(E),Q(2))", {"injective": "STANDARD_INPUT_UNVERIFIED"}),
        # Prop K (alpha (x) alpha = 0) is quadratic in alpha and is deliberately NOT a linear primitive.
        # second-level primitives on the new groups
        "sp_vL": ("H1(E_L)", "H1(E_v)", {"target_zero": "STANDARD_INPUT_UNVERIFIED"}),
        "r_DL": ("H1(E_L)", "Deligne", {"target_zero": "STANDARD_INPUT_UNVERIFIED"}),
        "res_fn": ("H^0(Q(E),Q(2))", "H^0(Q(E)_L,Q(2))", {"injective": "STANDARD_INPUT_VERIFIED"}),
        "residue": ("H^0(Q(E),Q(2))", "oplus H^{-1}(k(x),Q(1))", {"target_zero": "STANDARD_INPUT_UNVERIFIED"}),
    },
}

FROB_CONTROL = {
    "name": "finite-field control: alpha in Hom(M1(E_v),Q(2)[p]), E_v/F_5, a_v = 2",
    "start": ("alpha", "H1(E_v)"),
    "maps": {
        "frob": ("H1(E_v)", "H1(E_v)", {"scalar": (25, "STANDARD_INPUT_UNVERIFIED"),          # Soule: Frobenius = r^q
                                        "minpoly": ((5, -2, 1), "STANDARD_INPUT_UNVERIFIED")}),  # pi^2 - 2 pi + 5 = 0
        "r_l": ("H1(E_v)", "l-adic", {"target_zero": "STANDARD_INPUT_UNVERIFIED"}),
    },
}

QT_CONTROL = {
    "name": "Q(t) control: alpha in H^0(Q(t),Q(2))",
    "start": ("alpha", "H^0(Q(t),Q(2))"),
    "maps": {
        "residue": ("H^0(Q(t),Q(2))", "oplus H^{-1}(k(x),Q(1))", {"target_zero": "STANDARD_INPUT_UNVERIFIED"}),
        # localization + homotopy invariance: H^0(A^1,Q(2)) = H^0(Q,Q(2)) and the kernel of residues
        # is the image of H^0(A^1): an injective map into H^0(Q,Q(2)) (P0)
        "descend": ("H^0(Q(t),Q(2))", "H^0(Q,Q(2))", {"injective": "PROVED"}),
        "borel": ("H^0(Q,Q(2))", "zero", {}),
    },
}
QT_CONTROL["maps"]["descend"][2]["note"] = "valid on the kernel of all residues (P0)"
QT_CONTROL["maps"]["id_Q"] = ("H^0(Q,Q(2))", "H^0(Q,Q(2))", {})
QT_CONTROL["maps"]["borel"] = ("H^0(Q,Q(2))", "zero", {"target_zero": "STANDARD_INPUT_VERIFIED", "injective": "STANDARD_INPUT_VERIFIED"})


# ------------------------------------------------------------------ CLI: persist campaign-3 outputs
def _jsonable(x):
    if isinstance(x, dict):
        return {(k if isinstance(k, (str, int, float, bool)) else repr(k)): _jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_jsonable(v) for v in x]
    if isinstance(x, (str, int, float, bool)) or x is None:
        return x
    return str(x)


if __name__ == "__main__":
    import json
    import time
    from pathlib import Path
    out = Path(__file__).resolve().parent.parent / "campaign3" / "relations"
    out.mkdir(parents=True, exist_ok=True)
    summary = {}
    for tag, setting in (("frobenius-control", FROB_CONTROL), ("qt-control", QT_CONTROL), ("open-case", OPEN_CASE)):
        t0 = time.time()
        model, pool, trace = run(setting, rounds=6)
        if tag == "open-case":
            # the full pool (185 relations) makes the subset search exponential; restrict to the round-0
            # relations, i.e. those generated directly from the first countermodel
            sub = [c for c in pool if c["round"] == 0]
            ms = minimal_sufficient(setting, sub, max_size=3)
            ms["restriction"] = f"round-0 relations only ({len(sub)} of {len(pool)})"
        else:
            ms = minimal_sufficient(setting, pool, max_size=3)
        identified = any(t.get("event") == "alpha identified" or t.get("alpha_identified_after") for t in trace)
        rec = {"setting": setting["name"], "trace": trace, "pool": pool, "minimal_sufficient": ms,
               "alpha_identified_by_justified_relations": identified, "seconds": round(time.time() - t0, 1)}
        (out / f"{tag}.json").write_text(json.dumps(_jsonable(rec), indent=1))
        summary[tag] = {"identified": identified, "pool": len(pool), "rounds": len(trace),
                        "min_cardinality": ms["min_cardinality"], "n_minimal_sets": len(ms["minimal_sets"]),
                        "minimal_sets_all_justified": [m["all_justified"] for m in ms["minimal_sets"]],
                        "minimal_sets": [(m["relations"], m["statuses"]) for m in ms["minimal_sets"]][:6]}
    (out / "summary.json").write_text(json.dumps(_jsonable(summary), indent=1))
    print(json.dumps(_jsonable(summary), indent=1))
