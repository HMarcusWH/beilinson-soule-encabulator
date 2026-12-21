"""Run the non-split pilot through Encabulator 2's Rust routines.

Build first: cargo build --release --offline --manifest-path roadmap/re2/Cargo.toml
Run from the repository root:

    .venv/bin/python -B roadmap/re2_ranks.py 4 5            ranks: FLINT, exact core, modular
    .venv/bin/python -B roadmap/re2_ranks.py --gap 4 5      kernel basis, membership, obstructions
    .venv/bin/python -B roadmap/re2_ranks.py --smith 4      Smith form of the span matrix

J is the closed-space matrix and S holds the relation and base columns. The gap is
(columns of J - rank J) - rank S.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nonsplit as N  # noqa: E402

BIN = Path(__file__).resolve().parent / "re2/target/release"
PRIME = 2**61 - 1
captured = []
_mat = N.mat


def mat(nr, nc, f):
    m = _mat(nr, nc, f)
    captured.append(m)
    return m


def text(m):
    rows = "\n".join(" ".join(str(int(m[i, j])) for j in range(m.ncols())) for i in range(m.nrows()))
    return f"{m.nrows()} {m.ncols()}\n{rows}\n"


def run(binary, data):
    return subprocess.run([str(BIN / binary)], input=data, capture_output=True, text=True,
                          check=True).stdout.strip()


def rank(m, modulus):
    head, body = text(m).split("\n", 1)
    return run("re2-rank", f"{head} {modulus}\n{body}")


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
                print(f"== {label}\n{run('re2-gap', text(J) + text(S))}")
            elif mode == "--smith":
                print(f"{label} S: {run('re2-smith', text(S))}")
            else:
                for name, m in (("J", J), ("S", S)):
                    print(f"{label} {name}={m.nrows()}x{m.ncols()} flint={m.rank()} "
                          f"| {rank(m, 0)} | {rank(m, PRIME)}")


if __name__ == "__main__":
    main()
