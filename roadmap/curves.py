"""Exact elliptic curves x^2 = y^3 + a y + b (Riemann-Encabulator-2 issue 48, G7).

The research convention swaps the usual letters: the curve is x^2 = f(y), a point is (y, x), and the
usual Weierstrass coordinates (X, Y) are (y, x). All arithmetic is exact (Fraction and int).

    python3 -B roadmap/curves.py points BOUND              integral points with y <= BOUND
    python3 -B roadmap/curves.py rational HEIGHT           rational points of naive height <= HEIGHT
    python3 -B roadmap/curves.py torsion                   torsion subgroup with certificates
    python3 -B roadmap/curves.py order Y X                 order of a point, with a certificate
    python3 -B roadmap/curves.py secant Y1 X1 Y2 X2        letters x -+ u(y) of the line through two points
    python3 -B roadmap/curves.py miller Y X N [Y X N ...]  function with divisor sum N (Y, X) - (sum N) O
    python3 -B roadmap/curves.py check [--engine]          the issue 48 acceptance checks for x^2 = y^3 + 17

--a and --b choose the curve (default 0 and 17). With --engine, secant factorizations also come from
the engine's polynomial_factor tool (through mcp_client.py) and are replayed by its standard-library
checker, verification/check_polynomial.py.

How results are certified:
- Torsion uses Nagell-Lutz on the integral model: a torsion point has integer coordinates with x = 0 or
  x^2 | 4a^3 + 27b^2. Each candidate's multiples are computed until they reach O (torsion, with its
  order) or leave the candidate set (not torsion). The torsion order must divide #E(F_p) at good primes.
- A point has infinite order when some multiple is not a Nagell-Lutz candidate; that multiple is the
  certificate.
- Secant letters come with the identity u(y)^2 - f(y) = -(y - y1)(y - y2)(y - y3), expanded exactly.
- A Miller function is checked by its divisor: orders at each support point from the norm to Q(y), and
  no zeros or poles elsewhere except at O.

Out of scope: proving that points generate the Mordell-Weil group (descent), independence of points
(heights), and completeness of integral points beyond the searched bound.
"""
import argparse
from fractions import Fraction as Q
from math import gcd, isqrt
import json
from pathlib import Path
import subprocess
import sys

O = None                                  # the point at infinity


def require(condition, message):
    if not condition:
        raise ValueError(message)


# --- polynomials in y: lists of Fractions, index = degree -------------------------------------------

def trim(p):
    p = [Q(c) for c in p]
    while p and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def pscale(p, c):
    return trim([c * v for v in p])


def psub(p, q):
    return padd(p, pscale(q, -1))


def pmul(p, q):
    if not p or not q:
        return []
    out = [Q(0)] * (len(p) + len(q) - 1)
    for i, u in enumerate(p):
        if u:
            for j, v in enumerate(q):
                out[i + j] += u * v
    return trim(out)


def peval(p, y):
    total = Q(0)
    for c in reversed(p):
        total = total * y + c
    return total


def pdivmod(p, q):
    p, q = trim(p), trim(q)
    require(q, "division by the zero polynomial")
    quotient = [Q(0)] * max(len(p) - len(q) + 1, 0)
    while len(p) >= len(q) and p:
        shift, c = len(p) - len(q), p[-1] / q[-1]
        quotient[shift] = c
        p = psub(p, [Q(0)] * shift + pscale(q, c))
    return trim(quotient), p


def pgcd(p, q):
    p, q = trim(p), trim(q)
    while q:
        p, q = q, pdivmod(p, q)[1]
    return pscale(p, 1 / p[-1]) if p else []


def order_at(p, r):
    """Largest k with (y - r)^k dividing p; p must be nonzero."""
    require(trim(p), "order of the zero polynomial")
    k, p = 0, trim(p)
    while True:
        quotient, rest = pdivmod(p, [-Q(r), Q(1)])
        if rest:
            return k
        k, p = k + 1, quotient


def ptext(p, name="y"):
    terms = []
    for i in range(len(p) - 1, -1, -1):
        c = p[i]
        if c:
            mono = "" if i == 0 else (name if i == 1 else f"{name}^{i}")
            coeff = str(c) if (not mono or abs(c) != 1) else ("-" if c < 0 else "")
            terms.append(f"{coeff}{'*' if mono and coeff not in ('', '-') else ''}{mono}")
    return " + ".join(terms).replace("+ -", "- ") if terms else "0"


# --- the curve ----------------------------------------------------------------------------------------

class Curve:
    def __init__(self, a=0, b=17):
        self.a, self.b = Q(a), Q(b)
        self.D = 4 * self.a ** 3 + 27 * self.b ** 2          # -discriminant / 16
        require(self.D != 0, "singular curve")
        self.F = trim([self.b, self.a, 0, 1])                 # f(y) as a polynomial

    def __repr__(self):
        return f"x^2 = y^3 + {self.a}*y + {self.b}"

    def f(self, y):
        return y ** 3 + self.a * y + self.b

    def on(self, P):
        return P is O or P[1] ** 2 == self.f(P[0])

    def point(self, y, x):
        P = (Q(y), Q(x))
        require(self.on(P), f"({y}, {x}) is not on {self}")
        return P

    def neg(self, P):
        return O if P is O else (P[0], -P[1])

    def slope(self, P, R):
        """(lambda, nu) of the line x = lambda y + nu through P and R (tangent when P = R); None if vertical."""
        (y1, x1), (y2, x2) = P, R
        if y1 != y2:
            lam = (x2 - x1) / (y2 - y1)
        elif x1 == x2 and x1 != 0:
            lam = (3 * y1 * y1 + self.a) / (2 * x1)
        else:
            return None
        return lam, x1 - lam * y1

    def add(self, P, R):
        if P is O:
            return R
        if R is O:
            return P
        line = self.slope(P, R)
        if line is None:
            return O
        lam, nu = line
        y3 = lam * lam - P[0] - R[0]
        return (y3, -(lam * y3 + nu))

    def mul(self, n, P):
        result, base = O, (P if n >= 0 else self.neg(P))
        n = abs(n)
        while n:
            if n & 1:
                result = self.add(result, base)
            base, n = self.add(base, base), n >> 1
        return result

    # --- search ---------------------------------------------------------------------------------------

    def integral(self):
        require(self.a.denominator == 1 and self.b.denominator == 1, "needs an integral model")
        return int(self.a), int(self.b)

    def integral_points(self, bound):
        """Every point with integer coordinates and y <= bound, in increasing (y, x)."""
        a, b = self.integral()
        low = -(1 + max(abs(a), abs(b)))                     # f(y) < 0 below every real root
        out = []
        for y in range(low, bound + 1):
            v = y * y * y + a * y + b
            if v >= 0:
                s = isqrt(v)
                if s * s == v:
                    out += [(Q(y), Q(-s)), (Q(y), Q(s))] if s else [(Q(y), Q(0))]
        return out

    def rational_points(self, height):
        """Points with naive height max(|num y|, den y) <= height: y = m/e^2, x = n/e^3."""
        a, b = self.integral()
        out = []
        for e in range(1, isqrt(height) + 1):
            e2, e4, e6 = e * e, e ** 4, e ** 6
            for m in range(-height, height + 1):
                if gcd(m, e) != 1:
                    continue
                v = m ** 3 + a * m * e4 + b * e6
                if v >= 0:
                    s = isqrt(v)
                    if s * s == v:
                        y = Q(m, e2)
                        out += [(y, Q(-s, e ** 3)), (y, Q(s, e ** 3))] if s else [(y, Q(0))]
        return sorted(out)

    # --- torsion and order ----------------------------------------------------------------------------

    def candidate(self, P):
        """Nagell-Lutz: a torsion point other than O has integer coordinates and x = 0 or x^2 | D."""
        y, x = P
        return (y.denominator == 1 and x.denominator == 1 and
                (x == 0 or self.D.numerator % (x.numerator ** 2) == 0))

    def nagell_lutz(self):
        a, b = self.integral()
        D = int(self.D)
        out = []
        for x in range(0, isqrt(abs(D)) + 1):
            if x and D % (x * x):
                continue
            c = b - x * x                                     # integer roots of y^3 + a y + c divide c
            roots = {0} if c == 0 else set()
            if c == 0:
                roots |= {r for r in range(-isqrt(abs(a)) - 1, isqrt(abs(a)) + 2) if r * r + a == 0}
            else:
                for d in range(1, isqrt(abs(c)) + 1):
                    if c % d == 0:
                        roots |= {d, -d, c // d, -(c // d)}
            for y in sorted(roots):
                if y ** 3 + a * y + c == 0:
                    out += [(Q(y), Q(x))] + ([(Q(y), Q(-x))] if x else [])
        return out

    def order(self, P):
        """('finite', n, multiples) or ('infinite', k, kP) with kP not a Nagell-Lutz candidate."""
        require(self.on(P), "point not on the curve")
        if P is O:
            return "finite", 1, []
        R, k, seen = P, 1, []
        while True:
            if R is O:
                return "finite", k, seen
            if not self.candidate(R):
                return "infinite", k, R
            require(len(seen) < 64, "Nagell-Lutz candidates did not close")   # cannot happen
            seen.append(R)
            R, k = self.add(R, P), k + 1

    def torsion(self):
        points = [P for P in self.nagell_lutz() if self.order(P)[0] == "finite"]
        bound = 0
        for p in self.good_primes(5):
            bound = gcd(bound, self.count_mod(p))
        require(bound % (len(points) + 1) == 0, "torsion order does not divide #E(F_p)")
        return points, bound

    def good_primes(self, count):
        a, b = self.integral()
        out, p = [], 3
        while len(out) < count:
            if all(p % q for q in range(2, isqrt(p) + 1)) and (4 * a ** 3 + 27 * b * b) % p:
                out.append(p)
            p += 2
        return out

    def count_mod(self, p):
        a, b = self.integral()
        squares = [0] * p
        for x in range(p):
            squares[x * x % p] += 1
        return 1 + sum(squares[(y ** 3 + a * y + b) % p] for y in range(p))

    # --- letters --------------------------------------------------------------------------------------

    def letters(self, P, R):
        """The line x = u(y) through P and R, its letters and the factorization of u^2 - f."""
        line = self.slope(P, R)
        require(line is not None, "vertical line: no secant letter")
        lam, nu = line
        third = self.neg(self.add(P, R))
        roots = [P[0], R[0], third[0]]
        u = trim([nu, lam])
        lhs = psub(pmul(u, u), self.F)
        rhs = pscale(pmul(pmul([-roots[0], 1], [-roots[1], 1]), [-roots[2], 1]), -1)
        require(lhs == rhs, "u^2 - f is not -(y - y1)(y - y2)(y - y3)")
        d = lam.denominator * nu.denominator // gcd(lam.denominator, nu.denominator)
        g = gcd(gcd(d, int(lam * d)), int(nu * d))
        A, B, C = d // g, int(lam * d) // g, int(nu * d) // g
        return {"line": f"x = {ptext(u)}", "letters": [form(A, -B, -C), form(A, B, C)],
                "third_point": [str(third[0]), str(third[1])], "y_roots": sorted(map(str, roots)),
                "identity": f"({ptext(u)})^2 - ({ptext(self.F)}) = -" + "".join(f"({ptext([-r, 1])})" for r in roots),
                "integer_form": {"x": A, "y": B, "1": C}, "u": [str(c) for c in u]}

    # --- the function field Q(E) = Q(y)[x]/(x^2 - f) and Miller's algorithm ---------------------------

    def fmul(self, g, h):
        (A1, B1, C1), (A2, B2, C2) = g, h
        return (padd(pmul(A1, A2), pmul(pmul(B1, B2), self.F)), padd(pmul(A1, B2), pmul(A2, B1)),
                pmul(C1, C2))

    def finv(self, g):
        A, B, C = g
        norm = psub(pmul(A, A), pmul(pmul(B, B), self.F))
        require(norm, "inverse of zero")
        return pmul(C, A), pscale(pmul(C, B), -1), norm

    def reduce(self, g):
        A, B, C = g
        common = pgcd(pgcd(A, B) if B else A, C)
        A, B, C = (pdivmod(p, common)[0] if p else [] for p in (A, B, C))
        return A, B, C

    def line_function(self, R, P):
        """l_{R,P}: the line through R and P (vertical when R = -P)."""
        line = self.slope(R, P)
        if line is None:
            return [-R[0], Q(1)], [], [Q(1)]
        lam, nu = line
        return [-nu, -lam], [Q(1)], [Q(1)]

    def vertical(self, S):
        return ([Q(1)], [], [Q(1)]) if S is O else ([-S[0], Q(1)], [], [Q(1)])

    def _chain(self, points):
        """h with div h = sum (P_i) - (sum P_i) - (k - 1) O, and sum P_i."""
        h, R = ([Q(1)], [], [Q(1)]), O
        for P in points:
            if R is O:
                R = P
                continue
            S = self.add(R, P)
            h = self.reduce(self.fmul(self.fmul(h, self.line_function(R, P)), self.finv(self.vertical(S))))
            R = S
        return h, R

    def miller(self, divisor):
        """A function with divisor sum n_i (P_i) - (sum n_i) O, for P_i != O and sum n_i P_i = O."""
        plus = [P for P, n in divisor if n > 0 for _ in range(n)]
        minus = [P for P, n in divisor if n < 0 for _ in range(-n)]
        h_plus, s_plus = self._chain(plus)
        h_minus, s_minus = self._chain(minus)
        require(s_plus == s_minus, "the points do not sum to O: the divisor is not principal")
        return self.reduce(self.fmul(h_plus, self.finv(h_minus)))

    def divisor_of(self, h, support):
        """Exact orders of h at the given points; raises if h has a zero or pole elsewhere except O."""
        A, B, C = self.reduce(h)
        numerator = psub(pmul(A, A), pmul(pmul(B, B), self.F))
        require(numerator and C, "zero function")
        orders = {}
        rest_n, rest_c = numerator, C
        for y0 in sorted({P[0] for P in support}):
            x0sq = self.f(y0)
            k = min(order_at(A, y0) if A else 10 ** 9, order_at(B, y0) if B else 10 ** 9)
            unit = [Q(1)]
            for _ in range(k):
                unit = pmul(unit, [-y0, Q(1)])
            A1 = pdivmod(A, unit)[0] if A else []
            B1 = pdivmod(B, unit)[0] if B else []
            m = order_at(psub(pmul(A1, A1), pmul(pmul(B1, B1), self.F)), y0)
            c = order_at(C, y0)
            if x0sq == 0:
                orders[(y0, Q(0))] = 2 * k - 2 * c + m
            else:
                x0 = Q(isqrt(x0sq.numerator), isqrt(x0sq.denominator))
                require(x0 * x0 == x0sq, "support point is not rational")
                at = lambda x: peval(A1, y0) + peval(B1, y0) * x  # noqa: E731
                zero_p, zero_q = at(x0) == 0, at(-x0) == 0
                require(not (zero_p and zero_q), "A and B share a factor at a support point")
                orders[(y0, x0)] = k - c + (m if zero_p else 0)
                orders[(y0, -x0)] = k - c + (m if zero_q else 0)
                require(m == 0 or zero_p or zero_q, "norm vanishes off the fibre")
            for _ in range(order_at(rest_n, y0)):
                rest_n = pdivmod(rest_n, [-y0, Q(1)])[0]
            for _ in range(order_at(rest_c, y0)):
                rest_c = pdivmod(rest_c, [-y0, Q(1)])[0]
        require(len(rest_n) == 1 and len(rest_c) == 1, "h has a zero or pole outside the support and O")
        orders = {P: n for P, n in orders.items() if n}
        orders[O] = -sum(orders.values())
        return orders

    def check_miller(self, divisor):
        h = self.miller(divisor)
        expected = {}
        for P, n in divisor:
            expected[P] = expected.get(P, 0) + n
        expected = {P: n for P, n in expected.items() if n}
        expected[O] = -sum(expected.values())
        found = self.divisor_of(h, [P for P, _ in divisor])
        require(found == expected, f"divisor mismatch: {found} != {expected}")
        return h


def form(A, B, C):
    """Text of A x + B y + C."""
    parts = []
    for coeff, mono in ((A, "x"), (B, "y"), (C, "")):
        if coeff:
            mag = abs(coeff)
            body = (mono if mag == 1 and mono else f"{mag}{'*' if mono else ''}{mono}")
            parts.append(("- " if coeff < 0 else "+ ") + body)
    text = " ".join(parts)
    return text[2:] if text.startswith("+ ") else "-" + text[2:]


def show(P):
    return "O" if P is O else f"({P[0]}, {P[1]})"


def function_text(h):
    A, B, C = h
    return f"(({ptext(A)}) + ({ptext(B)})*x) / ({ptext(C)})"


# --- engine factorization of secant identities ---------------------------------------------------------

def engine_factor(curve, info):
    """polynomial_factor on D^2 (u^2 - f), checked against the three roots and replayed."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import mcp_client
    A, B, C = info["integer_form"]["x"], info["integer_form"]["y"], info["integer_form"]["1"]
    text = f"({ptext([Q(C), Q(B)])})^2 - {A * A}*({ptext(curve.F)})"
    reply = mcp_client.call([["polynomial_factor", {"polynomial": text}]])[0]
    require(not reply.get("isError") and reply.get("product_checked"), f"engine refused {text}: {reply}")
    roots = []
    for item in reply["factors"]:
        f = item["factor"].replace(" ", "")
        require(item["irreducible"] == "certified", f"factor {f} not certified irreducible")
        coeffs = linear(f)
        roots += [Q(-coeffs[0], coeffs[1])] * int(item["exponent"])
    require(sorted(roots) == sorted(map(Q, info["y_roots"])), f"engine factors {reply['factors']}")
    reply.pop("isError", None)
    checker = Path(__file__).resolve().parents[2] / "Riemann-Encabulator-2/verification/check_polynomial.py"
    done = subprocess.run([sys.executable, "-I", str(checker), "/dev/stdin"], input=json.dumps(reply),
                          capture_output=True, text=True, check=True)
    return text, json.loads(done.stdout.strip().splitlines()[-1])


def linear(text):
    """Coefficients [c0, c1] of a linear polynomial in y written as e.g. 'y - 4' or '2*y + 1'."""
    import re
    m = re.fullmatch(r"(-?\d*)\*?y([+-]\d+)?", text)
    require(m is not None, f"not linear in y: {text}")
    c1 = {"": 1, "-": -1}.get(m[1], None)
    c1 = int(m[1]) if c1 is None else c1
    return [int(m[2] or 0), c1]


# --- acceptance ------------------------------------------------------------------------------------------

EXPECTED_Y = [-2, -1, 2, 4, 8, 43, 52, 5234]
EXPECTED_X = [3, 4, 5, 9, 23, 282, 375, 378661]
SECANTS = [("x - y - 5", (-2, 3), (-1, 4)), ("x - 2*y - 1", (2, 5), (4, 9)), ("x - 3*y + 1", (2, 5), (8, 23))]


def acceptance(engine):
    E = Curve(0, 17)
    pts = E.integral_points(10 ** 6)
    require(pts == [(Q(y), Q(s * x)) for y, x in zip(EXPECTED_Y, EXPECTED_X) for s in (-1, 1)],
            f"integral points differ: {pts}")
    print(f"integral points with y <= 10^6: {len(pts)}, y in {EXPECTED_Y}")
    tors, bound = E.torsion()
    require(tors == [], f"unexpected torsion {tors}")
    print(f"torsion: trivial (Nagell-Lutz candidates {len(E.nagell_lutz())}, all of infinite order; "
          f"gcd #E(F_p) over 5 good primes = {bound})")
    P1, P2 = E.point(-2, 3), E.point(-1, 4)
    for P in (P1, P2):
        kind, k, R = E.order(P)
        require(kind == "infinite", f"{show(P)} has finite order {k}")
        print(f"{show(P)} has infinite order: {k}P = {show(R)} is not a Nagell-Lutz candidate")
    for expected, A, B in SECANTS:
        info = E.letters(E.point(*A), E.point(*B))
        require(info["letters"][0] == expected, f"{info['letters']} != {expected}")
        line = f"secant {show(E.point(*A))}, {show(E.point(*B))}: letters {info['letters'][0]} and " \
               f"{info['letters'][1]}; {info['identity']}"
        if engine:
            text, summary = engine_factor(E, info)
            require(summary["status"] == "checked", summary)
            line += f"; engine factors {text}, replayed"
        print(line)
    tangent = E.letters(P1, P1)
    print(f"tangent at {show(P1)}: letters {tangent['letters'][0]} and {tangent['letters'][1]}, third point "
          f"({tangent['third_point'][0]}, {tangent['third_point'][1]})")
    P3 = E.neg(E.add(P1, P2))
    h = E.check_miller([(P1, 1), (P2, 1), (P3, 1)])
    print(f"Miller: div {function_text(h)} = (P1) + (P2) + ({show(P3)}) - 3 O")
    S = E.add(P1, P2)
    h = E.check_miller([(P1, 2), (P2, -1), (E.add(E.mul(2, P1), E.neg(P2)), -1)])
    print(f"Miller: div {function_text(h)} = 2 (P1) - (P2) - (2P1 - P2), checked")
    h = E.check_miller([(P1, 3), (E.mul(3, P1), -1), (S, 1), (E.neg(S), 1)])
    print("Miller: 3 (P1) - (3P1) + (P1 + P2) + (-(P1 + P2)) - 4 O, with a whole fibre, checked")
    for bad in ([(P1, 1), (P2, 1)], [(P1, 2)]):
        try:
            E.check_miller(bad)
        except ValueError:
            continue
        raise AssertionError("a non-principal divisor was accepted")
    print("Miller: two non-principal divisors refused")
    print("PASS. Curve checks for x^2 = y^3 + 17 hold. Generation of E(Q) and completeness beyond 10^6 "
          "are not claimed.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("command", choices=["points", "rational", "torsion", "order", "secant", "miller", "check"])
    parser.add_argument("args", nargs="*")
    parser.add_argument("--a", default="0")
    parser.add_argument("--b", default="17")
    parser.add_argument("--engine", action="store_true")
    options = parser.parse_args(argv)
    E = Curve(Q(options.a), Q(options.b))
    args = options.args
    if options.command == "check":
        acceptance(options.engine)
    elif options.command == "points":
        for P in E.integral_points(int(args[0])):
            print(show(P))
    elif options.command == "rational":
        for P in E.rational_points(int(args[0])):
            print(show(P))
    elif options.command == "torsion":
        points, bound = E.torsion()
        print(json.dumps({"curve": repr(E), "torsion": ["O"] + [show(P) for P in points],
                          "orders": [E.order(P)[1] for P in points], "gcd_points_mod_p": bound}))
    elif options.command == "order":
        kind, k, R = E.order(E.point(Q(args[0]), Q(args[1])))
        print(json.dumps({"order": k if kind == "finite" else "infinite",
                          "certificate": {"multiple": k, "point": show(R)} if kind == "infinite" else None}))
    elif options.command == "secant":
        info = E.letters(E.point(Q(args[0]), Q(args[1])), E.point(Q(args[2]), Q(args[3])))
        if options.engine:
            info["engine"] = engine_factor(E, info)[1]
        print(json.dumps(info))
    elif options.command == "miller":
        divisor = [(E.point(Q(args[i]), Q(args[i + 1])), int(args[i + 2])) for i in range(0, len(args), 3)]
        print(function_text(E.check_miller(divisor)))


if __name__ == "__main__":
    main()
