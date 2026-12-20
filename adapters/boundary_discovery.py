"""Boundary discovery with dual witnesses (campaign 3, sections 12-13).

Given closed targets z_1..z_m in z^q(X,n) and a library of admissible chains B_1..B_k in z^q(X,n+1),
build a common exact basis of all components, the boundary matrix A = [dB_1 ... dB_k] (modulo the
degenerate subcomplex, which cycle_algebra.boundary already quotients out) and solve A y = z exactly.
On failure return a normalised dual witness lam with lam A = 0, lam z = 1.  A witness only obstructs
the *current library*; it is never treated as a motivic invariant unless separately proved.
"""
from fractions import Fraction as F
import itertools
import json

import cycle_algebra as CA
import qlin as L


def key_str(k):
    return " ; ".join(k)


class Library:
    def __init__(self, base, n_chain, q):
        self.base, self.n, self.q = base, n_chain, q
        self.chains = []          # list of dicts: {"name", "cycle", "boundary", "provenance"}
        self.seen = set()

    def add(self, name, cyc, provenance):
        k = tuple(sorted(cyc.terms.items()))
        if k in self.seen:
            return False
        try:
            bd = CA.boundary(cyc)
        except ValueError:
            return False
        self.seen.add(k)
        self.chains.append({"name": name, "cycle": cyc, "boundary": bd, "provenance": provenance})
        return True


def solve(lib, target):
    basis = sorted({k for c in lib.chains for k in c["boundary"].terms} | set(target.terms))
    idx = {k: i for i, k in enumerate(basis)}
    cols = []
    for c in lib.chains:
        v = [F(0)] * len(basis)
        for k, x in c["boundary"].terms.items():
            v[idx[k]] += x
        cols.append(v)
    z = [F(0)] * len(basis)
    for k, x in target.terms.items():
        z[idx[k]] += x
    if not cols:
        return {"status": "witness", "basis": basis, "lam": {key_str(k): F(x) / target.terms[k] for k, x in []}}
    kind, vec = L.dual_witness_fast(cols, z)
    if kind == "solution":
        return {"status": "solved", "basis": basis, "y": vec}
    lam = {basis[i]: x for i, x in enumerate(vec) if x != 0}
    return {"status": "witness", "basis": basis, "lam": lam}


def certificate(lib, target, y):
    """Integral certificate dB = m z (no division): recompute boundaries from geometry."""
    from math import lcm
    m = 1
    for x in y:
        m = lcm(m, F(x).denominator)
    B = CA.Cycle(lib.base, lib.n, lib.q)
    used = []
    for c, x in zip(lib.chains, y):
        if x != 0:
            B = B.add(c["cycle"], F(x) * m)
            used.append({"chain": c["name"], "coef": str(F(x) * m), "provenance": c["provenance"]})
    CA._CACHE.clear()                                # recompute faces from scratch
    dB = CA.boundary(B)
    ok = dB.add(target, -m).is_zero()
    return {"m": m, "chains": used, "verified_dB_equals_m_z": ok, "B": B.to_json(), "dB": dB.to_json()}


def witness_kills_library(lib, lam):
    """lam(dB_j) for every chain: 0 for all j by construction of a dual witness (re-checked)."""
    return all(sum(lam.get(k, 0) * x for k, x in c["boundary"].terms.items()) == 0 for c in lib.chains)
