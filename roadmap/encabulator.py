"""Exact linear algebra through Encabulator 2's `encabulator-linear` command.

Every call writes encabulator/sparse-matrix-v1 files, runs one command and returns its JSON
summary. The command builds a certificate, replays it with an independent checker and reports
`"checked": true`; ranks are exact over Q at every size (a nonzero minor modulo a prime for the
lower bound, an exact kernel basis for the upper bound). Certificates can be kept with `out=` and
replayed later with `check`, or by Encabulator's standard-library checker
verification/check_linear.py.

The executable is found from ENCABULATOR_LINEAR, then PATH, then the full installation of a
sibling Riemann-Encabulator-2 checkout (`python3 -I companions/mcp/install.py --full`).
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
FORMAT = "encabulator/sparse-matrix-v1"
SIBLING = HERE.parents[1] / "Riemann-Encabulator-2/.mcp-local/bin/encabulator-linear"


def executable():
    for candidate in (os.environ.get("ENCABULATOR_LINEAR"), shutil.which("encabulator-linear"), SIBLING):
        if candidate and Path(candidate).is_file():
            return str(candidate)
    raise FileNotFoundError("encabulator-linear not found: set ENCABULATOR_LINEAR or install "
                            "Riemann-Encabulator-2 with companions/mcp/install.py --full")


def canonical(rows, columns, entries):
    """The byte layout of the engine fixtures; its SHA-256 is the matrix digest in certificates."""
    body = ",".join(f'[{i},{j},"{v}"]' for i, j, v in entries)
    return f'{{"format":"{FORMAT}","rows":{rows},"columns":{columns},"entries":[{body}]}}'.encode()


def entries(rows):
    return [(i, j, int(v)) for i, row in enumerate(rows) for j, v in enumerate(row) if int(v)]


def sparse(rows, columns):
    """Encode a dense list of integer rows; returns (bytes, sha256)."""
    data = canonical(len(rows), columns, entries(rows))
    return data, hashlib.sha256(data).hexdigest()


def write(path, rows, columns):
    """Write one matrix file and return its manifest entry."""
    data, digest = sparse(rows, columns)
    Path(path).write_bytes(data + b"\n")
    return {"file": Path(path).name, "rows": len(rows), "columns": columns,
            "nonzeros": len(entries(rows)), "sha256": digest}


def run(*args):
    done = subprocess.run([executable(), *map(str, args)], capture_output=True, text=True, check=False)
    lines = done.stdout.strip().splitlines()
    reply = json.loads(lines[-1]) if lines else {}
    if done.returncode or not reply.get("checked"):
        raise RuntimeError(f"encabulator-linear {args[0]} failed: {done.stdout.strip()} {done.stderr.strip()}")
    return reply


def _with_files(matrices, command, extra=(), out=None):
    with tempfile.TemporaryDirectory() as folder:
        paths = []
        for k, (rows, columns) in enumerate(matrices):
            path = Path(folder, f"m{k}.json")
            path.write_bytes(sparse(rows, columns)[0] + b"\n")
            paths.append(path)
        options = [*extra, *(["--out", out] if out else [])]
        return run(command, *paths, *options)


def rank(rows, columns, modulus=None, out=None):
    """Certified rank over Q (or F_p). Returns the summary; summary["rank"] is the value."""
    if not rows or not columns:
        return {"rank": 0, "kernel_dimension": columns, "checked": True, "field": "Q"}
    extra = ["--modulus", modulus] if modulus else []
    return _with_files([(rows, columns)], "rank", extra, out)


def gap(J, S, columns, old=None, out=None, folder=None):
    """Certified gap = dim ker J - rank S for J S = 0 (J has `columns` columns, S has `columns` rows).

    With old (a list of column indices) the gap is split into inherited and new parts.
    """
    s_columns = len(S[0]) if S else 0
    with tempfile.TemporaryDirectory() as scratch:
        where = Path(folder or scratch)
        files = [where / "J.json", where / "S.json"]
        files[0].write_bytes(sparse(J, columns)[0] + b"\n")
        files[1].write_bytes(sparse(S, s_columns)[0] + b"\n")
        extra = []
        if old is not None:
            (where / "old.json").write_text(json.dumps(list(old)))
            extra = ["--old-columns", where / "old.json"]
        return run("gap", *files, *extra, *(["--out", out] if out else []))


def check(certificate, *inputs, old=None):
    """Replay a stored certificate against its input files."""
    return run("check", certificate, *inputs, *(["--old-columns", old] if old else []))
