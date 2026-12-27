"""Replay the five-centre calculation of PICARD-FLAGS.

    python3 -IB roadmap/picard_flags.py --engine ../Riemann-Encabulator-2

Use ordinary upper rows and lower rows modulo degree-zero twists. The
line arithmetic is in a cyclic subgroup of order 101. Check each label,
including the type-zero leaks, before replaying the dual in RE2.
"""
import argparse
from collections import Counter, defaultdict
from copy import deepcopy
import importlib.util
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flag_incidence import INDEX, M, R, orbit_test

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def centres():
    core = (1, 2, 4, 8, -15)
    out = []
    for line in core:
        shift = (core[0]-line) % 101
        lines = tuple((x+shift) % 101 for x in core)
        # One common core label at each centre. The auxiliary
        # coefficient is forced by the free upper determinant.
        assert core[0] in lines
        bundle = lines + ((-M*shift) % 101,)
        assert sum(bundle) % 101 == 0 and len(set(bundle)) == R
        out.append(bundle)
    assert len({tuple(sorted(v)) for v in out}) == M
    assert len({sum(v[:-1]) % 101 for v in out}) == M
    for v in out:
        for w in out:
            matches = [t for t in range(101)
                       if {(x+t) % 101 for x in v[:-1]} == set(w[:-1])]
            assert len(matches) == 1
            assert tuple((x+matches[0]) % 101 for x in v[:-1]) == w[:-1]
    return out


def check(engine=None):
    flags, _ = orbit_test()
    target, columns, entries, ids = [], [], defaultdict(list), {}
    bundles = centres()
    for p, flag in flags.items():
        name = ''.join(map(str, p))
        sign = (-1)**sum(x > y for j, x in enumerate(p) for y in p[j+1:])
        target.append(["twisted", name, sign])
        for centre, bundle in enumerate(bundles):
            for i in INDEX:
                j, faces = len(columns), []
                for k in range(R):
                    if k == i+1:
                        face = ["line", k, "twisted", 0, name]
                        row = ("lower", "twisted", name)
                    else:
                        used = {i, i+1}
                        used.update(v if v <= i else v-1
                                    for v in range(1, R) if v != k and v != i+1)
                        sub = tuple(c for d, c in enumerate(flag, 1) if d in used)
                        # At omission zero the common label rules out a
                        # polar part, so the centre itself is recovered.
                        key = bundle, k, i, sub
                        label = ids.setdefault(key, str(len(ids)))
                        face = ["panel", label]
                        row = ("upper", "free", k, label)
                    entries[row].append((j, (-1)**k))
                    faces.append(face)
                columns.append(["free", f"{centre}-{name}-{i}", faces])
    lower = [r for r in entries if r[0] == "lower"]
    assert all(len(entries[r]) == M*M for r in lower)
    chosen = ("lower", "twisted", target[0][1])
    hits = dict(entries[chosen])
    dual = {chosen: 1}
    zero = 0
    for row, terms in entries.items():
        if row[:3] == ("upper", "free", 0):
            zero += 1
            (j, a), = terms
            assert a == 1
            if j in hits:
                dual[row] = -hits[j]
    assert zero == len(columns)
    pairing = Counter()
    for row, a in dual.items():
        for j, b in entries[row]:
            pairing[j] += a*b
    assert not any(pairing.values()) and target[0][-1] == 1
    goal = dict(format="encabulator/flag-descent-goal-v1", rank=R,
                columns=columns, target=target)
    if engine:
        replay(engine, goal, entries, dual)
    return len(columns), len(entries)-len(lower), len(lower), len(dual)


def replay(engine, goal, entries, dual):
    path = Path(engine) / "verification" / "check_flag_descent.py"
    spec = importlib.util.spec_from_file_location("flags", path)
    flags = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(flags)
    lin = flags.linear
    system = flags.compile_system(goal)
    mat = lin.Matrix(system["matrix"])
    labels = [tuple(row) for row in system["labels"]]
    assert set(labels) == set(entries)
    assert all(mat.by_row[i] == entries[row] for i, row in enumerate(labels))
    b = lin.vector(system["rhs"], mat.rows)
    witness = [[i, dual[row]] for i, row in enumerate(labels) if row in dual]
    cert = dict(format=lin.CERTIFICATE_FORMAT, kind="solve", matrix_sha256=mat.digest(),
                rhs_sha256=lin.sha256(lin.sparse_text(b)),
                certificate=dict(solution=None, witness=witness))
    evidence = dict(goal_sha256=system["goal_sha256"], solve=cert)
    result = flags.check(goal, evidence)
    assert result["status"] == "separated" and result["support"] == 1+M*M
    print(result)
    bad = deepcopy(evidence)
    bad["solve"]["certificate"]["witness"][0][1] *= -1
    try:
        flags.check(goal, bad)
    except flags.Rejected:
        pass
    else:
        raise AssertionError("A changed dual sign was accepted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    print(check(args.engine))
