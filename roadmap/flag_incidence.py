"""Exact lower incidences and exterior equations in FLAG-INCIDENCE.md.

    python3 -IB roadmap/flag_incidence.py --engine ../Riemann-Encabulator-2

Compute the actual diagonal orbits of full and partial core flags. Encode
the mixed refinements, replay a dual certificate in RE2, and mutate a sign.
The alternating apartment at one vertex is a link cycle, not a global input.
"""
import argparse
from collections import Counter, defaultdict
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
import importlib.util
from itertools import combinations, permutations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

# Flag directions are columns. Work over Q, hence over Qbar.
B = ((11, 7, 19, 53, 47),
     (5, 23, 3, 31, 41),
     (29, 61, 43, 13, 17),
     (37, 71, 79, 83, 97),
     (101, 2, 67, 59, 73))
M = len(B)
R = M + 1
INDEX = tuple(range(M))


@lru_cache(None)
def minor(rows, cols):
    if not rows:
        return 1
    return sum((-1)**i * B[rows[0]][c] * minor(rows[1:], cols[:i] + cols[i+1:])
               for i, c in enumerate(cols))


@lru_cache(None)
def graph(cols):
    """Write the subspace as the columns of [I; G], by Cramer's rule."""
    d = len(cols)
    top = INDEX[:d]
    return tuple(tuple(Fraction(minor(top[:j] + (i,) + top[j+1:], cols),
                                minor(top, cols)) for j in top) for i in INDEX[d:])


def key(flag):
    """A complete invariant under simultaneous diagonal change of basis."""
    d = len(flag[0])
    g = graph(flag[0])
    scales = [a/g[0][0] for a in g[0]] + [1/row[0] for row in g]
    return tuple((len(c), tuple(a * scales[i] / scales[j]
                                for i, row in enumerate(graph(c), len(c))
                                for j, a in enumerate(row))) for c in flag)


def orbit_test():
    minors = 0
    for d in range(1, R):
        for rows in combinations(INDEX, d):
            for cols in combinations(INDEX, d):
                assert minor(rows, cols)
                minors += 1
    classes = defaultdict(set)
    flags = {}
    for p in permutations(INDEX):
        flag = tuple(tuple(sorted(p[j:])) for j in range(1, M))
        for omit in INDEX:
            sub = tuple(c for j, c in enumerate(flag, 1) if j != omit)
            classes[(omit, key(sub))].add(sub)
        flags[p] = flag
    assert all(len(s) == 1 for s in classes.values())
    return flags, (minors, len(classes))


def signed_goal(flags, engine=None):
    """Recover the surviving core subspaces from every upper panel."""
    cols, target, labels = [], [], {}
    entries = defaultdict(list)
    for p, flag in flags.items():
        name = ''.join(map(str, p))
        sign = (-1)**sum(x > y for j, x in enumerate(p) for y in p[j+1:])
        target.append(["free", name, sign])
        for i in INDEX:
            faces = []
            j = len(cols)
            for k in range(R):
                if k == i+1:
                    # The line steps second in the coordinate refinement.
                    f = ["line", i+1, "free", 0, name]
                    entries["lower", "free", name].append((j, (-1)**k))
                else:
                    # Intersect with and project to the core. The mixed
                    # vertex records both F_i and F_{i+1}.
                    used = {i, i+1}
                    used.update(v if v <= i else v-1
                                for v in range(1, R) if v != k and v != i+1)
                    sub = tuple(c for d, c in enumerate(flag, 1) if d in used)
                    label = labels.setdefault((k, i, sub), str(len(labels)))
                    f = ["panel", label]
                    entries["upper", "free", k, label].append((j, (-1)**k))
                faces.append(f)
            cols.append(["free", f"{name}-{i}", faces])
    goal = dict(format="encabulator/flag-descent-goal-v1", rank=R, columns=cols, target=target)
    counts = Counter((row[0], len(hits)) for row, hits in entries.items())
    # Every mixed position separately lifts the whole target up to the
    # type-zero and immediately neighboring exterior rows.
    for i in INDEX:
        x = {j*M+i: (-1)**(i+1)*term[-1] for j, term in enumerate(target)}
        y = {row: sum(x.get(j, 0)*a for j, a in hits) for row, hits in entries.items()}
        assert all(y['lower', mod, name] == sign for mod, name, sign in target)
        residual = Counter(row[2] for row, a in y.items() if a and row[0] == "upper")
        assert residual == {k: len(target) for k in {0, i, i+2} if k < R}
    # Dual supported on the first lower row and its distinct zero-omission panels.
    dual = {("lower", "free", target[0][1]): 1}
    for row, hits in entries.items():
        if row[0] == "upper" and row[2] == 0:
            assert len(hits) == 1
            j, a = hits[0]
            assert a == 1
            if j < M:
                dual[row] = (-1)**j
    z = [0]*len(cols)
    for row, a in dual.items():
        for j, b in entries[row]:
            z[j] += a*b
    assert not any(z) and target[0][-1] == 1
    if engine:
        replay(engine, goal, entries, dual)
    return (len(cols), counts["upper", 1], counts["upper", 2], counts["lower", M], len(dual))


@lru_cache(None)
def chart(generators):
    """Canonical pivot chart for a subspace, without the torus quotient."""
    rows = [list(map(Fraction, v)) for v in generators]
    pivots = []
    for c in range(R):
        h = len(pivots)
        q = next((i for i in range(h, len(rows)) if rows[i][c]), None)
        if q is None:
            continue
        rows[h], rows[q] = rows[q], rows[h]
        rows[h] = [a / rows[h][c] for a in rows[h]]
        for i in range(len(rows)):
            if i != h and rows[i][c]:
                rows[i] = [x - rows[i][c]*y for x, y in zip(rows[i], rows[h])]
        pivots.append(c)
    assert len(pivots) == len(rows)
    return tuple(pivots), tuple((j, k, row[k]) for j, row in zip(pivots, rows)
                                for k in range(R) if k != j and row[k])


def torus(charts):
    """Normalize scales on a spanning tree, checking scalar stabilizer."""
    scale = {0: Fraction(1)}
    while len(scale) < R:
        old = len(scale)
        for _, edges in charts:
            for j, k, a in edges:
                if j in scale and k not in scale:
                    scale[k] = scale[j]/a
                if k in scale and j not in scale:
                    scale[j] = a*scale[k]
        assert len(scale) > old
    return tuple((pivots, tuple((j, k, a*scale[k]/scale[j]) for j, k, a in edges))
                 for pivots, edges in charts)


def suspension(flags, engine):
    """All incident columns together with longer links. Keep type zero."""
    basis = [tuple(row[i] for row in B) + (0,) for i in INDEX]
    extra = tuple(sum(row) for row in B) + (1,)
    ids, cols, target, weights, rows, unique = {}, [], [], [], defaultdict(list), set()
    for p in flags:
        name = ''.join(map(str, p))
        sign = (-1)**sum(x > y for j, x in enumerate(p) for y in p[j+1:])
        target.append(["free", name, sign])
        v = [basis[x] for x in p]
        for j in range(2, R+1):
            # j=2 is common to the incident and longer families.
            choices = [(extra, (-1)**(j-1)*sign)]
            if j > 2:
                choices.append((v[j-2][:-1] + (1,), 0))
            for vec, weight in choices:
                order = v[:j-1] + [vec] + v[j-1:]
                sub = [chart(tuple(sorted(order[k:]))) for k in range(1, R)]
                orbit = torus(sub)
                assert orbit not in unique
                unique.add(orbit)
                h = 1 if weight else j-1
                faces = []
                index = len(cols)
                for k in range(R):
                    if h == j-1 and k == h:
                        face = ["line", k, "free", 0, name]
                        row = ("lower", "free", name)
                    else:
                        keep = [a for b, a in enumerate(sub, 1) if b != k]
                        key = k, torus(keep)
                        label = ids.setdefault(key, str(len(ids)))
                        face = ["panel", label]
                        row = ("upper", "free", k, label)
                    rows[row].append((index, (-1)**k))
                    faces.append(face)
                weights.append(weight)
                cols.append(["free", f"{name}-{h}-{j}", faces])
    goal = dict(format="encabulator/flag-descent-goal-v1", rank=R, columns=cols, target=target)
    dual = {("lower", "free", target[0][1]): 1}
    seen = dict(rows['lower', 'free', target[0][1]])
    for row, hits in rows.items():
        if row[0] == "upper" and row[2] == 0:
            assert len(hits) == 1
            j, a = hits[0]
            assert a == 1
            if j in seen:
                dual[row] = -seen[j]
    out = {row: sum(weights[j]*a for j, a in hits) for row, hits in rows.items()}
    assert all(out["lower", mod, name] == sign for mod, name, sign in target)
    residual = Counter(row[2] for row, a in out.items() if a and row[0] == "upper")
    assert residual == {0: M*len(target)}
    if engine:
        replay(engine, goal, rows, dual, (weights, out))
    return len(cols), len(rows)-len(target), residual[0]


def replay(engine, goal, entries, dual, partial=None):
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
    assert result["status"] == "separated" and result["support"] == M+1
    print(result)
    if partial:
        weights, out = partial
        assert mat.apply(weights) == [out[row] for row in labels]
        changed = weights.copy()
        changed[0] *= -1
        assert mat.apply(changed) != [out[row] for row in labels]
    bad = deepcopy(evidence)
    bad["solve"]["certificate"]["witness"][0][1] *= -1
    try:
        flags.check(goal, bad)
    except flags.Rejected:
        pass
    else:
        raise AssertionError("RE2 accepted a sign change")


def check(engine=None):
    flags, totals = orbit_test()
    return totals, signed_goal(flags, engine), suspension(flags, engine)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    print(check(parser.parse_args().engine))
