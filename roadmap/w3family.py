"""The family E(a, u, w) of roadmap/W3.md, symbolically: R(a, b, c) of KRS (41) with a constant and c = u + w/b.

Prints the 22 arguments as rational functions of b with their degrees and the factorization of 1 - f,
and checks that every argument has degree <= 2 in b and that exactly one quadratic occurs.

    .venv/bin/python -B roadmap/w3family.py
"""
import sympy as sp

b, a, u, w = sp.symbols("b a u w")


def other(x, y):
    return sp.factor(1 + (x - 1) * y)


def arguments():
    c = u + w / b
    v = [a, b, c]
    U = [other(v[i - 1], v[i]) for i in range(3)]
    out = []
    for i in range(3):
        A, B, C = v[i], v[(i + 1) % 3], v[i - 1]
        Ui, Wv = U[i], U[i - 1]
        out += [(1, Ui), (1, Ui / (C * A)), (1, Wv / (Ui * B)), (-1, Ui / C), (1, -Wv * A / Ui),
                (-1, Wv / (Ui * B * C)), (1, A)]
    out.append((1, -a * b * c))
    return out


def main():
    Q = sp.expand(u * b**2 + (w - u + 1) * b - w)
    quadratics = set()
    for s, f in arguments():
        f = sp.factor(sp.cancel(f))
        n, d = sp.fraction(sp.cancel(f))
        deg = max(sp.degree(n, b), sp.degree(d, b))
        assert deg <= 2
        for poly in (n, d, sp.fraction(sp.cancel(1 - f))[0]):
            for fac, _ in sp.factor_list(poly, b)[1]:
                if sp.degree(fac, b) == 2:
                    quadratics.add(sp.expand(fac / sp.LC(fac, b)))
        print(f"{s:+d}  degree {deg}   f = {f}    1 - f = {sp.factor(sp.cancel(1 - f))}")
    assert quadratics == {sp.expand(Q / u)}, quadratics
    print(f"OK: 22 arguments of degree <= 2 in b; the only quadratic is Q = {Q}")


if __name__ == "__main__":
    main()
