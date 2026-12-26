"""Replay the elliptic flag suspension in two overlapping apartments.

    python3 -IB roadmap/stable_flags.py --engine ../Riemann-Encabulator-2

Use the upgraded B9 and B10 checks on full flags *before* identifying
opposite panels by bundle isomorphisms. No global minimum is measured.
"""
import argparse
from collections import Counter
import importlib.util
from itertools import permutations
from math import factorial
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def apartment(r, shear):
    """H has basis e_0,...,e_(r-2). W in H is the coordinate-sum kernel.

    The last vector b is e_(r-1) or e_(r-1) + e_0. A prefix space is
    indexed by its coordinate set and whether the shear is still visible.
    """
    col = {}
    for p in permutations(range(r)):
        flag = []
        prefix = 0
        for i in p[:-1]:
            prefix |= 1 << i
            flag.append((prefix, int(shear and (prefix >> (r-1)) and not (prefix & 1))))
        f = tuple(flag)
        assert f not in col
        col[f] = sign(p)
    return col


def faces(flag):
    return {flag[:j]+flag[j+1:]: (-1)**j for j in range(len(flag))}


def packets(column, r):
    # Intersect the successive subspaces with H. Exactly one dimension
    # jump is lost. No auxiliary flag is discarded.
    packets = [Counter() for _ in range(r)]
    mask = (1 << (r-1))-1
    for f, a in column.items():
        cuts = [0] + [v & mask for v, _ in f] + [mask]
        j, = [i for i in range(r) if cuts[i] == cuts[i+1]]
        base = tuple((v, 0) for i, v in enumerate(cuts[1:], 0) if i != j and v != mask)
        assert len(base) == r-2
        packets[j][base] += a
    return packets


def apply(columns, x):
    y = Counter()
    for f, a in x.items():
        for g, b in columns[f].items():
            y[g] += a*b
    return {g: b for g, b in y.items() if b}


def check(r, engine=None):
    cols = [apartment(r, i) for i in (0, 1)]
    c = apartment(r-1, 0)
    h = (2**(r-1)-1, 0)
    inside = {f+(h,): a for f, a in c.items()}
    fs = sorted(set(cols[0]) | set(cols[1]))
    assert len(fs) == 3*factorial(r)//2
    d = {f: faces(f) for f in fs}
    for col in cols:
        assert not apply(d, col)
        assert {f: a for f, a in col.items() if f[-1] == h} == inside
        for j, packet in enumerate(packets(col, r)):
            assert dict(packet) == {f: (-1)**(r-1-j)*a for f, a in c.items()}
    leak = apply(d, inside)
    assert len(leak) == len(c) and all(f[-1] != h for f in leak)
    wrong = dict(cols[0])
    wrong[next(iter(wrong))] *= -1
    assert apply(d, wrong)
    if engine:
        # B9 on the full cycle space of the union, with all faces.
        full = engine.coverage(fs, cols, d)
        assert (full["wanted"], full["covered"], full["missing"]) == (2, 2, 0)
        # Keep the link equations within each final hyperplane. This
        # deliberately weaker next map allows the inside vector as target.
        local = {f: {g: b for g, b in d[f].items() if g[-1] == f[-1]} for f in fs}
        report = engine.coverage(sorted(inside), cols, local)
        assert (report["wanted"], report["rank_A"], report["rank_out"],
                report["covered"], report["missing"]) == (1, 2, 2, 0, 1)
        try:
            engine.coverage(fs, [wrong], d)
        except engine.Rejected:
            pass
        else:
            raise AssertionError("B9 accepted the wrong sign")
        # B10 splits each incidence by the final hyperplane of its flag.
        local_d = {f: {(f[-1], g): b for g, b in d[f].items()} for f in fs}
        glue = {row: {row[1]: 1} for col in local_d.values() for row in col}
        joint = engine.joint_cancellation(local_d, glue, cols[0])
        assert joint["status"] == "joint_cancellation_only"
        assert not joint["GHx"] and len(joint["Hx"]) == factorial(r)
        assert engine.joint_cancellation(local_d, glue, wrong)["status"] == "failed_cycle"
    return len(inside), len(cols[0])-len(inside), len(fs)


def load_engine(root):
    path = root / "verification" / "check_relative_image.py"
    spec = importlib.util.spec_from_file_location("relative_image", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    for degree in range(3, 7):
        a, b, union = check(degree, tool)
        print(f"r={degree} prescribed={a} other={b} union={union} B9_B10={bool(tool)}")
