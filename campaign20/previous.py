"""Cross-check the Campaign 17 residual exclusion by matrix multiplication."""
import sys
from pathlib import Path
from collections import Counter
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'campaign17'))
from six import case, factors, get_context, product, Matrix, os
from incidence import read
from engine import digest, pack


def main():
    db, _ = read('../campaign17/six.json.gz')
    seen = set()
    counts = Counter()
    with get_context('fork').Pool(int(os.getenv('JOBS', 6))) as pool:
        for row in pool.imap_unordered(case, [(t, f) for t in (1, 0) for f in reversed(factors(t))]):
            if row:
                seen.update(row[1])
    for m in seen:
        A = Matrix(m)
        assert digest(dict(matrix=pack(A))) in db
        for v in product((-1, 1), repeat=3):
            q = A * Matrix([2, *v])
            j = sum((bool(i) for i in q))
            n = sum(map(abs, q))
            counts[j, n] += 1
            if (j, n) in [(7, 7), (8, 9)]:
                assert sum((bool(a * b) for a, b in zip(q, A[:, 0]))) > 4
    print('matrices/signs', len(seen), sum(counts.values()), 'min l1', min((n for j, n in counts)), 'min support', min((j for j, n in counts)))
    assert len(seen) == len(db) == 2113

if __name__ == '__main__':
    main()
