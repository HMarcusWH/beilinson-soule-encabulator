"""Check for roadmap §3, point 2: in every near-instance on the Mordell-Weil alphabet, the only prime
outside the alphabet is a factor of 1 + abc.

A near-instance has a a secant symbol, U and V among the candidates, and a, b, c and W all symbols
(mordell_weil.py, round 2). The script compares the primes missing from all 22 arguments with those of
1 + abc, and counts the near-instances where they coincide and there is exactly one.

Run from the repository root:  .venv/bin/python -B roadmap/check_one_plus_abc.py [y-values]
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import encoder2  # noqa: E402
import mordell_weil as M  # noqa: E402

B, P = M.B, M.P


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    P.divisor, B.CONTENT = encoder2.divisor, True
    letters, _, seeds = M.alphabet(count)
    L = {str(f) for f in letters}

    def outside(poly):
        return {str(f) for f, _ in poly.factor()[1] if str(f) not in L and str(-f) not in L}

    cand = dict(seeds)
    for a in seeds.values():
        for u in seeds.values():
            b = B.solve(u, a)
            if b is not None and B.symbol(b, L):
                cand.update(B.orbit(b))
    same = total = 0
    for a in seeds.values():
        for u in cand.values():
            b = B.solve(u, a)
            if b is None or not B.symbol(b, L):
                continue
            for v in cand.values():
                c = B.solve(v, b)
                if c is None or not B.symbol(c, L):
                    continue
                w = P.other(c, a)
                if not w[0] or not B.symbol(w, L):
                    continue
                extra = outside(a[1] * b[1] * c[1] + a[0] * b[0] * c[0])
                need = set()
                for _, t in P.rel22(a, b, c):
                    for poly in (t[0], t[1], t[1] - t[0]):
                        need |= outside(poly)
                total += 1
                same += need == extra and len(extra) == 1
    print(f"y-values={count}: near-instances={total}; only new prime is the factor of 1+abc in {same}")
    assert same == total


if __name__ == "__main__":
    main()
