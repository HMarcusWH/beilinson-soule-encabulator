"""Enumerate the boundary strata of Goncharov's 22-term relation at t = 0.

X = {(a,b,c,U1,U2,U3)} in G_m^6 with U1 = ca-a+1, U2 = ab-b+1, U3 = bc-c+1.
The 22 arguments of KRS (41) are signed monomials in these six coordinates.
An F[[t]]-point of X specialises to (w, y): w = valuation vector in trop(X), y = leading coefficients,
a point of in_w(X).  The specialised relation is sum over j with <w,e_j> = 0 of eps_j [s_j y^{e_j}] - 3[1].

Input: fan.txt, made by  gfan _tropicalstartingcone < ideal.txt | gfan _tropicaltraverse  (gfan 0.6.2), the\ntropical variety of the homogenised ideal; ray coordinates are -val with h last.
Output: strata.json, one entry per (cone, zero set Z).
"""
import itertools
import json
import subprocess
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
IDEAL = "{u*h-c*a+a*h-h^2, v*h-a*b+b*h-h^2, w*h-b*c+c*h-h^2}"
NAMES = ["a", "b", "c", "u", "v", "w"]   # u=U1=ca-a+1, v=U2=ab-b+1, w=U3=bc-c+1


def mono(**k):
    return tuple(k.get(n, 0) for n in NAMES)


def args22():
    """(coefficient, sign, exponent) for the 22 terms of KRS (41), plus the -3[1] term handled apart."""
    out = []
    xs = ["a", "b", "c"]
    us = ["u", "v", "w"]   # U_i = x_i x_{i-1} - x_i + 1: U(a)=ca-a+1=u, U(b)=ab-b+1=v, U(c)=bc-c+1=w
    for i in range(3):
        A, B, C = xs[i], xs[(i + 1) % 3], xs[i - 1]
        U, W = us[i], us[i - 1]
        def m(d):
            e = [0] * 6
            for k, v in d:
                e[NAMES.index(k)] += v
            return tuple(e)
        out.append((1, 1, m([(U, 1)])))
        out.append((1, 1, m([(U, 1), (C, -1), (A, -1)])))
        out.append((1, 1, m([(W, 1), (U, -1), (B, -1)])))
        out.append((-1, 1, m([(U, 1), (C, -1)])))
        out.append((1, -1, m([(W, 1), (A, 1), (U, -1)])))
        out.append((-1, 1, m([(W, 1), (U, -1), (B, -1), (C, -1)])))
        out.append((1, 1, m([(A, 1)])))
    out.append((1, -1, mono(a=1, b=1, c=1)))
    return out


ARGS = args22()


def parse_fan(path):
    lines = [l.split("#")[0].strip() for l in Path(path).read_text().splitlines()]
    i = lines.index("RAYS")
    rays = []
    j = i + 1
    while lines[j] and lines[j][0] in "-0123456789":
        rays.append([int(x) for x in lines[j].split()])
        j += 1
    k = lines.index("CONES")
    cones = []
    for l in lines[k + 1:]:
        if not l.startswith("{"):
            break
        body = l.strip("{} ")
        cones.append(tuple(int(x) for x in body.split()) if body else ())
    return rays, cones


def val_of(r):
    h = r[6]
    v = [-(x - h) for x in r[:6]]
    g = 0
    for x in v:
        g = gcd(g, abs(x))
    return tuple(x // g for x in v)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def zero_sets(R):
    """All zero sets {j : <w,e_j> = 0} for w in the relative interior of cone(R), with a witness w."""
    k = len(R)
    if k == 0:
        return {frozenset(range(len(ARGS))): (0,) * 6}
    M = [[dot(r, e) for r in R] for (_, _, e) in ARGS]
    cands = []
    # generic point: random positive combination
    cands.append([7, 11, 13][:k])
    rows = [row for row in M if any(row)]
    if k >= 2:
        # hyperplanes, and (k = 3) lines, meeting the open orthant
        for row in rows:
            if k == 2:
                a, b = row
                if a * b < 0:
                    cands.append([abs(b), abs(a)])
            else:
                # points of {lambda > 0, row . lambda = 0}: combos of edge intersections of the simplex
                pts = []
                for i0, i1 in itertools.combinations(range(3), 2):
                    a, b = row[i0], row[i1]
                    if a * b < 0:
                        p = [0, 0, 0]
                        p[i0], p[i1] = abs(b), abs(a)
                        pts.append(p)
                    elif a == 0 and b != 0:
                        p = [0, 0, 0]
                        p[i0] = 1
                        pts.append(p)
                for i0 in range(3):
                    if row[i0] == 0:
                        p = [0, 0, 0]
                        p[i0] = 1
                        pts.append(p)
                if len(pts) >= 2:
                    for wts in [(3, 5), (5, 3), (2, 7), (7, 2)]:
                        for p, q in itertools.combinations(pts, 2):
                            lam = [wts[0] * p[t] + wts[1] * q[t] for t in range(3)]
                            if all(x > 0 for x in lam):
                                cands.append(lam)
        if k == 3:
            for r1, r2 in itertools.combinations(rows, 2):
                d = [r1[1] * r2[2] - r1[2] * r2[1], r1[2] * r2[0] - r1[0] * r2[2], r1[0] * r2[1] - r1[1] * r2[0]]
                for s in (1, -1):
                    lam = [s * x for x in d]
                    if all(x > 0 for x in lam):
                        cands.append(lam)
    out = {}
    for lam in cands:
        w = tuple(sum(l * r[t] for l, r in zip(lam, R)) for t in range(6))
        Z = frozenset(j for j, (_, _, e) in enumerate(ARGS) if dot(w, e) == 0)
        out.setdefault(Z, w)
    return out


def initial_ideal(w):
    omega = [-x for x in w] + [0]
    inp = "Q[a,b,c,u,v,w,h]\n" + IDEAL + "\n(" + ",".join(map(str, omega)) + ")\n"
    r = subprocess.run(["gfan", "_initialforms", "--ideal"], input=inp, capture_output=True, text=True, check=True)
    body = r.stdout.strip()
    body = body[body.index("{") + 1: body.rindex("}")]
    gens = [g.strip() for g in body.replace("\n", "").split(",") if g.strip()]
    return gens


def main():
    rays, cones = parse_fan(HERE / "fan.txt")
    V = [val_of(r) for r in rays]
    strata = []
    for cone in cones:
        R = [V[i] for i in cone]
        for Z, w in sorted(zero_sets(R).items(), key=lambda kv: -len(kv[0])):
            gens = initial_ideal(w)
            strata.append({"cone": list(cone), "rays": [list(r) for r in R], "w": list(w),
                           "Z": sorted(Z), "initial": gens})
    (HERE / "strata.json").write_text(json.dumps({"rays": [list(v) for v in V], "args": [[c, s, list(e)] for c, s, e in ARGS],
                                                  "strata": strata}, indent=1))
    print(len(strata), "strata over", len(cones), "cones")


if __name__ == "__main__":
    main()
