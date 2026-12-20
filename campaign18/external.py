"""Check extra labels, short residuals and all eight-point sets from a fixed base."""
from glue import rank
from atlas import Atlas, labels, systems, G
from edges import I, O, U, cross, det, eq, Counter, combinations, read, record, sys
from math import comb


def survey():
    A = Atlas(labels)
    result = []
    dims = Counter()
    for t in combinations(range(5, len(labels)), 3):
        ids, S, R, B = A.window(list(range(5)) + list(t))
        r, b = (rank(R), rank(B))
        assert r + b == R.cols
        result.append([list(t), R.rows, R.cols, r, b])
        dims[b] += 1
    assert len(result) == comb(15, 3)
    print('eight labels', len(result), min(dims), max(dims), flush=True)
    return result


def triples(A, R):
    # A two-against-three cut with a disjoint one-word replacement
    # requires a three-column relation. Each edge occurs at least twice.
    masks = [sum((1 << j for j in c)) for u, c in A.reps]
    assert all(masks)
    hits = []
    checks = 0
    for i, j in combinations(range(len(masks)), 2):
        a, b = (masks[i], masks[j])
        need = a ^ b
        allowed = a | b
        for k in range(j + 1, len(masks)):
            c = masks[k]
            if need & c != need or allowed & c != c:
                continue
            checks += 1
            L = R[:, [i, j, k]]
            K = L.nullspace()
            if K and all((any((v[t] for v in K)) for t in range(3))):
                hits.append([i, j, k])
    return [checks, hits]


def rechart(A, S):
    # Normalize each six-tuple separately, retaining the orientation of all its faces.
    count = 0
    outside = 0
    for u in S:
        w = [A.L[i] for i in u]
        v = [I, O, U] + [cross(*w[:3], a) for a in w[3:]]
        assert all((det(a, b) % G for a, b in combinations(v, 2)))
        if any((not any((eq(a, b, G) for b in A.L)) for a in v)):
            outside += 1
        for idx in combinations(range(6), 4):
            assert eq(cross(*(w[i] for i in idx)), cross(*(v[i] for i in idx)), G)
        count += 1
    return [count, outside]


def main(generate):
    data = []
    for name, L in systems():
        A = Atlas([labels[j] for j in L])
        ids, S, R, B = A.window(range(10))
        t = triples(A, R)
        r = rechart(A, S)
        print(name, t[0], len(t[1]), r, flush=True)
        data.append([name, t, r])
    data.append(survey())
    save = '../campaign18/external.json.gz'
    if generate:
        record(save, data)
    else:
        assert data == read(save)

if __name__ == '__main__':
    main('--generate' in sys.argv)
