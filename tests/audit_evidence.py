"""Audit the certified evidence of the roadmap (Riemann-Encabulator-2 issue 48, G10).

roadmap/evidence/registry.json lists findings that rest on exact computations: each entry states the
claim and its scope, and cites a certificate and its input files by SHA-256. This audit

1. recomputes every digest, so a changed file fails before anything is rechecked;
2. replays every certificate with Encabulator 2's checkers and compares the replayed values with the
   registry: linear certificates with `encabulator-linear check` or the standard-library
   verification/check_linear.py, factorization replies with verification/check_polynomial.py.

Run:  python3 -I tests/audit_evidence.py [--engine RIEMANN_ENCABULATOR_2_CHECKOUT] [--require-recheck]

The engine checkout defaults to ../Riemann-Encabulator-2. Without a checker the audit reports the
digests only, unless --require-recheck is given (CI gives it). claims.json and tests/audit_claims.py,
the historical registry, are unchanged.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    """SHA-256 of the file as stored, as sha256sum prints it."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(message):
    print(f"evidence FAILED: {message}")
    sys.exit(1)


def checkers(engine):
    linear = os.environ.get("ENCABULATOR_LINEAR") or shutil.which("encabulator-linear")
    sibling = engine / ".mcp-local/bin/encabulator-linear"
    if not linear and sibling.is_file():
        linear = str(sibling)
    python_linear = engine / "verification/check_linear.py"
    python_poly = engine / "verification/check_polynomial.py"
    return (linear, python_linear if python_linear.is_file() else None,
            python_poly if python_poly.is_file() else None)


def run(command):
    done = subprocess.run([str(c) for c in command], capture_output=True, text=True)
    lines = done.stdout.strip().splitlines()
    try:
        reply = json.loads(lines[-1]) if lines else {}
    except json.JSONDecodeError:
        reply = {}
    return done.returncode, reply, (done.stdout + done.stderr).strip()[-400:]


def audit(folder, engine, require_recheck, use_native=True):
    registry = json.loads((folder / "registry.json").read_text())
    if registry.get("format") != "beilinson-soule/evidence-v1":
        fail("unknown registry format")
    native, python_linear, python_poly = checkers(engine)
    if not use_native:
        native = None
    if require_recheck and not (native or python_linear):
        fail("no linear checker found (set ENCABULATOR_LINEAR or pass --engine)")
    rechecked, ids = 0, set()
    for entry in registry["entries"]:
        eid = entry["id"]
        if eid in ids:
            fail(f"duplicate id {eid}")
        ids.add(eid)
        cited = [entry["certificate"], *entry["inputs"]] + ([entry["old_columns"]] if entry.get("old_columns") else [])
        cited += [entry["factorizations"]] if entry.get("factorizations") else []
        if entry.get("labels"):
            cited.append(entry["labels"])
        for item in cited:
            path = folder / item["file"]
            if not path.is_file():
                fail(f"{eid}: missing {item['file']}")
            if sha256(path) != item["sha256"]:
                fail(f"{eid}: {item['file']} does not match its registered SHA-256")
        certificate = folder / entry["certificate"]["file"]
        inputs = [folder / i["file"] for i in entry["inputs"]]
        old = ["--old-columns", folder / entry["old_columns"]["file"]] if entry.get("old_columns") else []
        if native:
            code, reply, text = run([native, "check", certificate, *inputs, *old])
        elif python_linear:
            code, reply, text = run([sys.executable, "-I", python_linear, certificate, *inputs, *old])
        else:
            continue
        if code or not reply.get("checked"):
            fail(f"{eid}: certificate rejected: {text}")
        registered = entry["certificate"].get("sha256_of_certificate_json")
        if registered and reply.get("certificate_sha256") != registered:
            fail(f"{eid}: the checker read a different certificate than the one registered")
        replay = reply.get("replay", {})
        for key, value in entry["expect"].items():
            if replay.get(key) != value:
                fail(f"{eid}: replay gives {key}={replay.get(key)}, the registry states {value}")
        rechecked += 1
        if entry.get("factorizations"):
            if not python_poly:
                if require_recheck:
                    fail("verification/check_polynomial.py not found")
                continue
            code, reply, text = run([sys.executable, "-I", python_poly, folder / entry["factorizations"]["file"]])
            if code or reply.get("status") != "checked" or reply.get("replies") != entry["factorizations"]["polynomials"]:
                fail(f"{eid}: factorizations rejected: {text}")
            rechecked += 1
    linear_name = "encabulator-linear" if native else ("check_linear.py" if python_linear else None)
    if not linear_name:
        if require_recheck:
            fail("nothing was rechecked")
        print(f"evidence digests ok: {len(ids)} entries; not rechecked (no checker found)")
        return
    print(f"evidence ok: {len(ids)} entries, {rechecked} certificates rechecked "
          f"({linear_name}{', check_polynomial.py' if python_poly else ''})")


def main():
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    parser.add_argument("--engine", type=Path, default=ROOT.parent / "Riemann-Encabulator-2")
    parser.add_argument("--evidence", type=Path, default=ROOT / "roadmap/evidence")
    parser.add_argument("--require-recheck", action="store_true")
    parser.add_argument("--python-only", action="store_true", help="use the standard-library checkers")
    options = parser.parse_args()
    audit(options.evidence.resolve(), options.engine.resolve(), options.require_recheck,
          use_native=not options.python_only)


if __name__ == "__main__":
    main()
