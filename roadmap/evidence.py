"""Generate roadmap/evidence: certified gaps for the Campaign 22 pilot sets and the non-split arms.

Generation only; tests/audit_evidence.py replays what this writes. Needs SymPy, python-flint, an
encabulator-linear executable and a full Riemann-Encabulator-2 installation (for polynomial_factor):

    .venv/bin/python -B roadmap/evidence.py [--only ID ...]

For each case this runs roadmap/build.py with --certify --factorizations into roadmap/evidence/ID/
and records in roadmap/evidence/registry.json the statement, its scope, the command and the SHA-256 of
every cited file. Compare a regenerated registry with the committed one before replacing it.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "evidence"

PILOT = {"base": 2, "wide2": 2, "wide3": 3, "cyclic": 4, "wide4": 4, "extended": 4}
ARMS = [("control-d4", 0, 4, False), ("control-d5", 0, 5, False), ("elliptic-d4", 1, 4, False),
        ("elliptic-d5", 1, 5, False), ("encoder2-control-d3", 0, 3, True), ("encoder2-secant-d3", 3, 3, True)]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cite(folder, name, **extra):
    path = folder / name
    return {"file": f"{folder.name}/{name}", "sha256": digest(path), **extra}


def build(case, args):
    folder = OUT / case
    command = ["roadmap/build.py", *args, "--out", f"roadmap/evidence/{case}", "--certify", "--factorizations"]
    subprocess.run([sys.executable, "-B", *command], cwd=ROOT, check=True)
    manifest = json.loads((folder / "manifest.json").read_text())
    return folder, manifest, " ".join(["python", "-B", *command])


def entry(case, args, statement, scope, expect_keys):
    folder, manifest, command = build(case, args)
    certified = manifest["certified"]
    record = {
        "id": case, "statement": statement(manifest), "scope": scope(manifest),
        "source": "campaign22/pilot/pilot.py" if manifest["family"] == "pilot" else
                  "roadmap/nonsplit.py" + (" with roadmap/encoder2.py" if manifest.get("encoder") == 2 else ""),
        "command": command,
        "certificate": cite(folder, "gap.json", kind="gap", sha256_of_certificate_json=certified["certificate_sha256"]),
        "inputs": [cite(folder, "J.json", rows=manifest["files"]["J"]["rows"], columns=manifest["files"]["J"]["columns"]),
                   cite(folder, "S.json", rows=manifest["files"]["S"]["rows"], columns=manifest["files"]["S"]["columns"])],
        "expect": {k: certified[k] for k in expect_keys},
        "factorizations": cite(folder, "factorizations.json",
                               polynomials=manifest["files"]["factorizations"]["polynomials"]),
        "manifest": cite(folder, "manifest.json"),
    }
    if "old_columns" in manifest["files"]:
        record["old_columns"] = cite(folder, "old.json")
    return record


def main():
    only = set(sys.argv[sys.argv.index("--only") + 1:]) if "--only" in sys.argv else None
    registry_path = OUT / "registry.json"
    old = {e["id"]: e for e in json.loads(registry_path.read_text())["entries"]} if registry_path.is_file() else {}
    entries = []
    for label, depth in PILOT.items():
        case = f"pilot-{label}"
        if only and case not in only:
            entries.append(old[case])
            continue
        entries.append(entry(
            case, ["pilot", label],
            lambda m: (f"Campaign 22 pilot set {m['label']} (degree {m['degree']}, letters {', '.join(m['letters'])}): "
                       f"with J the coproduct rows involving {m['variable']} and S the relation columns and the "
                       f"{m['variable']}-free symbols, dim ker J - rank S = {m['certified']['gap']}."),
            lambda m: f"the {m['built']['symbols']} symbols of pilot.py for this set; no claim about other symbols",
            ["gap"]))
    for case, arm, depth, second in ARMS:
        if only and case not in only:
            entries.append(old[case])
            continue
        entries.append(entry(
            case, ["arm", str(arm), str(depth)] + (["--encoder2"] if second else []),
            lambda m: (f"Non-split pilot, arm {m['arm']}, degree {m['degree']}, encoder {m['encoder']}: "
                       f"gap {m['certified']['gap']}, of which {m['certified']['inherited']} inherited from the "
                       f"symbols that do not touch p = {m['prime']} and {m['certified']['new']} new."),
            lambda m: (f"the {m['built']['symbols']} symbols of the degree-{m['degree']} list; says nothing "
                       f"about K4^(2) of the function field"),
            ["gap", "inherited", "new"]))
    # Other producers register W2, W3 and local edge certificates in the same file.
    owned = {entry["id"] for entry in entries}
    entries.extend(entry for key, entry in old.items() if key not in owned)
    registry = {"format": "beilinson-soule/evidence-v1",
                "about": "Certified gaps of the roadmap. Replay with tests/audit_evidence.py.",
                "engine": {"repository": "HMarcusWH/Riemann-Encabulator-2",
                           "checkers": ["encabulator-linear check", "verification/check_linear.py",
                                        "verification/check_polynomial.py"]},
                "entries": entries}
    registry_path.write_text(json.dumps(registry, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {len(entries)} entries to {registry_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
