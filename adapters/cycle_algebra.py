"""Exact cubical higher Chow cycles via Singular (campaign 3).

Conventions (fixed once, used everywhere):
  * box = P^1 \\ {1} with coordinate t; we use tau = t/(t-1), an isomorphism box -> A^1 sending
    t=0 -> tau=0 and t=infinity -> tau=1.  All computations are affine in tau, so components "at
    infinity" of the cube factors are never lost.
  * X is either a point (base "pt") or an affine curve (base "E": y^2 = f(x)); the projective point O
    is removed.  For curves, CH^2(E,n)_Q = CH^2(E \\ O, n)_Q for n >= 3 (localization; the Gysin term
    CH^1(O, n) vanishes for n >= 2), see proofs/P8.
  * A cycle in z^q(X, n) is a finite Z-combination of prime ideals P of Q[xvars, u1..un] of dimension
    dim X + n - q, meeting every face {u_j = eps_j, j in J} in dimension <= dim X + n - |J| - q.
  * boundary d = sum_{i=1}^n (-1)^(i-1) (d_i^0 - d_i^infty), with d_i^infty = (u_i = 1).
  * We work modulo the degenerate subcomplex (cycles pulled back along a coordinate projection);
    the cubical complex modulo degenerate cycles computes higher Chow groups (Levine; Totaro;
    I-CUBE, STANDARD_INPUT_UNVERIFIED).

Canonical form of a prime: reduced Groebner basis (degrevlex, fixed variable order), as sorted strings.
"""
import itertools
import json
import re
import subprocess
from collections import defaultdict
from fractions import Fraction as F

SINGULAR = "Singular"

BASES = {
    "pt": {"vars": [], "eq": None, "dim": 0},
    # y^2 = x^3 - x (CM by Z[i], conductor 32)
    "E32": {"vars": ["x", "y"], "eq": "y^2-x^3+x", "dim": 1},
    # y^2 + y = x^3 - x (37a1, non-CM, rank 1)
    "E37": {"vars": ["x", "y"], "eq": "y^2+y-x^3+x", "dim": 1},
}


class SingularError(RuntimeError):
    pass


TIMEOUT = 600   # seconds per Singular call; generators may lower it


def sing(script, timeout=None):
    timeout = timeout or TIMEOUT
    p = subprocess.run([SINGULAR, "-q", "--no-warn"], input='LIB "primdec.lib";\noption(redSB);\n' + script + "\nquit;\n",
                       capture_output=True, text=True, timeout=timeout)
    if "? " in p.stdout or p.returncode != 0:
        raise SingularError(p.stdout[-2000:] + p.stderr[-1000:])
    return p.stdout


COEFF = "0"     # coefficient field; "(0,a,b)" gives Q(a,b) for symbolic (generic) computations


def ring_decl(name, varlist):
    vs = ",".join(varlist) if varlist else "dummy"
    return f"ring {name}={COEFF},({vs}),dp;"


def uvars(n):
    return [f"u{i}" for i in range(1, n + 1)]


# ---------------------------------------------------------------- cycle data
class Cycle:
    """Z-combination of canonical primes in z^q(X, n)."""

    def __init__(self, base, n, q, terms=None):
        self.base, self.n, self.q = base, n, q
        self.terms = defaultdict(F)
        for k, c in (terms or {}).items():
            if c:
                self.terms[k] += F(c)

    def add(self, other, c=1):
        assert (self.base, self.n, self.q) == (other.base, other.n, other.q)
        out = Cycle(self.base, self.n, self.q, dict(self.terms))
        for k, v in other.terms.items():
            out.terms[k] += F(c) * v
        out.terms = defaultdict(F, {k: v for k, v in out.terms.items() if v != 0})
        return out

    def scale(self, c):
        return Cycle(self.base, self.n, self.q, {k: F(c) * v for k, v in self.terms.items()})

    def is_zero(self):
        return all(v == 0 for v in self.terms.values())

    def to_json(self):
        return {"base": self.base, "n": self.n, "q": self.q,
                "terms": [[list(k), str(v)] for k, v in sorted(self.terms.items())]}

    @staticmethod
    def from_json(d):
        return Cycle(d["base"], d["n"], d["q"], {tuple(k): F(v) for k, v in d["terms"]})


def _gens_block(tag):
    return f'for(int ii_{tag}=1; ii_{tag}<=size(P_{tag}); ii_{tag}++) {{ print("GEN {tag} " + string(P_{tag}[ii_{tag}])); }}'


def parse_gens(out, tag):
    return tuple(sorted(l.split(" ", 2)[2].strip() for l in out.splitlines() if l.startswith(f"GEN {tag} ")))


# ---------------------------------------------------------------- graph closure
def graph_prime(base, n, params, coords):
    """Closure of the graph of (p, s) -> (t_1..t_n) with t_i = num_i/den_i (Singular polynomial
    strings in base vars and params), over X (x) A^k_params, projected to X x box^n.
    Returns (canonical prime generators, dimension, is_prime)."""
    B = BASES[base]
    allv = B["vars"] + list(params) + uvars(n)
    eqs = []
    sat_f = "1"
    for i, (num, den) in enumerate(coords, 1):
        # tau = t/(t-1) = num/(num-den)  =>  tau*(num-den) - num = 0, away from num = den
        eqs.append(f"u{i}*(({num})-({den}))-({num})")
        sat_f += f"*(({num})-({den}))*({den})"
    if B["eq"]:
        eqs.append(B["eq"])
    pvars = "*".join(params) if params else None
    script = ring_decl("R", allv) + "\n"
    script += f"ideal I={','.join(eqs)};\nideal S=sat(I, {sat_f});\n"
    script += f"ideal J={'eliminate(S,' + pvars + ')' if pvars else 'S'};\n"
    script += ring_decl("T", B["vars"] + uvars(n)) + "\nideal P_c=std(imap(R,J));\n"
    script += 'print("DIM " + string(dim(P_c)));\nlist L=minAssGTZ(P_c);\nprint("NCOMP " + string(size(L)));\n'
    script += 'ideal Rad=std(radical(P_c)); print("RADEQ " + string(size(reduce(Rad,P_c))==0));\n'
    script += _gens_block("c")
    out = sing(script)
    dim = int(re.search(r"DIM (-?\d+)", out).group(1))
    ncomp = int(re.search(r"NCOMP (\d+)", out).group(1))
    radeq = "RADEQ 1" in out
    return parse_gens(out, "c"), dim, (ncomp == 1 and radeq)


# ---------------------------------------------------------------- admissibility and faces
def analyse(base, n, q, gens):
    """For a prime P (canonical gens) in z^q(X,n): admissibility over all faces, the codim-one
    faces with multiplicities (as canonical primes in X x box^{n-1}), and degeneracy."""
    B = BASES[base]
    dX = B["dim"]
    allv = B["vars"] + uvars(n)
    script = ring_decl("T", allv) + f"\nideal P=std(ideal({','.join(gens)}));\n"
    script += 'print("PDIM " + string(dim(P)));\n'
    # all faces
    for J in itertools.product((None, 0, 1), repeat=n):
        fixed = [(i, e) for i, e in enumerate(J, 1) if e is not None]
        if not fixed:
            continue
        add = ",".join(f"u{i}-{e}" for i, e in fixed)
        tag = "".join("x" if e is None else str(e) for e in J)
        script += f'print("FACE {tag} " + string(dim(std(P+ideal({add})))));\n'
    # degeneracy: P extended from the ring without u_i
    for i in range(1, n + 1):
        others = "*".join(v for v in allv if v != f"u{i}") or "1"
        script += f'ideal El{i}=std(eliminate(P,u{i})); print("DEG {i} " + string(size(reduce(P,El{i}))==0));\n'
    # codim-one faces: primary decomposition and canonical images
    newv = B["vars"] + uvars(n - 1)
    script += ring_decl("U", newv if newv else ["dummy"]) + "\nsetring T;\n"
    for i in range(1, n + 1):
        for e in (0, 1):
            script += f"list D{i}{e}=primdecGTZ(P+ideal(u{i}-{e}));\n"
            script += f'print("NC {i}{e} " + string(size(D{i}{e})));\n'
            imgs = B["vars"] + [("0" if False else None)] * 0
            # image of u_j under substitution: u_i -> e, u_j (j<i) -> v_j, u_j (j>i) -> v_{j-1}
            images = list(B["vars"])
            for j in range(1, n + 1):
                images.append(str(e) if j == i else (f"u{j}" if j < i else f"u{j-1}"))
            script += (f"for(int k{i}{e}=1;k{i}{e}<=size(D{i}{e});k{i}{e}++){{\n"
                       f"  ideal Qc=std(D{i}{e}[k{i}{e}][1]); ideal Pc=std(D{i}{e}[k{i}{e}][2]);\n"
                       f"  print(\"COMP {i}{e} \" + string(k{i}{e}) + \" \" + string(dim(Pc)) + \" \" + string(mult(Qc)) + \" \" + string(mult(Pc)));\n"
                       f"  setring U; map phi=T,{','.join(images) if images else '0'}; ideal Im=std(phi(Pc));\n"
                       f"  for(int g=1;g<=size(Im);g++){{ print(\"IG {i}{e} \" + string(k{i}{e}) + \" \" + string(Im[g])); }}\n"
                       f"  kill phi; kill Im; setring T; kill Qc; kill Pc;\n}}\n")
    out = sing(script)
    pdim = int(re.search(r"PDIM (-?\d+)", out).group(1))
    expected = dX + n - q
    adm = True
    face_dims = {}
    for tag, d in re.findall(r"FACE (\S+) (-?\d+)", out):
        k = sum(1 for c in tag if c != "x")
        face_dims[tag] = int(d)
        if int(d) >= 0 and int(d) > dX + n - k - q:
            adm = False
    degenerate = [int(i) for i, v in re.findall(r"DEG (\d+) (\d)", out) if v == "1"]
    faces = {}
    for i in range(1, n + 1):
        for e in (0, 1):
            comps = []
            for k, dPc, mQ, mP in re.findall(rf"COMP {i}{e} (\d+) (-?\d+) (\d+) (\d+)", out):
                if int(dPc) < 0:
                    continue          # empty intersection
                if int(dPc) != expected - 1:
                    comps.append({"embedded_or_low_dim": True, "dim": int(dPc)})
                    continue
                gens2 = tuple(sorted(l.split(" ", 3)[3].strip() for l in out.splitlines()
                                     if l.startswith(f"IG {i}{e} {k} ")))
                mult = F(int(mQ), int(mP))
                assert mult.denominator == 1, "non-integral multiplicity"
                comps.append({"prime": gens2, "mult": int(mult)})
            faces[(i, e)] = comps
    return {"dim": pdim, "expected_dim": expected, "admissible": adm and pdim == expected,
            "face_dims": face_dims, "degenerate_in": degenerate, "faces": faces}


_CACHE = {}


def info(base, n, q, gens):
    key = (base, n, q, gens)
    if key not in _CACHE:
        _CACHE[key] = analyse(base, n, q, gens)
    return _CACHE[key]


def boundary(c, drop_degenerate=True):
    """d c in z^q(X, n-1) (modulo degenerate cycles when drop_degenerate)."""
    out = Cycle(c.base, c.n - 1, c.q)
    for gens, coef in c.terms.items():
        a = info(c.base, c.n, c.q, gens)
        if not a["admissible"]:
            raise ValueError(f"inadmissible cycle {gens}")
        if drop_degenerate and a["degenerate_in"]:
            continue    # a degenerate cycle is 0 in the quotient complex, and d preserves degeneracy
        for i in range(1, c.n + 1):
            sgn = (-1) ** (i - 1)
            for e, s2 in ((0, 1), (1, -1)):
                for comp in a["faces"][(i, e)]:
                    if comp.get("embedded_or_low_dim"):
                        continue
                    out.terms[comp["prime"]] += coef * sgn * s2 * comp["mult"]
    out.terms = defaultdict(F, {k: v for k, v in out.terms.items() if v != 0})
    if drop_degenerate and c.n - 1 >= 1:
        for k in list(out.terms):
            if info(c.base, c.n - 1, c.q, k)["degenerate_in"]:
                del out.terms[k]
    return out


def graph_cycle(base, n, q, params, coords, mult=1):
    gens, dim, prime = graph_prime(base, n, params, coords)
    if not prime:
        raise ValueError("graph closure is not prime")
    return Cycle(base, n, q, {gens: mult}), dim


def point_cycle(n, coords_t, mult=1):
    """Rational point of box^n given by t-coordinates (Fractions or 'inf'); returns z^n(pt, n) cycle."""
    gens = []
    for i, t in enumerate(coords_t, 1):
        if t == "inf":
            tau = F(1)
        else:
            t = F(t)
            tau = t / (t - 1)
        gens.append(f"{tau.denominator}*u{i}-({tau.numerator})")
    out = sing(ring_decl("T", uvars(n)) + f"\nideal P_c=std(ideal({','.join(gens)}));\n" + _gens_block("c"))
    return Cycle("pt", n, n, {parse_gens(out, "c"): mult})
