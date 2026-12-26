"""Fill the complete nine-sum cycle. See PENCILS.md for geometry and signs.

    .venv/bin/python -B roadmap/elliptic_fill.py
    .venv/bin/python -B roadmap/elliptic_fill.py --generate /tmp/pencil-solve
    .venv/bin/python -B roadmap/elliptic_fill.py --export /tmp/five-chain.json
    .venv/bin/python -B roadmap/elliptic_fill.py --windows

Generation needs RE2 and a new directory. Export writes the rational five-chain
to a new file. Ordinary replay uses both stored solves and all signed faces.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

import encabulator
from elliptic_sums import boundary, exterior, f_boundary, nine_sum_cycle, parity, templates

STORED = Path(__file__).resolve().parent / "evidence" / "pencil-solve"


def add(chain, key, value):
    chain[key] += value
    if not chain[key]:
        del chain[key]


def axpy(chain, source, value):
    for key, coeff in source.items():
        add(chain, key, value*coeff)


def ordered(seq):
    return tuple(sorted(seq))


def deletions(seq):
    for i, x in enumerate(seq):
        yield x, seq[:i]+seq[i+1:], (-1)**i


def term(chain, kind, data, marks, value):
    assert len(set(marks)) == len(marks)
    add(chain, (kind, data, ordered(marks)), parity(marks)*value)


def evaluation(t, p, marks):
    """The two allowed J identifications used by this construction."""
    assert t not in marks
    q = sum(marks)-p
    if p == q and any(x+y == p for x, y in combinations(marks, 2)):
        t = min(t, p-t)
    return t, min(p, q)


def pencil(X, Y, w):
    assert len(X) == len(Y) == 3 and sum(X) == sum(Y)
    assert len(set(X+Y+(w,))) == 7
    return X, Y, w


def faces(key):
    """Yield the ten signed faces before merging. None means nonsimple."""
    kind, data, S = key
    assert len(S) == len(set(S)) == 5
    for x, U, sign in deletions(S):
        if kind == "P":
            X, Y, w = pencil(*data)
            assert w in S and len(set(S) & set(X)) == len(set(S) & set(Y)) == 2
            if x == w:
                p = sum(i for i in U if i in X)
                t = sum(U)-sum(X)
                yield ("J", evaluation(t, p, U), U), -sign
                yield ("R", data, U), sign
            else:
                yield ("P", data, U), -sign
                fibre = X if x in X else Y
                yield ("T", ordered(i for i in fibre if i != x), U), sign
        elif kind == "Q":
            t, p = data
            assert t in S
            if x == t:
                yield ("J", evaluation(t, p, U), U), -sign
                yield None, sign
            else:
                # Forgetting and then reversing three flags changes the sign.
                yield ("T", ordered((t, sum(U)-t-p)), U), sign
                yield ("T", ordered((t, p-x)), U), sign
        elif kind in ("T", "R"):
            yield (kind, data, U), -sign
            if kind == "R":
                X, Y, w = pencil(*data)
                assert set(S) <= set(X+Y)
                label = sum(X)-w-x
            elif x in data:
                yield None, sign
                continue
            else:
                label = sum(data)-x
            yield ("F", label, U), sign
        else:
            assert kind == "F"
            yield ("F", data, U), -sign
            yield None, sign


def differential(chain):
    result = Counter()
    for key, value in chain.items():
        for face, sign in faces(key):
            if face is not None:
                add(result, face, value*sign)
    return result


def target():
    c, h = nine_sum_cycle()
    z = Counter()
    for (a, b, x, y), v in c.items():
        term(z, "T", (a, b), (a, b, x, y), v)
    for (t, S), v in h.items():
        term(z, "F", t, S, v)
    return z


def normal_coordinates(z):
    """Read the C part and verify all T and F equations of a normal cycle."""
    c, h = Counter(), Counter()
    for (kind, data, S), v in z.items():
        if kind == "F":
            h[data, S] = v
            continue
        assert kind == "T", (kind, data, S)
        a, b = data
        assert a < b and a in S and b in S
        x, y = ordered(set(S)-{a, b})
        c[a, b, x, y] = parity((a, b, x, y))*v
    top, low = boundary(c, int)
    assert not top and f_boundary(h) == {k: -v for k, v in low.items()}
    return c


def block_totals(z):
    """Four times each block total. Keep every orbit, including auxiliary ones."""
    totals = Counter()
    for (a, b, x, y), v in normal_coordinates(z).items():
        s = x+y
        pairs = ((a, s-a), (b, s-b), (x, y))
        orbits = tuple(map(ordered, pairs))
        assert len(set(orbits)) == 3 and all(i != j for i, j in orbits)
        sign = parity(orbits)*parity(pairs[0])*parity(pairs[1])
        add(totals, (s, ordered(orbits)), sign*v)
    return totals


def pairs(radius=4):
    groups = defaultdict(list)
    for X in combinations(range(-radius, radius+1), 3):
        for Y in groups[sum(X)]:
            if set(X).isdisjoint(Y):
                yield X, Y
        groups[sum(X)].append(X)


def column(X, Y, w=5):
    """P(w ∧ ∂X ∧ ∂Y), followed by cancellation of J and R and normalization."""
    data = pencil(X, Y, w)
    out = Counter()
    for _, U, sx in deletions(X):
        for _, V, sy in deletions(Y):
            term(out, "P", data, (w,)+U+V, sx*sy)
            t = sum(U+V)-sum(X)
            term(out, "Q", (t, sum(U)), (t,)+U+V, -sx*sy)
    for _, V, sy in deletions(Y):
        term(out, "R", data, X+V, sy)
    for (kind, roots, S), v in differential(out).items():
        assert kind in ("T", "F")
        if kind == "T" and roots[0] not in S:
            term(out, "T", roots, (roots[0],)+S, v)
    return out


def fixed_sum(z):
    """Fill all remaining zero-sum planes, then cone the last F cycle."""
    out = Counter()
    c = normal_coordinates(z)
    assert not block_totals(z)
    blocks = set()
    for a, b, x, y in c:
        s = x+y
        blocks.add((s, ordered((ordered((a, s-a)), ordered((b, s-b)), (x, y)))))
    for s, triple in sorted(blocks):
        # The first and second rotations have slots (2,0,-2) and (-2,2,0).
        slots = []
        for i in range(3):
            (a, _), (b, _), (x, y) = triple[i:]+triple[:i]
            slots.append(parity((a, b))*c[min(a, b), max(a, b), x, y])
        assert sum(slots) == 0
        for i, amount in enumerate((-slots[2], slots[1])):
            (t, u), A, B = triple[i:]+triple[:i]
            for v, sign in ((t, 1), (u, -1)):
                term(out, "Q", (v, s), (v,)+A+B, sign*Fraction(amount, 2))
    remaining = z.copy()
    axpy(remaining, differential(out), -1)
    for (kind, t, S), v in remaining.items():
        assert kind == "F"
        if 0 not in S:
            term(out, "F", t, (0,)+S, -v)
    assert differential(out) == z
    return out


def solve(cols, rhs, folder, generate):
    rows = sorted(set(rhs).union(*cols))
    index = {x: i for i, x in enumerate(rows)}
    entries = sorted((index[key], j, v) for j, col in enumerate(cols) for key, v in col.items())
    A = encabulator.canonical(len(rows), len(cols), entries) + b"\n"
    vector = dict(format="encabulator/sparse-vector-v1", length=len(rows),
                  entries=[[i, str(rhs[k])] for i, k in enumerate(rows) if rhs[k]])
    B = (json.dumps(vector, separators=(",", ":"))+"\n").encode()
    a, b, sol = (folder/(name+".json") for name in ("matrix", "target", "solve"))
    if generate:
        folder.mkdir(exist_ok=False)
        a.write_bytes(A)
        b.write_bytes(B)
        encabulator.run("solve", a, b, "--out", sol)
        replay = encabulator.check(sol, a, b)
        assert replay["checked"] and replay["replay"]["verdict"] == "solution"
    assert a.read_bytes() == A and b.read_bytes() == B
    cert = json.loads(sol.read_bytes())
    assert cert["kind"] == "solve" and cert["certificate"]["witness"] is None
    weights = [(i, Fraction(v)) for i, v in cert["certificate"]["solution"]]
    assert len({i for i, _ in weights}) == len(weights)
    result = Counter()
    for i, v in weights:
        assert type(i) is int and 0 <= i < len(cols) and v
        axpy(result, cols[i], v)
    assert result == rhs
    print(f"rows={len(rows)} columns={len(cols)} entries={len(entries)} selected={len(weights)}")
    return weights


def encode(chain):
    labels = [[kind, data, S, str(v)] for (kind, data, S), v in sorted(chain.items())]
    return (json.dumps(labels, separators=(",", ":"))+"\n").encode()


def fill(folder=STORED, generate=False):
    z = target()
    params = list(pairs())
    lifts = [column(*pair) for pair in params]
    cols = [block_totals(differential(y)) for y in lifts]
    weights = solve(cols, block_totals(z), folder, generate)
    out = Counter()
    for i, value in weights:
        print(params[i], value)
        axpy(out, lifts[i], value)
    difference = z.copy()
    axpy(difference, differential(out), -1)
    axpy(out, fixed_sum(difference), 1)
    # Exact equality of all four-faces. No projection to the solve rows here.
    assert differential(out) == z
    labels = sorted(out)
    weights = solve([differential({k: 1}) for k in labels], z, folder/"full", generate)
    assert {labels[i]: v for i, v in weights} == out
    archive = folder/"full/chain.json"
    if generate:
        archive.write_bytes(encode(out))
    assert archive.read_bytes() == encode(out)
    counts = Counter(k for k, _, _ in out)
    print("five-cubes", len(out), sorted(counts.items()))
    print("verified", len(z), "target terms, zero extra rows")
    return out


def generate_to(dest):
    """Publish neither solve until the complete lift has passed."""
    if dest.exists():
        raise FileExistsError(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=dest.parent) as tmp:
        staged = Path(tmp)/"pencil-solve"
        result = fill(staged, generate=True)
        dest.mkdir(exist_ok=False)
        for item in staged.iterdir():
            item.rename(dest/item.name)
    return result


def window(n):
    """Compare the full kernel in [-n,n] with the image supported there."""
    from flint import fmpz_mat

    def rank(cols, rows):
        return fmpz_mat([[col[r] for col in cols] for r in rows]).rank()

    points = range(-n, n+1)
    blocks = list(templates(points, range(-2*n, 2*n+1), int))
    W = [exterior(t) for _, t in blocks]
    L = [block_totals(differential(column(X, Y, n))) for X, Y in pairs(n-1)]
    for col in L:
        image = Counter()
        for (_, triple), v in col.items():
            axpy(image, exterior(triple), v)
        assert not image
    outer = set().union(*L) - set(blocks)
    a = rank(W, combinations(points, 3))
    b = rank(L, sorted(outer))
    c = rank(L, sorted(outer.union(blocks)))
    print("radius, blocks, rank W, pencils, rank outside, rank all, filled",
          n, len(blocks), a, len(L), b, c, c-b)
    assert c-b == len(blocks)-a
    return len(blocks), a, len(L), b, c


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", type=Path)
    parser.add_argument("--export", type=Path)
    parser.add_argument("--windows", action="store_true")
    args = parser.parse_args()
    chain = generate_to(args.generate) if args.generate else fill()
    if args.export:
        with args.export.open("xb") as stream:
            stream.write(encode(chain))
    if args.windows:
        for radius in range(5, 9):
            window(radius)
