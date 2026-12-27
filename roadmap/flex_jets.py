"""Eliminate simultaneous translations 3e_P and 3e_Q - e_P over Q.

    .venv/bin/python -B roadmap/flex_jets.py

See FOUR-PATTERNS §§5–6. All equations are over a rational function field.
The choice of local parameter uses the invariant differential at every point.
"""
from functools import reduce
from itertools import combinations
from math import comb

from sympy import QQ
from sympy.polys.fields import field

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def equations():
    field2, s, j = field("s,j", QQ)
    r = s*j
    b = -r*(s+2-j)/2
    d = 1+s*(2-j)/b
    h = j-1
    x0 = field2(QQ(1, 3))
    p = 2*b-x0
    x, y = x0+r, b+(1+s)*r
    xr = h**2-x-x0
    yr = h*(xr-x0)-b
    for xx, yy in [(x0, b), (x, y), (xr, yr)]:
        assert yy**2 == (xx-x0)**3+(xx-x0+b)**2

    # Check the slope G(A-Q) at A=O against its quotient definition.
    # The reflected line has slope -h. Both constant rows subtract that value.
    gx = [x-xr, -2*y, 3*x**2+p, -4*x*y]
    gy = [-y+yr, 3*x**2+p, -6*x*y, 4*y**2+2*x*(3*x**2+p)]
    slope = [-h, r, b-y, x**2-x0**2]
    for i in range(4):
        assert sum(gx[a]*slope[i-a] for a in range(i+1)) == gy[i]

    def root_jet(xx, yy, order):
        # Series of u/t starting at 1. Use x' = 2Y and Y' = 3x^2+p.
        X, Y = [xx-x0], [yy]
        for i in range(order):
            square = sum(X[a]*X[i-a] for a in range(i+1))
            X.append(2*Y[i]/(i+1))
            Y.append((3*square+2*X[i]+(2*b if not i else 0))/(i+1))
        m, u = [], [field2.one]
        for i in range(order+1):
            square = sum(X[a]*X[i-a] for a in range(i+1))
            m.append(d*X[i]/b+(square-b*X[i]+2*X[i]-2*Y[i])/b**2)
            if i == 0:
                m[0] += d+1+2/b
                assert m[0] == d+1
            else:
                u.append((m[i]+sum((m[a]-d*u[a])*u[i-a]
                                   for a in range(1, i)))/(d-1))
        return u

    _, u1, u2, u3 = root_jet(x, y, 3)
    _, w1 = root_jet(x0, b, 1)
    assert w1 == 2

    def values(a):
        c = -(u2+a*u1)/(1-1/d)
        av, cv = a+u1, c/d

        def at_q(t, f):
            return -y-t*x-f*slope[0]

        def at_p(t, f):
            return -yr-y+t*(xr-x)-f*slope[0]

        def at_o(t, f):
            return [-3*x**2-p-2*y*t+f*r,
                    6*x*y+t*(3*x**2+p)+f*(b-y),
                    -4*y**2-2*x*(3*x**2+p)-4*t*x*y+f*(x**2-x0**2)]

        q = at_q(av, cv)-at_q(a, c)+c*u1-a*u2-u3
        v = at_p(av, cv)-at_p(a, c)/d+w1*c/d
        origin, second = at_o(a, c), at_o(av, cv)
        # For n=0 eliminate the extra additive constant in V by subtraction.
        yield [q-v]+origin
        for n in (1, 2, 3):
            yield [q, v]+origin[:3-n]+second[:n-1]

    return s, j, list(zip(values(field2.zero), values(field2.one)))


def check():
    s, j, rows = equations()
    assert len(rows) == 4
    powers = [(2, 20), (5, 21), (4, 14), (3, 14)]
    for (intercept, at_one), (lo, hi) in zip(rows, powers, strict=True):
        assert len(intercept) == len(at_one) == 4
        # The determinant is unchanged on adding the first column to the second.
        minors = []
        for i, k in combinations(range(4), 2):
            f = (intercept[i]*at_one[k]-intercept[k]*at_one[i]).numer
            assert f
            # Remove only monomial factors in the two nonzero parameters.
            ms = f.monoms()
            minors.append(f.exquo((s**min(t[0] for t in ms)*j**min(t[1] for t in ms)).numer))
        assert len(minors) == comb(4, 2)
        results = [minors[-1].resultant(m) for m in minors[:-1]]
        common = reduce(lambda f, g: f.gcd(g), results).monic()
        z = common.ring.gens[0]
        assert common == z**lo*(z-2)**hi*(z-QQ(2, 3))**6
        restricted = [m.evaluate(1, QQ(2, 3)) for m in minors]
        common = reduce(lambda f, g: f.gcd(g), restricted).monic()
        assert common == (common.ring.gens[0]+QQ(2, 3))**2
    s0, j0 = QQ(-2, 3), QQ(2, 3)
    assert -s0*j0*(s0+2-j0)/2 == QQ(4, 27)
    return powers


if __name__ == "__main__":
    print(check())
