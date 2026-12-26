"""Check which switch coordinates lose rank on the sum-zero hyperplane.

    .venv/bin/python -B roadmap/elliptic_rank.py
"""
from collections import Counter

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

from flint import fmpz_mat

from elliptic_peak import ZERO, coordinates, orbit, run


def check():
    run()
    _, index, _ = coordinates(orbit())
    result = {}
    for (q, x), (column, _) in index.items():
        total = sum(q[0], ZERO)
        forms = [a+a+a-total for a in x]
        v = [-sum(f) for f in forms]
        score = 6*sum(z*z for z in v)+sum(v)**2
        rank = fmpz_mat([list(f) for f in forms]+[[1]*6]).rank()-1
        assert result.setdefault(column, (score, rank)) == (score, rank)
    counts = Counter(result.values())
    assert counts == {(972, 2): 15, (567, 3): 180, (324, 3): 180,
                      (243, 3): 120, (0, 3): 45}
    print("rank profile", sorted(counts.items()))


if __name__ == "__main__":
    check()
