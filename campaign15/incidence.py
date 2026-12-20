"""Generate all surviving five-column support diagrams, before cross-ratio realization."""
from itertools import combinations, permutations, product
from collections import Counter
from fractions import Fraction as Q
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'campaign14'))
from search import Engine
import gzip, json


def read(name):
    return json.loads(gzip.decompress((here / name).read_bytes()))


def record(name, data):
    b = json.dumps(data, sort_keys=True, separators=(',', ':')).encode()
    (here / name).write_bytes(gzip.compress(b, mtime=0))
if not __debug__:
    raise RuntimeError('Assertions required')
I = range(5)
S = [p for n in range(5, 1, -1) for p in combinations(I, n)]


def shapes(deg):
    G = [p for p in permutations(I) if tuple((deg[i] for i in p)) == deg]
    seen = set()
    pairs = list(combinations(I, 2))
    bounds = {e: min(max((deg[i] for i in e)) - 2, 3 if all((deg[i] == 5 for i in e)) else 2) for e in pairs}

    def gen(j, left, L):
        # enumerate triples and up then fill binary degrees
        if not any(left):
            key = tuple(sorted(L))
            if key not in seen:
                for p in G:
                    seen.add(tuple(sorted((tuple(sorted((p[i] for i in q))) for q in key))))
                yield key
            return
        if j == len(S) or sum(left) < 2:
            return
        if max(left) * 2 > sum(left):
            return
        for h in range(j, len(S)):
            q = S[h]
            if len(q) == 2:
                if q[0] != next((i for i in I if left[i])):
                    continue
                if sum(left) % 2:
                    return
            if any((not left[i] for i in q)):
                continue
            if any((not bounds[p] for p in combinations(q, 2))):
                continue
            for p in combinations(q, 2):
                bounds[p] -= 1
            yield from gen(h, tuple((x - (i in q) for i, x in enumerate(left))), L + [q])
            for p in combinations(q, 2):
                bounds[p] += 1
    yield from gen(0, deg, [])


def known(L, mask):
    rows = [q for q in L if set(q) & mask]
    return mask | {i for i in I if sum((i in q for q in rows)) >= 2}


def closure(L, seed):
    mask = set(seed)
    while mask != known(L, mask):
        mask = known(L, mask)
    return mask


def shared(L, i, j):
    return sum((i in q and j in q for q in L))


def orbit_images(deg, L):
    for p in permutations(I):
        if tuple((deg[i] for i in p)) == deg:
            yield tuple(sorted((sum((1 << p[i] for i in q)) for q in L)))


def trial(deg, reference):
    out = []
    for L in shapes(deg):
        for image in set(orbit_images(deg, L)):
            reference.remove(image)
        if any((len(closure(L, [i])) == 5 for i, d in enumerate(deg) if d < 5)):
            continue
        out.append(L)
    assert not reference
    return out


def coeff(deg, L):
    # row weights for three-row forms all 1 or 1,2,2
    J = [i for i in I if deg[i] == 3]
    for choice in product(*[[None] + [j for j, q in enumerate(L) if i in q] for i in J]):
        d = dict(zip(J, choice))
        m = [{i: 2 if d.get(i) is not None and d[i] != j else 1 for i in q} for j, q in enumerate(L)]
        for odds in range(1, 32):
            if all((sum((a for i, a in row.items() if odds >> i & 1)) % 2 == 0 for row in m)):
                yield m
                break


def possible(m):
    # Check the binary component of column 0. If disconnected, leave
    # the remaining constraints to the exhaustive sign and geometry checks.
    V = {0: Q(1)}
    for _ in I:
        for row in m:
            if len(row) != 2:
                continue
            a, b = row
            for i, j in [(a, b), (b, a)]:
                if i not in V:
                    continue
                c = V[i] * Q(row[i], row[j])
                if V.setdefault(j, c) != c:
                    return False
    if len(V) < 5:
        return True
    for row in m:
        signs = product([1, -1], repeat=len(row))
        if not any(sum(s * row[i] * V[i] for s, i in zip(sgn, row)) == 0 for sgn in signs):
            return False
    return True


def path(deg, L):
    paths = []
    for p in permutations(I):
        a, b = p[:2]
        h = shared(L, a, b)
        if h != 3 and (not (deg[a] == deg[b] == 3 and h == 1)):
            continue
        V = []
        for i, c in enumerate(p[2:], 2):
            N = [e for e in L if c in e and any((x in e for x in p[:i]))]
            M = Counter((sum((1 << j for j in range(i) if p[j] in q)) for q in N))
            H = Counter((sum((1 << j for j in range(i) if p[j] in q)) for q in L))
            if len(N) < 2:
                break
            T = sorted((H[k] for k, n in M.items() for _ in range(n)))
            V.append((len(N), -T[0] * T[1]))
        if len(V) == 3:
            paths.append((h, *V, p))
    if paths:
        return max(paths)


def catalog(file):
    reference = {}
    with open(file) as src:
        for line in src:
            d, *r = line.split()
            deg = tuple(map(int, d))
            word = tuple(map(int, r))
            assert word not in reference.setdefault(deg, set())
            reference[deg].add(word)
    print(sum(map(len, reference.values())), 'independent labelled incidence lists')
    # Keep one representative under equal-degree column permutations.
    cases = []
    for a in (1, 0):
        for r in range(6 - a):
            deg = (4,) * a + (3,) * r + (5,) * (5 - r - a)
            E = trial(deg, reference.pop(deg))
            n = 0
            for L in E:
                if not any((possible(m) for m in coeff(deg, L))):
                    continue
                route = path(deg, L)
                n += 1
                cases.append([list(deg), list(map(list, L)), list(route[-1]) if route else None])
            print(deg, len(E), n, flush=True)
    assert not reference
    return cases

if __name__ == '__main__':
    A = catalog(sys.argv[1])
    print('survivors', len(A), 'unseeded', sum((p is None for d, L, p in A)))
    if sys.argv[2:] == ['--generate']:
        record('patterns.json.gz', A)
    else:
        assert A == read('patterns.json.gz')
