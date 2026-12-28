"""Simultaneous prism incidence, transport and the surviving terminal rows.

    python3 -IB roadmap/flag_overlaps.py --engine ../Riemann-Encabulator-2

See FLAG-OVERLAPS.md. The rational equations retain the ordered transported
flag labels. See overlap_curve.py for geometric checks of the rank-ten rows.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from matrix_loops import apply, load_engine, rank
from short_apex import prefixes
from source_factorization import Basis, axpy
from source_torus import key, path, parity, skip

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def change(t, i, step):
    return t[:i]+(t[i]+step,)+t[i+1:]


@lru_cache(None)
def cell(m, a, k, engine=None):
    """Compress one cell on separate rows, prior to imposing geometric equalities."""
    assert m >= 3 and a > 0 and 1 <= k <= m+1
    upper = [v for v in prefixes(a, m+1) if all(t < a for t in v[:k])]
    lower = list(prefixes(a-1, m+1))
    # Vertices of the incidence graph are evaluation and deletion columns.
    # A row (v,i) has a positive prefix in slot i before taking the face.
    idx = {v: j for j, v in enumerate(upper+lower)}
    assert len(idx) == len(upper)+len(lower)
    cols = [{} for _ in idx]
    faces = [set() for _ in range(m+1)]
    for v in upper:
        for i, t in enumerate(v):
            if t:
                cols[idx[v]][v, i] = (-1)**i
            else:
                faces[i].add(skip(v, i))
    missing = Counter()
    for u in lower:
        for i in range(m+1):
            v = change(u, i, 1)
            if i < k and v[i] == a:
                assert sum(v) == a
                missing[i] += 1
            else:
                cols[idx[u]][v, i] = -(-1)**i
    assert missing == Counter(range(k))
    assert not apply(cols, dict.fromkeys(range(len(cols)), 1))
    assert sum(map(len, cols)) == 2*((m+1)*len(lower)-k)
    # A tree of unit pivots certifies the integral result even on large blocks.
    neighbours = [[] for _ in idx]
    for v in upper:
        for i, t in enumerate(v):
            if t:
                j, l = idx[v], idx[change(v, i, -1)]
                neighbours[j].append(l)
                neighbours[l].append(j)
    seen, order = {0}, [0]
    for j in order:
        for l in neighbours[j]:
            if l not in seen:
                seen.add(l)
                order.append(l)
    assert len(seen) == len(cols)
    if engine:
        assert engine.rank(cols) == len(cols)-1
    for i, group in enumerate(faces):
        assert len(group) == len(list(prefixes(a, m)))-k+int(i < k)
    return len(upper), len(lower), sum(map(len, cols))//2, tuple(map(len, faces))


def decorate(word, split):
    """Colour-preserving flag labels. The first split vertices are short."""
    return tuple(((c, int(i >= split)), x) for i, (c, x) in enumerate(word))


def prism(word):
    m = len(word)
    for i in range(m):
        u = word[:i+1]+word[i:]
        yield decorate(u, i+1), (-1)**i


def face_boundary(word):
    return {key(skip(word, i)): (-1)**i for i in range(len(word))}


def six_facets():
    vertices = tuple((i, (0,)*4) for i in range(6))
    return {skip(vertices, i): (-1)**i for i in range(6)}


def torus():
    return {path(r, p): parity(p) for r in range(5) for p in permutations(range(4))}


def endpoints(word):
    return {key(decorate(word, 0)): 1, key(decorate(word, len(word))): -1}


def transport(source, engine=None):
    """Compare all incidences after normalization by the first vertex."""
    origin, top, lower, boundary, switches, goal = {}, {}, {}, {}, [], {}
    counts = Counter()
    for word, c in source.items():
        m = len(word)
        axpy(origin, face_boundary(word), c)
        axpy(goal, endpoints(word), c)
        for eta, sign in prism(word):
            axpy(top, {key(eta): sign}, c)
            for j in range(m+1):
                face = key(skip(eta, j))
                axpy(boundary, {face: sign*(-1)**j}, c)
                counts[face] += 1
        for j in range(m):
            for eta, sign in prism(skip(word, j)):
                axpy(lower, {key(eta): sign*(-1)**j}, c)
    assert not origin and not lower and boundary == goal
    # Compare independently on every top cell, retaining a row per transported face.
    for eta in top:
        switches.append(face_boundary(eta))
    assert apply(switches, dict(enumerate(top.values()))) == goal
    assert all(t == 1+int(face not in goal) for face, t in counts.items())
    # No terminal rows can be discarded in this free module.
    one_end = {f: v for f, v in goal.items() if f[0][0][1]}
    assert len(one_end)*2 == len(goal)
    span = engine.rank if engine else rank
    assert span(switches) == span(switches+[goal]) == len(top)
    assert span(switches+[one_end]) == len(top)+1
    assert span(switches[:-1]+[goal]) == len(top)
    return len(source), len(top), len(counts)-len(goal), len(goal)


def overlap_dimensions():
    """All actually shared faces in the six-facet input, through singletons."""
    source = six_facets()
    m = len(next(iter(source)))
    result = []
    for length in range(m, 1, -1):
        faces = {key(v) for word in source for v in combinations(word, length)}
        maps = [face_boundary(v) for v in sorted(faces)]
        a = Basis(maps)
        if length == m:
            assert len(a.kernel) == 1
        else:
            assert len(a.kernel) == len(previous)
            assert all(not apply_by_label(faces, col) for col in previous)
        previous = [col for col, _ in a.pivots.values()]
        result.append((len(faces), len(a)))
    return tuple(result)


def apply_by_label(faces, col):
    result = {}
    for face, weight in col.items():
        assert face in faces
        axpy(result, face_boundary(face), weight)
    return result


def collar(word):
    """Cones over every nonempty face. Use absolute lifts until taking orbits."""
    v = (("face", key(word)), word[0][1])
    ordinary = tuple((("vertex", colour), x) for colour, x in word)
    prism_terms = {(v,)+ordinary: 1}
    if len(word) == 1:
        return prism_terms, {(v,): 1}
    subdivision = {}
    for j in range(len(word)):
        p, d = collar(skip(word, j))
        axpy(prism_terms, {(v,)+t: c for t, c in p.items()}, -(-1)**j)
        axpy(subdivision, {(v,)+t: c for t, c in d.items()}, (-1)**j)
    return prism_terms, subdivision


def all_faces(source):
    """Retain every face orbit, including the all-short endpoint."""
    boundary, expected, incidence, types = {}, {}, Counter(), Counter()
    evals = dels = interior = units = 0
    for word, c in source.items():
        p, d = collar(word)
        ordinary = tuple((("vertex", colour), x) for colour, x in word)
        axpy(expected, {key(ordinary): 1}, c)
        for t, weight in d.items():
            axpy(expected, {key(t): weight}, -c)
        for t, weight in p.items():
            k = sum(label[0] == "face" for label, _ in t)
            assert all((label[0] == "face") == (j < k) for j, (label, _) in enumerate(t))
            types[k] += 1
            face = face_boundary(t)
            axpy(boundary, face, c*weight)
            incidence.update(face.keys())
            e, b, pairs, _ = cell(len(word), 5, k)
            evals += e
            dels += b
            interior += pairs
            units += k
    assert boundary == expected
    assert all(n == 1+int(t not in expected) for t, n in incidence.items())
    # Only for these two closed oriented pseudomanifolds, every inner face has two sides.
    assert all(abs(n) == 1 for n in boundary.values())
    return (tuple(types[k] for k in sorted(types)), len(incidence)-len(boundary),
            len(boundary), evals, dels, interior, units)


def collar_pivots(source):
    """Check a unit triangular minor in the uncollected incidence equations."""
    pivots, by_cell, last = {}, {}, {}
    for word, c in source.items():
        terms, _ = collar(word)
        for t, w in terms.items():
            k = sum(label[0] == "face" for label, _ in t)
            col = key(t)
            assert col not in by_cell
            by_cell[col] = (k, c*w)
            # Delete the last apex. The only possible other incident cell
            # is the parent, with one fewer short slot.
            row = key(skip(t, k-1))
            assert row not in pivots
            pivots[row] = col
            if k == len(word):
                end = key(t[:-1])
                assert end not in last
                last[end] = col
    assert len(pivots) == len(by_cell)
    equations = {f: {} for f in pivots}
    for t in by_cell:
        for f, sign in face_boundary(t).items():
            if f in equations:
                equations[f][t] = sign
    roots = 0
    for f, col in pivots.items():
        k, coeff = by_cell[col]
        eq = equations[f]
        assert eq[col] == (-1)**(k-1) and len(eq) == 1+int(k > 1)
        if k == 1:
            roots += 1
        else:
            parent, = (t for t in eq if t != col)
            depth, weight = by_cell[parent]
            assert depth == k-1 and weight*eq[parent]+coeff*eq[col] == 0
    assert roots == len(source)
    return roots, len(by_cell)-roots, len(last)


def check(root=None):
    engine = load_engine(root) if root else None
    local = [cell(5, 5, k, engine) for k in range(1, 7)]
    assert [row[:3] for row in local] == [(252-k, 126, 756-k) for k in range(1, 7)]
    for k in range(1, 7):
        assert cell(5, 1, k)[0] == 6-k
    assert overlap_dimensions() == ((6, 5), (15, 10), (20, 10), (15, 5))
    return transport(six_facets(), engine), transport(torus(), engine)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    print("top, prism, interior, endpoint", check(args.engine))
    for src in ([six_facets, torus] if args.full else [six_facets]):
        print(src.__name__, "by depth, interior, endpoint, R, delta, paired, units",
              all_faces(src()))
        print("roots, child pivots, terminal faces", collar_pivots(src()))
