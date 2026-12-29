"""BS99–103. Run python3 -IB roadmap/split_fillings.py [--engine /path/to/RE2].

Exact signed deletion on products of two projective binary spaces. Labels
are exponents in free abelian subgroups. We work BEFORE imposing any extra
relations of the ambient four-space. Check every exterior coordinate.
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
from itertools import combinations, permutations
import json
from math import lcm
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

PIN = "1b7745ee5c496eb18554e4c97ec833877a45f3b6e8b95ddae2cc44a87031e446"


def engine(root):
    path = Path(root) / "verification/check_relative_image.py"
    if hashlib.sha256(path.read_bytes()).hexdigest() != PIN:
        raise ValueError("unexpected RE2 relative-image checker")
    return runpy.run_path(str(path))


def add(x, y):
    return tuple(i + j for i, j in zip(x, y, strict=True))


def neg(x):
    return tuple(-i for i in x)


def parity(p):
    return (-1) ** sum(a > b for a, b in combinations(p, 2))


def axpy(a, b, c=1):
    for i, x in b.items():
        a[i] = a.get(i, 0) + c * x
        if not a[i]:
            del a[i]


def combine(cols, coeff):
    a = {}
    for i, x in coeff.items():
        axpy(a, cols[i], x)
    return a


@lru_cache(None)
def label(t):
    """Translation, inversion (minus), all permutations and odd stabilizers."""
    if len(set(t)) < len(t) or len(t) < 2:
        return (), 0
    best, signs = None, set()
    for p in permutations(range(len(t))):
        s = parity(p)
        w = tuple(add(t[j], neg(t[p[0]])) for j in p)
        for k, u in ((s, w), (-s, tuple(map(neg, w)))):
            if best is None or u < best:
                best, signs = u, {k}
            elif u == best:
                signs.add(k)
    return (best, signs.pop()) if len(signs) == 1 else ((), 0)


@lru_cache(None)
def d(t):
    out = {}
    for j in range(len(t)):
        k, s = label(t[:j] + t[j + 1:])
        if s:
            axpy(out, {k: s}, (-1) ** j)
    return out


def tensor_d(t):
    x, y = t
    out = {(a, y): v for a, v in d(x).items()}
    axpy(out, {(x, b): v for b, v in d(y).items()}, (-1) ** len(x))
    return out


def cycles(rows, boundary):
    """An exact kernel basis with lifts, using a fixed order of the columns."""
    pivots = {}
    for r in rows:
        a = {k: Q(x) for k, x in boundary[r].items()}
        v = {r: Q(1)}
        while a:
            p = min(a)
            if p not in pivots:
                h = 1 / a[p]
                pivots[p] = ({k: x*h for k, x in a.items()},
                             {k: x*h for k, x in v.items()})
                break
            b, w = pivots[p]
            h = -a[p]
            axpy(a, b, h)
            axpy(v, w, h)
        else:
            assert not combine(boundary, v)
            yield v


def fill_triangles(z):
    """Explicit associativity proof. This routine uses no rank computation."""
    assert not combine({t: d(t) for t in z}, z)
    scale = lcm(*(x.denominator for x in z.values()))
    word = []
    for (a, b, c), q in z.items():
        letters = (add(b, neg(a)), add(c, neg(b)), add(a, neg(c)))
        if q < 0:
            letters = tuple(map(neg, letters))
        word.extend(letters * abs(int(q * scale)))
    counts = Counter(word)
    assert all(counts[x] == counts[neg(x)] for x in counts)
    fill = {}
    while word:
        j = word.index(neg(word[0]), 1)
        for i in range(j - 1, 0, -1):
            x, y = word[i:i + 2]
            o = (0,) * len(x)
            p = o
            for v in word[:i]:
                p = add(p, v)
            for u, v, s in ((x, y, -1), (y, x, 1)):
                t, sign = label((o, p, add(p, u), add(add(p, u), v)))
                if sign:
                    axpy(fill, {t: sign}, Q(s, scale))
            word[i], word[i+1] = y, x
        assert word[0] == neg(word[1])
        del word[:2]
    assert combine({t: d(t) for t in fill}, fill) == z
    return fill


def cells(points, size):
    return sorted({k for w in combinations(points, size) for k, s in [label(w)] if s})


def window(points):
    edges, tri, tet = (cells(points, n) for n in (2, 3, 4))
    boundary = {r: d(r) for r in tri}
    kernel = list(cycles(tri, boundary))
    repairs = [fill_triangles(z) for z in kernel]
    return edges, tri, tet, repairs


def stats(rows, columns, re2=None):
    union = sorted(set(rows).union(*columns))
    E = {r: tensor_d(r) for r in union}
    assert all(not combine(E, c) for c in columns)

    def rank(cols):
        return len(cols) - len(list(cycles(range(len(cols)), cols)))

    inner = set(rows)
    a = rank(columns)
    o = rank([{i: v for i, v in c.items() if i not in inner} for c in columns])
    w = rank([E[t] for t in rows])
    out = dict(inside=len(rows), outside=len(union)-len(rows), columns=len(columns),
               rank_W=w, rank_A=a, rank_out=o, wanted=len(rows)-w,
               covered=a-o, missing=len(rows)-w-a+o)
    if re2:
        assert re2["coverage"](rows, columns, E) == out
    return out


def paired(left, right, re2=None, witness=None):
    e, t, u, f = window(left)
    a, b, c, g = window(right)
    def cross(x, y):
        return [(i, j) for i in x for j in y]
    rows = cross(e, b) + cross(t, a)
    short = cross(e, c) + cross(t, b) + cross(u, a)
    xtra = sorted(set().union(*f) - set(u))
    ytra = sorted(set().union(*g) - set(c))
    full = short + cross(xtra, a) + cross(e, ytra)
    cols = list(map(tensor_d, full))
    before = stats(rows, cols[:len(short)], re2)
    after = stats(rows, cols, re2)
    assert after["missing"] == 0
    if re2 and before["missing"]:
        # Exhibit the same cycle on both sides, including all outside rows.
        for z in cycles(rows, {r: tensor_d(r) for r in rows}):
            if re2["_solve"](cols[:len(short)], z) is None:
                y = re2["_solve"](cols, z)
                assert y and combine(cols, y) == z
                if witness is not None:
                    witness.update(
                        cycle=[[t, str(q)] for t, q in sorted(z.items())],
                        filling=[[full[i], str(q)] for i, q in sorted(y.items())],
                    )
                break
        else:
            raise AssertionError("no deficient witness")
    return before, after


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine")
    parser.add_argument("--witness", action="store_true", help="include the cycle and its filling")
    parser.add_argument("--points", type=Path, help="JSON pair of lists of integer vectors")
    args = parser.parse_args()
    if args.witness and not args.engine:
        parser.error("--witness requires --engine")
    re2 = engine(args.engine) if args.engine else None
    witness = {} if args.witness else None
    if args.points:
        data = json.loads(args.points.read_text())
        left, right = [[tuple(x) for x in t] for t in data]
        for points in (left, right):
            if (not points or len(set(points)) != len(points)
                    or len({len(v) for v in points}) != 1 or not points[0]
                    or not all(type(a) is int for v in points for a in v)):
                parser.error("use distinct integral vectors of fixed positive length in each plane")
        result = paired(left, right, re2, witness)
    else:
        result = check(re2, witness)
    print(json.dumps(dict(ranks=result, witness=witness) if args.witness else result, sort_keys=True))


def check(re2=None, witness=None):
    return paired([(x,) for x in (0, 3, 5, 6, 7, 11)], [(x,) for x in (0, 1, 2, 4)], re2, witness)


if __name__ == "__main__":
    main()
