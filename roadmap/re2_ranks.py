"""Run the non-split pilot through Encabulator 2's exact linear algebra.

Run from the repository root (needs encabulator-linear; see encabulator.py):

    .venv/bin/python -B roadmap/re2_ranks.py 4 5            ranks: FLINT, exact over Q, modulo 2^61 - 1
    .venv/bin/python -B roadmap/re2_ranks.py --gap 4 5      certified gap dim ker J - rank S
    .venv/bin/python -B roadmap/re2_ranks.py --smith 4      Smith form of the span matrix S

J is the closed-space matrix and S holds the relation and base columns. The gap is
(columns of J - rank J) - rank S. Every number comes with a certificate that encabulator-linear replays
with an independent checker. The earlier routines in roadmap/re2 (128-bit, refusing the larger span
matrices) are superseded and kept only to replay older output.
"""
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import encabulator  # noqa: E402
import nonsplit as N  # noqa: E402

PRIME = 2**61 - 1
captured = []
_mat = N.mat


def mat(nr, nc, f):
    m = _mat(nr, nc, f)
    captured.append(m)
    return m


def rows(m):
    return [[int(m[i, j]) for j in range(m.ncols())] for i in range(m.nrows())]


def main():
    args = sys.argv[1:]
    mode = args.pop(0) if args and args[0].startswith("--") else "--ranks"
    N.mat = mat
    for depth in map(int, args or ["4"]):
        for arm in N.ARMS[:2]:
            captured.clear()
            N.study(arm[0], depth, *arm[1:])
            J, S = captured[0], captured[2]
            label = f"{arm[0]} degree={depth}"
            if mode == "--gap":
                r = encabulator.gap(rows(J), rows(S), J.ncols())
                print(f"== {label}\ngap={r['gap']} rank_J={r['rank_J']} kernel_J={r['kernel_J']} "
                      f"rank_S={r['rank_S']} certificate={r['certificate_sha256'][:16]} checked={r['checked']}")
            elif mode == "--smith":
                with tempfile.TemporaryDirectory() as folder:
                    path = Path(folder, "S.json")
                    encabulator.write(path, rows(S), S.ncols())
                    r = encabulator.run("smith", path)
                print(f"{label} S={S.nrows()}x{S.ncols()}: rank={r['rank']} invariant factors {r['invariant_counts']} "
                      f"torsion={r['torsion'] or 'none'} checked={r['checked']}")
            else:
                for name, m in (("J", J), ("S", S)):
                    exact = encabulator.rank(rows(m), m.ncols())
                    modular = encabulator.rank(rows(m), m.ncols(), modulus=PRIME)
                    print(f"{label} {name}={m.nrows()}x{m.ncols()} flint={m.rank()} "
                          f"| exact rank={exact['rank']} checked={exact['checked']} "
                          f"| mod 2^61-1 rank={modular['rank']}")


if __name__ == "__main__":
    main()
