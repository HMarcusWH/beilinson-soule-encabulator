"""Quick checks of the December 2026 plan's scripts (roadmap/PLAN.md). Run: .venv/bin/python -B tests/test_plan.py

Needs SymPy and python-flint, as pinned in .github/workflows/research.yml. Covers rung W2 at t-degree <= 2
(roadmap/W2.md), the local induction, cubic moves, torus change of variables, the models of W3.md section 7, and the quick rows of
roadmap/evidence/w3-tables.json (roadmap/W3.md), which are recomputed and compared field by field.
The long rows are recomputed by roadmap/w3tables.py without --quick; the finite-field certificates
are checked by tests/audit_evidence.py.
"""
from fractions import Fraction
import json
import pathlib
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat
from itertools import product

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "roadmap"))
import w3_z_c2 as zc  # noqa: E402
import w3ring  # noqa: E402
import w3torus  # noqa: E402


def script(name, *args):
    out = subprocess.run([sys.executable, "-B", str(ROOT / "roadmap" / name), *args], capture_output=True,
                         text=True, check=True, cwd=ROOT).stdout
    return out


def test_w2_degree_two_over_F3():
    res = json.loads(script("w2deg2.py", "field", "3").splitlines()[-1])
    assert res["gap_bound"] == 0 and res["gap_without"] == {"F0": 0, "F1": 3, "F2": 0, "F3": 9}, res


def test_w2_identities():
    lines = [json.loads(x) for x in script("w2deg2_identities.py").splitlines() if x.startswith("{")]
    assert lines and all(x["ok"] for x in lines), [x for x in lines if not x["ok"]]


def test_w3_family_E():
    assert "OK: 22 arguments of degree <= 2" in script("w3family.py")


def test_w3_local_closure_over_Z():
    out = script("w3z.py", "check", "30")
    assert out.strip().endswith("ok") and "lemma D" in out, out
    out = script("w3z.py", "window", "7")
    assert "every basis vector reduced" in out, out


def test_w3_z_c2_reducers():
    out = script("w3_z_c2.py", "check", "12", "--repo", ".")
    assert "widths 1..12 passed" in out and "repository=True" in out, out
    out = script("w3_z_c2.py", "window", "6", "--repo", ".")
    assert "edges=414 kernel=257 basis vectors reduced=257" in out and "repository=True" in out, out


def test_w3_z_c2_mixed_point():
    # Both bits occur once at the centre, unlike a square with multiplicity two.
    mixed = ((0, 0), (0, 1))
    target = ((-1, 0), (1, 1))
    edge = mixed, target
    d = zc.boundary({edge: 1})
    assert len(d) == 8 and d == w3ring.boundary(edge)
    assert all(d[u, v] == -1 for u in mixed for v in mixed)
    try:
        zc.reduce_closed({edge: 1})
    except ValueError as exc:
        assert "input is not closed" in str(exc)
    else:
        raise AssertionError("accepted a non-closed edge")

    # Subtract two valid columns so the only span-two sources are mixed.
    group = w3ring.Group([0, 2])
    cycle = {}
    for sign in (-1, 1):
        q = ((0, 0), (sign, 0), (sign, 1), (-sign, 0))
        zc.axpy(cycle, w3ring.eps(group, q), Fraction(-sign, 3))
    assert cycle[edge] == Fraction(2, 3)
    witness = zc.reduce_closed(cycle, interval=(-1, 1))
    assert zc.expand(witness) == cycle
    assert all(-1 <= i <= 1 for q in witness for i, _ in zc.points(q))


def test_w3_z_c2_independent_kernel():
    # Compute the kernel of w3ring's boundary matrix in FLINT, then replay each witness
    # through w3ring's symbolic E expansion, independently of the reducer.
    edges = zc.all_edges(4)
    cols = [w3ring.boundary(e) for e in edges]
    rows = sorted(set().union(*cols))
    matrix = fmpz_mat([[col.get(r, 0) for col in cols] for r in rows])
    basis, dim = matrix.nullspace()
    assert (len(edges), dim) == (146, 73)
    group = w3ring.Group([0, 2])
    for j in range(dim):
        cycle = {e: int(basis[i, j]) for i, e in enumerate(edges) if basis[i, j]}
        witness = zc.reduce_closed(cycle, interval=(0, 4))
        replay = {}
        for q, c in witness.items():
            assert w3ring.valid(group, *q) and c.denominator <= 2
            zc.axpy(replay, w3ring.eps(group, q), c)
        assert replay == cycle, j


def test_w3_z_c2_certificates_match_edges():
    """Reconstruct every stored matrix from the original torus model before rank replay."""
    from itertools import combinations_with_replacement, product
    from collections import defaultdict

    def matrix(rows, columns):
        index = {x: i for i, x in enumerate(rows)}
        entries = sorted([index[k], j, str(v)] for j, col in enumerate(columns)
                         for k, v in col.items() if v)
        return dict(format="encabulator/sparse-matrix-v1", rows=len(rows), columns=len(columns), entries=entries)

    evidence = ROOT / "roadmap" / "evidence"
    registry = json.loads((evidence / "registry.json").read_text())
    registered = {entry["id"]: entry for entry in registry["entries"]}
    group = w3ring.Group([0, 2])
    for width in (2, 3, 4, 6, 8, 10):
        entry = registered[f"local-z-c2-w{width}"]
        labels = json.loads((evidence / entry["labels"]["file"]).read_text())
        lines = defaultdict(list)
        for X in combinations_with_replacement(product(range(width+1), (0, 1)), 2):
            lines[group.add(*X)].append(X)
        edges = sorted((X, Y) for pts in lines.values() for X, Y in product(pts, repeat=2) if X != Y)
        assert labels["edges"] == json.loads(json.dumps(edges)), width
        qs = [tuple(map(tuple, q)) for q in labels["instances"]]
        assert len(qs) == len(set(qs))
        for q in qs:
            assert w3ring.valid(group, *q), q
            assert all(type(i) is int and 0 <= i <= width and type(a) is int and a in (0, 1)
                       for i, a in w3ring.e_points(group, *q).values()), q
        D = [w3ring.boundary(e) for e in edges]
        J, S = [json.loads((evidence / item["file"]).read_text()) for item in entry["inputs"]]
        assert J == matrix(sorted(set().union(*D)), D), width
        assert S == matrix(edges, [w3ring.eps(group, q) for q in qs]), width


def test_all_rank_local_and_finite_bases():
    from w3_unit import base_matrices
    import encabulator
    for name, result in (
        ("w3_rank.py", "remaining"),
        ("w3_two.py", "composed"),
        ("w3_skew.py", "Six-column identity checked"),
        ("w3_wedge.py", "alternating unit moments {2:"),
        ("w3_finite.py", "OK: formal rows"),
        ("w3_unit.py", "OK: displacement lifts"),
    ):
        assert result in script(name), name
    for m in (4, 6):
        folder = ROOT / "roadmap" / "evidence" / f"local-c{m}"
        es, qs, J, S = base_matrices(m)
        assert json.loads((folder/"labels.json").read_text()) == json.loads(
            json.dumps(dict(edges=es, instances=qs)))
        for key, matrix in (("J", J), ("S", S)):
            assert json.loads((folder/f"{key}.json").read_text()) == json.loads(encabulator.sparse(matrix, len(matrix[0]))[0])


def test_weight_three_degree_two_F2():
    import w3deg2
    from unittest.mock import patch
    import encabulator
    folder = ROOT / "roadmap" / "evidence" / "w3-deg2-F2"
    def compare(W, keys, reps, Jrows, targets, columns, path):
        assert len(keys) == 15 and len(columns) == 9
        assert json.loads((folder/"symbols.json").read_text()) == json.loads(json.dumps(keys))
        J = [[row.get(t, 0) for row in Jrows] for t in targets]
        S = [[col.get(i, 0) for col in columns] for i in range(len(keys))]
        for key, matrix in (("J", J), ("S", S)):
            assert json.loads((folder/f"{key}.json").read_text()) == json.loads(encabulator.sparse(matrix, len(matrix[0]))[0])
        assert fmpz_mat(J).rank() == 7 and fmpz_mat(S).rank() == 8
        assert (fmpz_mat(J)*fmpz_mat(S)).is_zero()
        return True
    with patch.object(w3deg2, "certify_gap", compare):
        result = w3deg2.field(2, certify="check", log=lambda msg: None)
    assert result["certificate"] and result["gap_bound"] == 0


def test_higher_degree_and_weight():
    out = script("w3_cubic.py")
    assert "nonsplit one-pair 7" in out and "OK: split cubic move" in out
    assert "OK: quartic relation" in script("w3_quartic.py")
    assert "OK: matched quartic table and rational example" in script("w3_extended.py")
    assert "OK: two-pair relations" in script("w3_pairs.py")
    assert "p 7 symbols 328 relations 6588 odd rank 3 gap 0" in script("w3_one.py")
    assert "OK: six-term exchange and odd moment" in script("w3_six.py")
    assert "OK: 64 tensor rows, 24 columns, 12-term correction" in script("w3_cube.py")
    assert "OK: elliptic boundary [6, 899, 2001] detected omissions 6" in script("w3_elliptic.py")
    assert "OK: polynomial identities" in script("horner.py")


def test_rank_six():
    report = script("rank_six.py").splitlines()
    assert len(report) == 4
    assert report[-1] == "n=6 chambers=720 panels=1800 minimum=719 corruptions=3"


def test_orbit_cuts():
    rows = script("orbit_cuts.py").splitlines()
    assert len(rows) == 3
    for n, line in enumerate(rows, start=4):
        assert line.startswith(f"n={n} m=3 ") and " gap=0 " in line, line


def test_w3_edge_and_invariant_models():
    rows = [json.loads(x) for x in script("w3ring.py", "3", "4", "6", "2,2").splitlines()]
    got = {r["group"]: (r["dim_K"], r["gap"], r["rank_Lambda_Delta"]) for r in rows}
    assert got == {"Z/3": (1, 1, 1), "Z/4": (5, 0, 5), "Z/6": (26, 0, 26), "Z/2 x Z/2": (6, 0, 6)}, got


def test_w3_split():
    assert "OK: split quadratics, full R3 including constants" in script("w3_split.py")
    assert "OK: 64 normalized cases, 256 C4 tuples, witness = 8" in script("w3_obstruction.py")


def test_w3_exterior_terms():
    # Compare against a literal matrix. Retain every original vertex, including
    # pair sums outside the window. Project away only degree-one symbols.
    T = w3torus
    g, h = T.Group([0, 2], 1), T.Group([0, 2], 2)
    inner = [k for k in T.symbols(g) if T.P not in (*k[0], k[1]) and not T.is_degree_one(g, k)]
    names = set(inner)
    cols = []
    for q in product(h.elements(), repeat=4):
        if not T.valid(h, *q):
            continue
        pts = T.e_points(h, *q)
        if not h.inside(*pts.values()):
            continue
        col = {k: v for k, v in T.e_column(h, pts).items() if not T.is_degree_one(h, k)}
        names.update(col)
        cols.append(col)
    assert names.difference(T.symbols(h)), "test has no exterior rows"
    triples = {tuple(sorted((*k[0], k[1]), key=repr)) for k in names}
    for x, y, z in sorted(triples, key=repr):
        col = {T.symbol_key(x, y, z): 1, T.symbol_key(y, z, x): 1, T.symbol_key(z, x, y): 1}
        cols.append(col)
        names.update(col)
    rows = sorted(names, key=repr)

    def rank(data):
        return fmpz_mat([[v.get(k, 0) for k in rows] for v in data]).rank()

    actual = T.split_reach(g, h)
    assert actual["not_reached"] == rank(cols + [{k: 1} for k in inner]) - rank(cols) > 0


def test_elliptic_sums():
    lines = script("elliptic_sums.py").splitlines()
    assert lines == [
        "graph: 32 separating labels",
        "C6 rows=20 columns=9 rank_J=3 rank_S=6 gap=0",
        "C7 rows=35 columns=21 rank_J=7 rank_S=14 gap=0",
        "C8 rows=56 columns=60 rank_J=18 rank_S=40 gap=2",
        "C9 rows=84 columns=108 rank_J=29 rank_S=72 gap=7",
        "Z7 rows=165 columns=138 rank_J=46 rank_S=92 gap=0",
        "Z9 rows=165 columns=144 rank_J=47 rank_S=96 gap=1",
        "Z9-odd rows=165 columns=87 rank_J=28 rank_S=58 gap=1",
    ], lines


def test_optimized_replays_fail_before_work():
    import os
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as tmp:
        target = pathlib.Path(tmp) / "odd"
        def rejected(*args, optimize=""):
            result = subprocess.run([sys.executable, "-B", *args], cwd=ROOT, capture_output=True,
                                    text=True, env=dict(os.environ, PYTHONOPTIMIZE=optimize))
            assert result.returncode and "Assertions must be enabled" in result.stderr, result
            assert not result.stdout and not target.exists()

        generate = ("roadmap/elliptic_sums.py", "--generate", target)
        rejected("-O", *generate)
        rejected("-OO", *generate)
        rejected(*generate, optimize="1")
        for path in ("roadmap/w3_one.py", "roadmap/rank_six.py",
                     "roadmap/elliptic_fill.py", "roadmap/replay_pencils.py",
                     "roadmap/elliptic_switch.py", "roadmap/elliptic_three.py",
                     "roadmap/elliptic_moments.py", "roadmap/elliptic_marked.py",
                     "roadmap/elliptic_peak.py", "roadmap/elliptic_prism.py",
                     "roadmap/elliptic_balance.py", "roadmap/elliptic_cones.py",
                     "roadmap/elliptic_caps.py", "roadmap/elliptic_energy.py",
                     "roadmap/elliptic_lift.py", "roadmap/elliptic_torsion.py",
                     "roadmap/translate_chains.py", "roadmap/elliptic_hessian.py",
                     "roadmap/elliptic_rank.py", "roadmap/elliptic_quartic.py"):
            rejected("-O", path)
        # Never recursively invoke the suite, even if its guard regresses.
        rejected("-O", "-c", "import runpy; runpy.run_path('tests/test_plan.py')")


def test_elliptic_generation():
    """CI has the RE2 checkers only. Substitute the native command, keeping real file I/O."""
    import contextlib
    import io
    from tempfile import TemporaryDirectory
    from unittest.mock import patch
    import elliptic_sums as sums

    stored = ROOT / "roadmap/evidence/odd-sums"
    expected = {name: (stored/name).read_bytes() for name in ("J.json", "S.json", "gap.json")}
    def command(action, *args):
        if action == "gap":
            j, s, flag, gap = args
            assert flag == "--out"
            assert j.read_bytes() == expected["J.json"] and s.read_bytes() == expected["S.json"]
            if fault != "missing":
                gap.write_bytes(expected["gap.json"])
            return dict(checked=True, rank_J=28, rank_S=58, gap=1)
        assert action == "check"
        gap, j, s = args
        assert [p.read_bytes() for p in (j, s, gap)] == list(expected.values())
        return dict(checked=True, kind="gap", replay={"gap": 0 if fault == "wrong gap" else 1})

    with TemporaryDirectory() as tmp, patch.object(sums.encabulator, "run", command):
        target = pathlib.Path(tmp) / "new"
        with contextlib.redirect_stdout(io.StringIO()) as output:
            for fault, message in (("missing", "Missing or empty"), ("wrong gap", "failed replay")):
                try:
                    sums.main(["--generate", target.as_posix()])
                except ValueError as exc:
                    assert message in str(exc), exc
                else:
                    raise AssertionError(f"accepted {fault} certificate")
                assert not target.exists()
            fault = None
            sums.main(["--generate", target.as_posix()])
            assert output.getvalue().count("Z9-odd") == 1
            try:
                sums.main(["--generate", target.as_posix()])
            except FileExistsError:
                pass
            else:
                raise AssertionError("accepted an existing replay directory")
        assert {p.name: p.read_bytes() for p in target.iterdir()} == expected


def test_elliptic_witness():
    """Verify the block factorization, deletions and the full signed cycle in SUMS §5."""
    import elliptic_sums as sums
    points, centres = range(-5, 6), range(-4, 5)
    for odd, minimum in ((False, 35), (True, 20)):
        J, S = sums.matrices(points, centres, int, odd)
        W = [row[::3] for row in J]
        B = fmpz_mat([[int(i == j//3) for j in range(len(S))] for i in range(len(W[0]))])
        assert fmpz_mat(W)*B == fmpz_mat(J)
        assert (B*fmpz_mat(S)).is_zero() and B.rank()+fmpz_mat(S).rank() == len(S)
        assert fmpz_mat(W).rank() == B.nrows()-1
        vector = sums.nine_sum_vector(odd)
        v = fmpz_mat([[x] for x in vector])
        assert (fmpz_mat(J)*v).is_zero()
        assert sum(bool(x) for x in B*v) == sum(map(bool, vector)) == minimum
        if not odd:
            labels = [s for s, _ in sums.templates(points, centres, int)]
            for omitted in centres:
                reduced = [[x for s, x in zip(labels, row, strict=True) if s != omitted] for row in W]
                assert fmpz_mat(reduced).rank() == len(reduced[0]), omitted
        else:
            path = ROOT / "roadmap/evidence/odd-sums/gap.json"
            total = json.loads(path.read_text())["certificate"]["total"]
            rep, = total["representatives"]
            functional, = total["functionals"]
            assert {i: x for i, x in enumerate(vector) if x} == {i: 3*Fraction(x) for i, x in rep}
            assert sum(vector[i]*Fraction(x) for i, x in functional) == 3

    c, correction = sums.nine_sum_cycle()
    top, low = sums.boundary(c, int)
    assert (len(c), len(top), len(low), len(correction)) == (140, 0, 280, 184)
    assert sums.f_boundary(correction) == {k: -x for k, x in low.items()}


def test_pencil_filling():
    """Check all four-face coefficients and reject altered or incomplete witnesses."""
    from collections import Counter
    from unittest.mock import patch
    import elliptic_fill as fill
    import replay_pencils as independent

    chain = fill.fill()
    assert Counter(k for k, _, _ in chain) == dict(F=220, T=162, Q=115, R=15, P=45)
    z = fill.target()
    assert len(z) == 324 and fill.differential(chain) == z
    assert all(len(list(fill.faces(key))) == 10 for key in chain)
    rows = {r for key in chain for r in fill.differential({key: 1})}
    assert Counter(k for k, _, _ in rows) == dict(P=90, J=80, R=60, T=804, F=762)
    assert fill.window(5) == (50, 47, 38, 21, 24)
    folder = fill.STORED/"full"
    independent.verify(folder)
    assert independent.reference() == z
    archived = json.loads((folder/"chain.json").read_bytes())

    def reject(data):
        try:
            independent.replay(data)
        except AssertionError:
            return
        raise AssertionError("accepted a corrupted filling")

    for kind in "FTQRP":
        entry = next(row for row in archived if row[0] == kind)
        value = entry[-1]
        entry[-1] = str(-Fraction(value))
        reject(archived)
        entry[-1] = value
    original = independent.column

    def missing_face(*args):
        col = original(*args)
        if args == min(chain):
            del col[next(iter(col))]
        return col

    with patch.object(independent, "column", missing_face):
        reject(archived)
    try:
        fill.generate_to(fill.STORED)
    except FileExistsError:
        pass
    else:
        raise AssertionError("accepted overwrite")


def test_pencil_switch():
    import elliptic_switch as switches
    assert switches.run() == (174, 906)

    # Dropping one corner of a square must fail even before taking ranks.
    triples, squares = switches.graph()
    squares[0] = squares[0][1:]
    try:
        switches.matrices(triples, squares)
    except AssertionError:
        pass
    else:
        raise AssertionError("a three-cornered switch passed")


def test_marking_moments():
    import elliptic_moments
    assert elliptic_moments.run() == (39, 15, 24, 220, 400, 496)


def test_auxiliary_markings():
    import elliptic_marked
    import elliptic_balance

    assert elliptic_marked.run() == (39, 501, 0)
    assert elliptic_balance.run() == (15, 105, 0)
    J, S = elliptic_balance.mixed_block()
    i = next(i for i in range(S.nrows()) if S[i, 0])
    S[i, 0] = 0
    try:
        elliptic_balance.check_block(J, S)
    except AssertionError as error:
        assert str(error) == "uncancelled active deletion"
    else:
        raise AssertionError("an incomplete active triangle passed")


def test_high_switches():
    import elliptic_cones as cones
    import elliptic_peak as peak
    import elliptic_prism as prism
    assert cones.run() == 18
    assert prism.run() == 21504
    assert peak.run() == (496, 511)
    rows, target = peak.inputs()
    solution = json.loads((peak.STORED/"solve.json").read_bytes())["certificate"]["solution"]
    assert peak.substitute(rows, target, solution) == 134

    for dropped, message in ((True, "nonzero two-slot marginal"),
                             (False, "wrong leading coordinate")):
        try:
            if dropped:
                peak.substitute(rows, target, solution[1:])
            else:
                peak.substitute(rows, [0]*len(target), solution)
        except AssertionError as error:
            assert str(error) == message
        else:
            raise AssertionError("corrupted switch correction passed")
    try:
        peak.run(peak.STORED)
    except FileExistsError:
        pass
    else:
        raise AssertionError("existing evidence directory accepted")


def test_quartic_four():
    from copy import deepcopy
    import elliptic_three
    import elliptic_quartic as quartic

    assert elliptic_three.run() == (20, 20)
    cases, S, labels = quartic.run()
    assert [len(g["lifts"]) for g in labels] == [2, 2, 0]

    def rejected(bad, expected):
        try:
            quartic.replay(cases, bad, S)
        except AssertionError as error:
            assert str(error) == expected
        else:
            raise AssertionError("corrupted quartic witness passed")

    bad = deepcopy(labels)
    bad[0]["lifts"][0].pop()
    rejected(bad, "uncancelled outside triple")
    bad = deepcopy(labels)
    bad[1]["lifts"][0][0][0] *= -1
    rejected(bad, "incorrect lift")
    try:
        quartic.run(quartic.STORED)
    except FileExistsError:
        pass
    else:
        raise AssertionError("did not refuse existing evidence directory")


def test_elliptic_volume():
    # Evaluate the signed lower correction on the free basis a, b, x.
    def volume(*marks):
        return fmpz_mat([[1, *p] for p in marks]).det()

    def point(*args):
        return tuple(map(sum, zip(*args, strict=True)))

    x, y = (0, 0, 1), (0, 0, -1)
    result = 0
    for i, j in product((-1, 1), repeat=2):
        a, b = (i, 0, 0), (0, j, 0)
        v = volume(a, b, x, y)
        tx, ty = point(a, b, y), point(a, b, x)
        assert volume(tx, a, b, y) == -v and volume(ty, a, b, x) == v
        result += i*j*(-2*v + volume(tx, a, b, y) - volume(ty, a, b, x))
    assert result == 32


def test_odd_lower_lift():
    """Compare centered wedges to the whole odd deletion kernel in small groups."""
    from itertools import combinations
    for moduli in ((7,), (9,), (11,), (3, 3)):
        points = list(product(*(range(n) for n in moduli)))
        pairs = list(combinations(points, 2))
        triples = list(combinations(points, 3))

        def place(vector, entries, scale):
            sign = (-1)**sum(a > b for a, b in combinations(entries, 2))
            vector[tuple(sorted(entries))] += sign*scale

        def point(x, t, sign):
            return tuple((a*sign+b) % m for a, b, m in zip(x, t, moduli, strict=True))

        def orbit(xs, centered):
            # Use orbit sums in the full exterior cube, retaining stabilizers.
            vector = dict.fromkeys(triples, 0)
            for t in points:
                for signs in (product((1, -1), repeat=3) if centered else [(1, 1, 1), (-1, -1, -1)]):
                    entries = [point(x, t, s) for x, s in zip(xs, signs, strict=True)]
                    if len(set(entries)) == 3:
                        place(vector, entries, signs[0]*signs[1]*signs[2])
            return list(vector.values())

        def boundary(xs):
            vector = dict.fromkeys(pairs, 0)
            for i in range(3):
                place(vector, xs[:i]+xs[i+1:], (-1)**i)
            return list(vector.values())

        d = fmpz_mat([boundary(x) for x in triples])
        a = fmpz_mat([orbit(x, False) for x in triples])
        w = fmpz_mat([orbit(x, True) for x in triples])
        assert w*d == fmpz_mat(len(triples), len(pairs))
        assert a.rank() == (a*d).rank()+w.rank()


def test_fibre_energy():
    import elliptic_caps as caps
    import elliptic_energy as energy
    import elliptic_rank as rank
    counts = energy.independence()
    assert sum(counts.values()) == 594 and counts[0] == 8
    energy.anchors()
    assert energy.examples() == 729
    try:
        energy.connected([0, 1], [], (0,)*6)
    except AssertionError as exc:
        assert "disconnected" in str(exc)
    else:
        raise AssertionError("accepted a disconnected regular graph")
    rank.check()
    caps.run()


def test_finite_lift_and_torsion():
    import elliptic_hessian as hessian
    import elliptic_lift as lift
    import elliptic_torsion as torsion
    assert hessian.run() == (576, 24)
    assert lift.run() == (17, 18)
    assert torsion.quick() == (28, 16, 12, 28)


def test_translate_chains():
    import translate_chains as tr
    result = tr.run()
    assert result[0, 3] == result[3, 3] == (18, 8, 26, 24, 24)
    assert result[0, 4] == result[3, 4] == (60, 41, 95, 123, 123)
    assert result[2, 3] == (15, 7, 22, 21, 21)
    assert result[2, 4] == (50, 34, 80, 102, 102)


def test_pencil_triangle():
    import elliptic_triangle
    elliptic_triangle.check()


def test_exterior_maps():
    import exterior_maps
    for degree in range(4, 13):
        exterior_maps.projectors(degree)
    assert exterior_maps.check() == [1, 11, 8, 6]


def test_stable_flags():
    import stable_flags
    assert stable_flags.check(6) == (120, 600, 1080)
    import panel_orbits
    assert panel_orbits.check() == (1320, {5: 240, 6: 960})


def test_two_punctures():
    import two_punctures
    assert two_punctures.check() == (981, 47, 26)


def test_double_boundaries():
    import double_boundaries
    assert double_boundaries.check() == (102, 25, 16)


def test_anchor_pairs():
    import anchor_pairs
    assert anchor_pairs.check() == (200, 500, 100)


def test_puncture_transfer():
    import puncture_transfer
    assert puncture_transfer.check() == ((96, 144), (480, 768), (3840, 3840), (640, 1152))


def test_active_cubes():
    import active_cubes
    assert active_cubes.check() == ((84, 12), 636, (120, 240, 240))


def test_matrix_loops():
    import matrix_loops
    assert matrix_loops.check() == (
        (126, 9), (54, 36, 21, 17),
        (((12, 4, 4, 4), 5, 3, 4), ((54, 36, 36, 28), 131, 17, 28)))


def test_translated_boxes():
    import translated_boxes
    rows, defects = translated_boxes.check()
    assert rows[2] == (3, (16, 14, 0, 2, 0), 97, 95, (24, 26))
    assert defects == (0, 0, 0, 2, 14, 64, 244)


def test_four_patterns():
    import four_patterns
    import flex_jets
    assert four_patterns.check() == (0, 7, 2, [412, 414])
    assert four_patterns.repeated() == 387
    assert flex_jets.check() == [(2, 20), (5, 21), (4, 14), (3, 14)]


def test_grid_tangents():
    import grid_tangents
    assert grid_tangents.check() == (
        (20, 5, 75), (20, 1, 110), ((20, 1, 75), (19, 1, 71), (19, 3, 71), (19, 3, 71)))


def test_residue_source():
    import residue_source
    assert residue_source.check() == ((19, 69, 17, 12, 12, 268), (720, 870))


def test_fibre_residues():
    import fibre_residues
    assert fibre_residues.check() == (20, 92, 72, 38)
    assert fibre_residues.lift_controls() == 21


def test_residue_returns():
    import residue_returns
    assert residue_returns.check() == (56, (11, 10, 6, 5), (11, 10, 6, 4))
    # A balanced singular loop still fills the requested difference.
    p = [{1: 1}, {0: 1}]
    result = list(residue_returns.split_return(p, [{0: 1, 1: -1}, {0: 1}]))
    assert not result[0][1] and result[1][1]


def test_flag_overlaps():
    import flag_overlaps as flags
    assert flags.check() == ((6, 30, 84, 12), (120, 600, 1680, 240))
    assert flags.all_faces(flags.six_facets()) == (
        (6, 30, 120, 360, 720), 3345, 726, 306006, 155736, 928950, 5466)


def test_terminal_colours():
    import terminal_colours as colours
    assert colours.check(5, 5) == (205, 200, 5)
    assert colours.check(5, 10) == (1360, 1150, 210)
    assert colours.weights(2, 4) == (3, 3)
    assert colours.weights(5, 15) == (0, -55)


def test_short_apex():
    import short_apex
    assert short_apex.check(5, 6) == (5, 1, 5, 4, 30)
    assert short_apex.check(5, 10) == (251, 126, 126, 125, 1506)
    assert short_apex.check(5, 10, 2) == (250, 126, 125, 124, 1500)
    for k in range(3, 7):
        short_apex.check(5, 10, k)
    short_apex.check(6, 12)
    short_apex.check(7, 14)


def test_exterior_exchange():
    import exterior_exchange
    import source_copies
    assert exterior_exchange.check() == (60, 30, 1440)
    assert source_copies.experiment(tuple(range(1, 7)), tuple(range(7, 97))) == (
        (102, 90, 12, 2), (107, 95, 12, 2), (108, 95, 13, 3))


def test_common_source():
    import common_source
    assert common_source.check() == (1353, 120, 36, 35, 330)


def test_source_factorization():
    from source_factorization import Basis, apply, factor, protected, check
    assert check() == (6, 15, 720, 29, 2268)
    # A shared exterior row can cancel across determinants only after J.
    left = [{'x': 2, 'outside': 1}, {'outside': 1}]
    images, lifts = protected(left, [{}, {}], [1, 2], {'x'})
    assert len(images) == 1 and set(images[0]) == {'x'} and abs(images[0]['x']) == 2
    assert apply(left, lifts[0]) == images[0]
    # Rational dependencies, a nonzero auxiliary column, and a dual witness.
    B = [{0: 2}, {0: 1}, {1: 1}]
    C = [{2: 3, 5: -2}]
    R = [{2: 3, 5: -2}, {}, {1: 1}]
    ok, a, h = factor(B, C, R)
    assert ok and len(Basis(B).kernel) == 1 and h
    R[0][5] = 2
    assert not factor(B, C, R)[0]


def test_flag_transfers():
    import flag_transfers
    assert flag_transfers.check() == (3600, 720, 720, 720, 29, 28, 28)


def test_translated_gluing():
    import translated_gluing
    assert translated_gluing.check() == ((600, 60, 23, 24), ())


def test_terminal_flags():
    import terminal_flags
    assert terminal_flags.check() == (9600, 600, 9000)


def test_terminal_grids():
    import terminal_grids
    assert terminal_grids.check() == (900, 30)


def test_grid_blocks():
    import grid_blocks
    (tops, before, after), symbols = grid_blocks.check()
    assert [t for t, _, _ in tops] == [4, 5, 5, 6]
    assert (before[3], after[3]) == (16, 8)
    assert symbols == (30, 9, 20)


def test_strict_grids():
    import strict_grids
    single, tied, relation = strict_grids.check()
    assert relation == (20, 360, 1680, 19, 20)
    assert single[1:5] == (96, 24, 4, 3)
    assert tied[1:5] == (156, 24, 4, 3)


def test_determinant_links():
    import determinant_links
    assert determinant_links.check() == ((-12, -12), (72, 318, 48, 48, 47), 8, 3, None)


def test_paired_stars():
    import paired_stars
    assert paired_stars.check() == (((8, 8, 15), 32, 128), 48, (2, 0, 1, 0), (455, 84, 1, 538))


def test_odd_star():
    import odd_star
    assert odd_star.check() == (9, (2, 13, 50, 261), (0, 4), (1800, 360, 21))


def test_star_kernel():
    import star_kernel
    assert star_kernel.check() == ((450, 90, 21, 20, 1), 56, 248, 78, 261,
                                   (1, 6, 21, 41, 7), (560, 448, 131, 202, 310))


def test_rank_two():
    import rank_two
    assert rank_two.check() == (30, 150, (6, 165, 6, 5, 1, 30), (111, 1740, 111, 110, 1, 30))


def test_shared_faces():
    import shared_faces
    assert shared_faces.check() == (105, 99, 6, 24)


def test_column_pool():
    import column_pool
    assert column_pool.check() == (105, 99, 6)


def test_terminal_differential():
    import terminal_differential
    assert terminal_differential.check() == (600, 210, 55, 53)


def test_pole_window():
    import pole_window
    assert pole_window.check() == ((10, 5, 5, 1), (175, 43), 252)


def test_plucker_reduction():
    import plucker_reduction
    assert plucker_reduction.check() == ((10, 10, 1), (3, 15, 3))


def test_pole_descent():
    import pole_descent
    assert pole_descent.check() == (30, 6, 7)


def test_projective_symbols():
    import projective_symbols
    assert projective_symbols.check() == ((5, 4), (6, 5))


def test_determinant_symbols():
    import determinant_symbols
    assert determinant_symbols.check() == ((58, 136, 684, 4109), (42, 6, 36, 13))


def test_trace_fibres():
    import trace_fibres
    assert trace_fibres.check() == (870, 888, 506, 506, 2)


def test_bounded_relations():
    import bounded_relations
    assert bounded_relations.check() == ((11, 16, 42), (13, 19, 50), 8, 192)


def test_picard_flags():
    import picard_flags
    assert picard_flags.check() == (3000, 11400, 120, 26)


def test_uniform_generation():
    import uniform_generation
    assert uniform_generation.check() == ((11, 16, 42), 24, 6, 2)


def test_high_traces():
    import high_traces
    assert high_traces.check() == ((2608, 27, 1700), (33, 14, 32))


def test_mixed_quartics():
    import mixed_quartics
    assert mixed_quartics.check() == ((126, 162), (8520, 774), 16, (8, 24))


def test_flag_incidence():
    import flag_incidence
    assert flag_incidence.check() == ((251, 360), (600, 1560, 720, 120, 6), (1080, 3900, 600))


def test_short_nerve():
    import short_nerve
    assert short_nerve.check() == (
        (2561, 84, 47, 277, 277), (201, 60, 30, 86, 86), (64, 16, 7, 13, 13))


def test_quartic_fibres():
    import quartic_fibres
    assert quartic_fibres.check() == ((946, 14), (24, 28), 16)


def test_low_commutators():
    import low_commutators
    assert low_commutators.check() == (
        21, 1278, (4, 1, 0), (11, 3, 0), (2, 0, 0), (8, 0, 0))


def test_flag_cut():
    import flag_cut
    assert flag_cut.check() == ((128, 128), (64, 128), (128, 256), (512, 1024), (2, 3, 5))


def test_four_marks():
    import four_marks
    four_marks.check()


def test_split_fillings():
    import split_fillings
    before, after = split_fillings.check()
    assert (before["wanted"], before["covered"], before["missing"]) == (73, 72, 1)
    assert (after["outside"], after["rank_A"], after["rank_out"]) == (268, 279, 206)
    assert (after["wanted"], after["covered"], after["missing"]) == (73, 73, 0)


def test_linear_layers():
    import linear_layers
    assert linear_layers.check() == {
        3: ((21, 0), (29, 8), (17, 0)),
        5: ((45, 0), (53, 8), (41, 0)),
    }


def test_two_fields():
    import two_fields
    assert two_fields.check() == ([(2, 0), (24, 0), (56, 0)], [40, 80, 200])


def test_cubic_circuits():
    import cubic_circuits
    assert cubic_circuits.check() == (40, 540, 1080)


def test_pencil_moving():
    import pencil_moving
    pencil_moving.check()


def test_cyclic_quartics():
    import cyclic_quartics
    assert cyclic_quartics.check() == {7: (5, 5, 3, 2), 9: (19, 32, 13, 19)}


def test_cyclic_frames():
    import cyclic_frames
    assert cyclic_frames.check() == ((34, 240), -41664)


def test_degree_descent():
    import degree_descent
    cases, boxes = degree_descent.check()
    assert cases == {"four zero": 5, "four half": 5, "two largest": 35, "direct": 16,
                     "impossible degree one": 5, "two zero": 5}
    assert boxes == {(1, 1, 1, 1): (216, 1296, 1080, 2),
                     (4,): (1, 0, 0, 1), (2, 1, 1): (64, 240, 176, 3)}


def test_cubic_window():
    import cubic_window
    assert cubic_window.check() == (5, (4, 5))
    assert cubic_window.family() == ({0: 1, 2: 13, 3: 16}, 8)


def test_support_search():
    import support_search
    stats, costs, patterns = support_search.check()
    assert stats == {"calls": 30813, "matched": 15, "insert": 8, "states": 2343}
    assert costs == {1: 3, 5: 1, 6: 2, 9: 1, 16: 1}
    assert patterns == (52, 23)


def test_w3_tables_quick_rows():
    out = script("w3tables.py", "--check")
    assert out.strip().endswith("w3 tables ok"), out


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
