"""Check that KRS (39)-(41), as encoded by the Campaign 22 pilot, lie in ker Theta for indeterminate
parameters a, b, c (not only on enumerated instances). Includes two controls that must fail.

Run from the repository root:  .venv/bin/python -B roadmap/check_relations.py
"""
from collections import Counter
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "campaign22" / "pilot"))
import pilot as P  # noqa: E402


def theta_sum(terms):
    total = Counter()
    for sign, t in terms:
        if t == P.unit:          # Theta[1] = 0
            continue
        for k, v in P.theta(t).items():
            total[k] += sign * v
    return {k: v for k, v in total.items() if v}


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    a, b, c = (P.x, P.one), (P.y, P.one), (P.z, P.one)
    r22 = list(P.rel22(a, b, c))
    assert len(r22) == 23                                   # 22 symbols and the -3[1] term
    assert not theta_sum(r22), "22-term relation (41) is not closed"
    assert not theta_sum([(1, a), (1, P.turn(a)), (1, P.turn(P.inverse(a))), (-1, P.unit)]), "(40)"
    assert not theta_sum([(1, a), (-1, P.inverse(a))]), "(39) even inversion"
    assert theta_sum([(1, a), (1, P.inverse(a))]), "control: [a]+[1/a] must not be closed"
    flipped = [(-s, t) if i == 4 else (s, t) for i, (s, t) in enumerate(r22)]
    assert theta_sum(flipped), "control: one flipped sign must be detected"
    print("PASS. (39), (40) and (41) are closed for indeterminate a, b, c; both controls detected.")


if __name__ == "__main__":
    main()
