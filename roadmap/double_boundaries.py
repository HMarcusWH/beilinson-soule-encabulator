"""Check sixteen-term columns, the coefficient contraction and two controls.

    python3 -IB roadmap/double_boundaries.py --engine ../Riemann-Encabulator-2

These finite complexes exercise the chain argument in DOUBLE-BOUNDARIES.md.
They do not model general orbit identifications or prove the K-group comparison.
"""
import argparse
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stable_flags import apply, load_engine
from two_punctures import add, faces, matrices, neg, simplices

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def contraction():
    """Contract both constant components over the six repeated types."""
    labels = tuple(8*i for i in range(6))
    result = []
    for degree in range(1, 6):
        count = 0
        for direction in (0, 1):
            for face in combinations(labels, degree+1):
                def cone(cell):
                    return {} if labels[0] in cell else {(labels[0],)+cell: 1}

                first = apply({x: faces(x) for x in cone(face)}, cone(face))
                second = apply({x: cone(x) for x in faces(face)}, faces(face))
                out = add(first, second)
                assert {(v, direction): a for v, a in out.items()} == {(face, direction): 1}
                count += 1
        result.append(count)
    return result


def check(engine=None):
    assert contraction() == [30, 40, 30, 12, 2]
    grade, d1, d2, swap, total = matrices()
    core = [z for z, pair in grade.items() if pair == (2, 2)]
    following = {z: total[z] for z in core}
    shapes = [("prod", u, v) for u in simplices(3) for v in simplices(3)]
    columns = []
    for z in shapes:
        x = apply(d1, d2[z])
        assert len(x) == 16 and set(x.values()) == {-1, 1}
        assert x == neg(apply(d2, d1[z]))
        assert not apply(total, x)
        assert apply(swap, x) == neg(apply(d1, apply(d2, swap[z])))
        assert apply(total, d2[z]) == x
        columns.append(x)

    # In the filled example the middle class already bounds in the total
    # complex. The extra g_3 is a nontrivial vertical-degree-three class
    # on the row of second homology groups before adjoining the square.
    m = ("filled", "e", 2)
    a, b = ("filled", "g", 3), ("filled", "g", 2)
    assert total[a] == {m: 1} and total[b] == {m: -1}

    def row_counts():
        if not engine:
            return []
        answer = []
        for i in range(5):
            def at(j):
                return [z for z, pair in grade.items() if pair == (i, j)]
            answer.append(len(at(2))-engine.rank([d2[z] for z in at(2)])
                          -engine.rank([d2[z] for z in at(3)]))
        return answer

    if engine:
        assert row_counts() == [0, 0, 0, 1, 0]
        before = engine.coverage(sorted(core), columns, following)
        assert (before["wanted"], before["covered"], before["missing"]) == (18, 16, 2)

    # Force the missing row relation in this finite model. The other
    # summand still has a nonzero class with two separate primitives.
    l = ("filled", "l", 3)
    grade[l], d1[l], d2[l], swap[l] = (3, 3), {b: 1}, {a: 1}, {l: 1}
    total[l] = add(d1[l], d2[l])
    assert not apply(total, total[l])
    assert apply(d1, d2[l]) == neg(apply(d2, d1[l])) == {m: 1}
    assert apply(swap, d1[l]) == d2[l]
    columns.append(apply(d1, d2[l]))

    if engine:
        assert row_counts() == [0]*5
        after = engine.coverage(sorted(core), columns, following)
        assert (after["wanted"], after["covered"], after["missing"]) == (18, 17, 1)
        assert engine.rank(columns+[{("open", "e", 2): 1}]) == 18
        # Separate the first triangular faces before testing their common
        # edge equations. Test a corrupt column on the same full rows.
        x = columns[0]
        local = {z: {(z[1], f): v for f, v in d1[z].items()} for z in x}
        glue = {row: {row[1]: 1} for col in local.values() for row in col}
        assert engine.joint_cancellation(local, glue, x)["status"] == "joint_cancellation_only"
        wrong = dict(x)
        del wrong[next(iter(wrong))]
        assert engine.joint_cancellation(local, glue, wrong)["status"] == "failed_cycle"
        try:
            engine.coverage(sorted(core), [wrong], following)
        except engine.Rejected:
            pass
        else:
            raise AssertionError("B9 accepted a missing triangle pair")
    return len(core), len(shapes), len(columns[0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    tool = load_engine(args.engine) if args.engine else None
    size, count, support = check(tool)
    print(f"rows={size} geometric_shapes={count} terms={support} B9_B10={bool(tool)}")
