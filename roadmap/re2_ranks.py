"""Recompute the non-split pilot ranks with Encabulator 2's Rust routines.

Build first: cargo build --release --offline --manifest-path roadmap/re2/Cargo.toml
Run from the repository root: .venv/bin/python -B roadmap/re2_ranks.py 4
Prints, per arm, the closed-space matrix J and the span matrix S with the FLINT
rank, the exact certified rank from the Encabulator core and the rank modulo
2^61 - 1 from its SolutionModule. The gap is (columns of J - rank J) - rank S.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nonsplit as N  # noqa: E402

BIN = Path(__file__).resolve().parent / "re2/target/release/re2-rank"
PRIME = 2**61 - 1
captured = []
_mat = N.mat


def mat(nr, nc, f):
    m = _mat(nr, nc, f)
    captured.append(m)
    return m


def re2(m, modulus):
    rows = "\n".join(" ".join(str(int(m[i, j])) for j in range(m.ncols())) for i in range(m.nrows()))
    return subprocess.run([str(BIN)], input=f"{m.nrows()} {m.ncols()} {modulus}\n{rows}",
                          capture_output=True, text=True, check=True).stdout.strip()


def main():
    N.mat = mat
    for depth in map(int, sys.argv[1:] or ["4"]):
        for arm in N.ARMS[:2]:
            captured.clear()
            N.study(arm[0], depth, *arm[1:])
            for name, m in (("J", captured[0]), ("S", captured[2])):
                print(f"{arm[0]} degree={depth} {name}={m.nrows()}x{m.ncols()} flint={m.rank()} "
                      f"| {re2(m, 0)} | {re2(m, PRIME)}")


if __name__ == "__main__":
    main()
