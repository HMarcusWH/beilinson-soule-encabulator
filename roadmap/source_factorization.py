"""Finite source factorizations with protected rows, see SOURCE-FACTORIZATION.md.

    python3 -IB roadmap/source_factorization.py --engine ../Riemann-Encabulator-2
    python3 -IB roadmap/source_factorization.py --full --solver-root /path/to/solver-63

The second option uses the development RE2 cochain solver and Python replay.
No residue orbit is used as a key for either actual endpoint.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
from fractions import Fraction
import importlib.util
import json
from random import Random
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flag_transfers as ft
from shared_faces import omit
from matrix_loops import apply, load_engine

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def axpy(x, y, a):
    """Update x in place by a*y. The dictionaries have disjoint storage."""
    for k, v in y.items():
        w = x.get(k, 0) + a*v
        if w:
            x[k] = w
        else:
            x.pop(k, None)
    return x


def scaled(v, a):
    return {k: a*b for k, b in v.items() if a*b}


class Basis:
    """Sparse rational elimination retaining preimages and all dependencies."""

    def __init__(self, columns):
        self.pivots = {}
        self.kernel = []
        for i, col in enumerate(columns):
            v, pre = self.reduce(col)
            if not v:
                pre[i] = -1
                self.kernel.append(pre)
                continue
            p = min(v)
            inv = Fraction(1, v[p])
            pre[i] = -1
            self.pivots[p] = scaled(v, inv), scaled(pre, -inv)

    def reduce(self, col):
        v, pre = dict(col), {}
        for p in sorted(self.pivots):
            if p in v:
                base, lift = self.pivots[p]
                a = v[p]
                axpy(v, base, -a)
                axpy(pre, lift, a)
        return v, pre

    def separator(self, remainder):
        """One coordinate of reduction, pulled back to original coordinates."""
        r = min(remainder)
        row = {r: 1}
        for p in sorted(self.pivots, reverse=True):
            a = sum(row.get(i, 0)*v for i, v in self.pivots[p][0].items())
            axpy(row, {p: 1}, -a)
        return scaled(row, Fraction(1, remainder[r]))

    def __len__(self):
        return len(self.pivots)


def dot(a, b):
    return sum(x*b.get(i, 0) for i, x in a.items())


def replay(B, C, R, A, H):
    assert len(B) == len(R) == len(A)
    for i, col in enumerate(B):
        hb = apply(H, {j: v for j, v in col.items() if j in H})
        assert R[i] == ft.add(apply(C, A[i]), hb)


def factor(B, C, R, engine=None):
    """Return A,H or a closed z and exact finite separator. No rank projection."""
    assert len(B) == len(R)
    b, c = Basis(B), Basis(C)
    H = {}
    # Pick a section only on im B. Extend by the actual pivot coordinates.
    for p in sorted(b.pivots, reverse=True):
        base, pre = b.pivots[p]
        H[p] = apply(R, pre)
        for q, a in base.items():
            if q != p and q in H:
                axpy(H[p], H[q], -a)
    A = []
    for i, col in enumerate(B):
        rem, pre = b.reduce(col)
        assert not rem
        z = axpy({i: 1}, pre, -1)
        assert not apply(B, z)
        need = apply(R, z)
        residual, sol = c.reduce(need)
        if engine and need:
            answer = engine._solve(C, need)
            assert bool(residual) == (answer is None)
            if answer is not None:
                assert apply(C, answer) == need
        if residual:
            witness = c.separator(residual)
            assert all(not dot(witness, u) for u in C)
            assert dot(witness, need) == 1
            return False, z, witness
        A.append(sol)
    replay(B, C, R, A, H)
    return True, A, H


def protected(left, last, labels, keep=None):
    """Compute generators and transfer lifts of L(ker J) confined to keep."""
    assert len(left) == len(last) == len(labels)
    groups = defaultdict(list)
    for i, f in enumerate(labels):
        assert all(r[0] == 4 and r[1][0] == f for r in last[i])
        groups[f].append(i)
    lifts = []
    for indices in groups.values():
        for w in Basis([last[i] for i in indices]).kernel:
            lifts.append({indices[j]: a for j, a in w.items()})
    images = [apply(left, w) for w in lifts]
    if keep is not None:
        outside = [{k: v for k, v in u.items() if k not in keep} for u in images]
        lifts = [apply(lifts, z) for z in Basis(outside).kernel]
        images = [apply(left, w) for w in lifts]
    for w, v in zip(lifts, images):
        assert not apply(last, w)
        assert keep is None or set(v) <= keep
    return images, lifts


def source():
    """Boundary of the simplex of six columns of A^6 / A*(h,p01,...,p05)."""
    p = ft.data()
    frame = ft.geometry(p)[0]
    # At h replace the original row by the other five faces of the augmented
    # list. The residue match is checked in transfers, independently of L,J.
    packets = ft.transfers(p)
    extra = ft.transfers(ft.star(p), True)
    assert packets[0] == extra[0]
    changes = packets + extra[1:]
    pivot = apply(packets, dict.fromkeys(range(15), 1))
    B, X = [], []
    for i, f in enumerate(frame):
        face = omit(ft.N, i)
        B.append({omit(face, j): (-1)**k for k, j in enumerate(face)})
        x = {}
        for k, j in enumerate(face):
            tail = tuple(frame[a] for a in omit(face, j))
            axpy(x, ft.orbit_flags(f, tail), (-1)**k)
        if i == 0:
            x = ft.add(x, pivot, -1)
        assert not ft.panel(x, (1, 2, 3, 4))
        X.append(x)
    R = [scaled(ft.panel(u, (0,)), -1) for u in X]
    z = {i: (-1)**i for i in ft.N}
    assert not apply(B, z) and len(Basis(B)) == 5
    assert apply(R, z) == ft.panel(pivot)
    assert apply(X, z) == ft.add(scaled(ft.apartment(frame), -1), pivot, -1)
    return B, R, X, changes, z


def primitive_system(B, R):
    """Include actual boundary witnesses for the two stable eigenvalue tests.

    The coloured vertices are diag(2^i,1,1,1,1), stored as exponent vectors.
    Four auxiliary columns are separate six-vertex chains. They have no
    residual output. Nothing is quotiented by a numerical homology guess.
    """
    diag = [(i, 0, 0, 0, 0) for i in ft.N]
    inc = [a+(0,)*5 for a in diag]
    double = [a+a for a in diag]
    wedge = [tuple(x+y for x, y in combinations(a, 2)) for a in diag]
    def image(block, vertices, face):
        a = vertices[face[0]]
        return (block, tuple((i, tuple(x-y for x, y in zip(vertices[i], a))) for i in face))
    rows = []
    for i, beta in enumerate(B):
        face = omit(ft.N, i)
        col = {image(0, diag, f): v for f, v in beta.items()}
        for k, morphism, scalar in ((1, double, 2), (2, wedge, 3)):
            axpy(col, {image(k, morphism, face): 1}, 1)
            axpy(col, {image(k, inc, face): 1}, -scalar)
        rows.append(col)
    for k, morphism in ((1, double), (1, inc), (2, wedge), (2, inc)):
        rows.append({image(k, morphism, omit(ft.N, i)): -(-1)**i for i in ft.N})
    assert len(set().union(*rows)) == 39
    assert len(Basis(rows)) == 9
    assert not apply(rows, dict(enumerate((1, -1, 1, -1, 1, -1, 1, -2, 1, -3))))
    assert not Basis(rows[:-1]).kernel  # no admissible input in the smaller test
    return rows, R+[{} for _ in range(4)]


def native(root, B, C, R, positive):
    """Exact change of coordinates into a small two-term cochain problem."""
    b, c = Basis(B), Basis(C)
    faces = sorted(b.pivots)
    both = Basis(C+R)
    target = sorted(both.pivots)
    # Restriction to pivot rows is injective on the spans, even in the
    # negative case. Use *actual* columns for C (independent in this replay).
    assert len(C) == len(c)
    assert len(Basis([{r: col[r] for r in target if r in col} for col in C+R])) == len(both)
    assert len(Basis([{r: col[r] for r in faces if r in col} for col in B])) == len(b)
    def build(cols, rows, degree):
        a, b = len(cols), len(rows)
        d = [['0']*a+[str(u.get(j, 0)) for j in rows] for u in cols]
        return dict(grading='cochain', degrees=[degree]*a+[degree+1]*b,
                    d=d+[['0']*(a+b) for _ in rows])
    src, dst = build(B, faces, 0), build(C, target, -1)
    zero = ['0']*len(dst['d'])
    fun = [['0']*len(C)+[str(u.get(j, 0)) for j in target] for u in R]
    goal = dict(kind='chain.homotopy', method='homotopy_equations', ring='Q',
                format='encabulator/solver-goal-v1', source=src, target=dst,
                f=fun+[zero]*len(faces), g=[zero]*len(src['d']))
    req = dict(goal=goal, mode='auto',
               objective=dict(scope='finite_complex', conclusion=dict(type=goal['method']),
                              allowed_assumptions=[]),
               limits=dict(construct_work=10000000, replay_work=10000000, max_bits=1024, max_attempts=1))
    import tempfile
    exe = root/'companions/mcp/native/target/release/encabulator-solver'
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/'request.json'
        path.write_text(json.dumps(req))
        result = json.loads(subprocess.check_output([exe, 'solve', '--request', path]))
    assert result['status'] == 'checked', str(result)[:900]
    evidence = result['evidence']['result']
    spec = importlib.util.spec_from_file_location('homological', root/'verification/check_solver_homological.py')
    verifier = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(verifier)
    verifier.check(goal, evidence)
    assert evidence['conclusion']['homotopic'] == positive
    if positive:
        h = [[Fraction(x) for x in col] for col in evidence['proof']['h']]
        A = [{j: x for j, x in enumerate(col[:len(C)]) if x} for col in h[:len(B)]]
        # h on degree 1 lands in restricted target coordinates. Pull these
        # back through the basis of im[C,R] before replay on all rows.
        keys = Basis([{k: u[k] for k in target if k in u} for u in C+R])
        H = {}
        for p, col in zip(faces, h[len(B):]):
            r, pre = keys.reduce({k: x for k, x in zip(target, col[len(C):]) if x})
            assert not r
            H[p] = apply(C+R, pre)
        replay(B, C, R, A, H)
    return positive


def torus_block(engine):
    """Build the J-kernel generator from the translated cube on actual flags."""
    import translated_gluing as cube
    groups = defaultdict(list)
    whole = {}
    for j, p in enumerate(cube.CUBE):
        frame = cube.lifts(j, p)
        for i, face in cube.faces(p).items():
            u = tuple(frame[a] for a in omit(cube.INDEX, i))
            ft.mds(ft.H, u)
            x = ft.orbit_flags(ft.H, u)
            e = cube.parity(p)*(-1)**i
            groups[face].append((e, u, x))
            axpy(whole, x, e)
    assert whole and not ft.panel(whole, (1, 2, 3, 4))
    paired = []
    for (a, u, x), (b, v, y) in groups.values():
        assert a == -b
        # These representatives include independent column scalars. Compare
        # cross ratios on all six points after fixing the first point.
        def ratios(t):
            ev = [[sum(c*x**i for i, c in enumerate(a))+
                   y*sum(c*x**i for i, c in enumerate(b)) for x, y in cube.POINTS]
                  for a, b in t]
            return [[Fraction(z*ev[0][0], row[0]*ev[0][i])
                     for i, z in enumerate(row)] for row in ev]
        assert ratios(u) == ratios(v)
        paired.append(scaled(ft.add(x, y, -1), a))
    left = [ft.panel(x, (0,)) for x in paired]
    last = [ft.panel(x, (4,)) for x in paired]
    labels = [ft.span((ft.H,))]*len(paired)
    out, lifts = protected(left, last, labels)
    assert len(out) == 1
    assert ft.panel(whole, (0,)) and apply(paired, scaled(lifts[0], -1)) == whole
    assert not Basis(last[:-1]).kernel
    if engine:
        assert engine.rank(last) == len(last)-1
        assert engine._solve(out, ft.panel(whole, (0,))) == {0: -1}
    return len(paired), len(whole), len(out[0])


def rank_check(engine):
    """Check independent elimination against the rank of the full block map."""
    rng = Random(1701)

    def matrix(m, n, offset=0):
        return [{i+offset: a for i in range(m) if (a := rng.randint(-2, 2))} for _ in range(n)]

    counts = [0, 0]
    for _ in range(600):
        n, b, c, h = (rng.randrange(8) for _ in range(4))
        B, R, C = matrix(b, n, 12), matrix(h, n), matrix(h, c)
        joint = engine.rank([x | y for x, y in zip(B, R)]+C)
        ok = factor(B, C, R)[0]
        assert ok == (joint == engine.rank(B)+engine.rank(C))
        counts[ok] += 1
    assert counts == [128, 472]
    return counts


def check(root=None, full=False, solver_root=None):
    engine = load_engine(root) if root else None
    B, R, X, changes, z = source()
    rows = sorted({r for col in changes for r in ft.panel(col)} | {r for u in R for r in u})
    ids = {k: i for i, k in enumerate(rows)}
    # Short row numbers only speed up repeated exact rank checks.
    panels = list(map(ft.panel, changes))
    left = [{r: v for r, v in col.items() if r[0] == 0} for col in panels]
    last = [{r: v for r, v in col.items() if r[0] == 4} for col in panels]
    labels = []
    for col in changes:
        f, = {key[0] for key in col}
        labels.append(f)
    need = apply(R, z)
    Bp, Rp = primitive_system(B, R)
    for start in (0, 1):
        C, lifts = protected(left[start:], last[start:], labels[start:])
        assert len(C) == 1-start
        ok, a, h = factor(B, C, R, engine)
        assert ok == (start == 0)
        if ok:
            # Lift A z through every original transfer, including exterior rows.
            coeff = apply(lifts, apply(a, z))
            solution = ft.add(apply(X, z), apply(changes, coeff))
            assert not ft.panel(solution, range(5))
            assert solution == scaled(ft.apartment(ft.geometry(ft.data())[0]), -1)
            assert set(coeff) == set(range(15))
        else:
            assert dot(h, apply(R, a)) == 1 and not apply(B, a)
        assert factor(Bp, C, Rp, engine)[0] == ok
        if solver_root:
            native(solver_root, Bp, C, Rp, ok)
    inside, _ = protected(left, last, labels, set(need))
    assert len(Basis(inside)) == 1
    smaller, _ = protected(left, last, labels, set(need)-{min(need)})
    assert len(Basis(smaller)) == 0
    if full:
        def short(cols):
            return [{ids[k]: v for k, v in u.items()} for u in cols]
        def profile(indices):
            cols, l, j = (short([a[i] for i in indices]) for a in (panels, left, last))
            measure = engine.rank if engine else lambda v: len(Basis(v))
            l0, j0, r = measure(l), measure(j), measure(cols)
            target = short([need])[0]
            return l0, j0, r, r-j0, measure(cols+[target]) == r, measure(l+[target]) == l0
        all_ids = set(range(29))
        counts = Counter(profile(sorted(all_ids-{i})) for i in all_ids)
        assert profile(sorted(all_ids)) == (28, 28, 29, 1, True, True)
        assert counts == {(28, 28, 28, 0, False, True): 1,
                          (27, 28, 28, 0, False, False): 14,
                          (28, 27, 28, 1, True, True): 14}
    return len(B), len(set().union(*B)), len(need), len(changes), len(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path)
    parser.add_argument('--solver-root', type=Path)
    parser.add_argument('--full', action='store_true')
    a = parser.parse_args()
    print('source, faces, residual, transfers, panel union', check(a.engine, a.full, a.solver_root))
    if a.full:
        print('cube transfers, flags, first rows', torus_block(load_engine(a.engine) if a.engine else None))
        if a.engine:
            print('block rank controls, no and yes', rank_check(load_engine(a.engine)))
    if a.solver_root:
        print('native homotopy and independent replay: full true, restricted false')
