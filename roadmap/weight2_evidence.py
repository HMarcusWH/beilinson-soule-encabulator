"""Add the rung-W2 and rung-W3 certificates to roadmap/evidence/registry.json.

Only entries whose id starts with "w2-" or "w3-" are written or replaced; every other entry is kept as it is, so
this does not need the full installation that roadmap/evidence.py needs. tests/audit_evidence.py replays
the result like any other entry.

    ENCABULATOR_LINEAR=... .venv/bin/python -B roadmap/weight2_evidence.py [--deg2-only]

The w2-* list entries come from roadmap/weight2.py. The w2-deg2-* entries come from roadmap/w2deg2.py:
exhaustive checks of Theorem W2_2 over F_p. The w3-* entries come from roadmap/w3deg2.py: the family E
of roadmap/W3.md closes weight 3 at t-degree <= 2 over F_3 and F_5, and at t-degree <= 3 over F_3 the level-2
symbols close with all 22-term instances among them.
With --deg2-only the list entries are kept as they are and only the w2-deg2-* and w3-* entries (the
finite-field certificates of roadmap/W2.md and roadmap/W3.md) are rebuilt.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "evidence"

DEG2 = [("w2-deg2-F3", 3), ("w2-deg2-F5", 5)]
# weight 3 (roadmap/W3.md): family E at t-degree <= 2, and all instances at t-degree <= 3, level 2
W3DEG2 = [("w3-deg2-F3", 3, ["--family", "E"]), ("w3-deg2-F5", 5, ["--family", "E"]),
          ("w3-deg3-F3-level2", 3, ["--maxdeg", "3", "--level", "2"])]
CASES = [("w2-pilot-wide4", ["wide4"]), ("w2-control-d5", ["arm", "0", "5"]),
         ("w2-elliptic-d5", ["arm", "1", "5"]), ("w2-adapted-d5", ["arm", "2", "5"])]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cite(folder, name, **extra):
    return {"file": f"{folder.name}/{name}", "sha256": digest(folder / name), **extra}


def replay(folder):
    engine = __import__("os").environ["ENCABULATOR_LINEAR"]
    old = (folder / "old.json").is_file()
    done = subprocess.run([str(x) for x in [engine, "check", folder / "gap.json", folder / "J.json", folder / "S.json",
                           *(["--old-columns", folder / "old.json"] if old else [])]],
                          capture_output=True, text=True, check=True)
    return json.loads(done.stdout.strip().splitlines()[-1]), old


def deg2_entries():
    added = []
    for case, p in DEG2:
        folder = OUT / case
        command = ["roadmap/w2deg2.py", "field", str(p), "--certify", f"roadmap/evidence/{case}"]
        done = subprocess.run([sys.executable, "-B", *command], cwd=ROOT, check=True, capture_output=True, text=True)
        line = json.loads(done.stdout.strip().splitlines()[-1])
        reply, _ = replay(folder)
        assert reply["checked"] and reply["replay"]["gap"] == line["gap_bound"] == 0
        J = json.loads((folder / "J.json").read_text())
        S = json.loads((folder / "S.json").read_text())
        fam = line["families"]
        added.append({
            "id": case,
            "statement": (f"Theorem W2_2 over F_{p}: on all {line['symbols']} two-term orbits of symbols of t-degree <= 2 "
                          f"(rank J2 = {line['rank_J2']}, kernel {line['kernel']}), the five-term families F0-F3 of "
                          f"roadmap/W2.md ({', '.join(str(fam[k]['distinct_columns']) for k in ('F0', 'F1', 'F2', 'F3'))} "
                          f"distinct columns) and the {line['constants']} constant symbols span the kernel: "
                          "dim ker J2 - rank S = 0."),
            "scope": (f"every symbol of t-degree <= 2 over F_{p}; an exhaustive check of the claim the proof makes, "
                      "for one field"),
            "source": "roadmap/w2deg2.py",
            "command": " ".join(["python", "-B", *command]),
            "certificate": cite(folder, "gap.json", kind="gap", sha256_of_certificate_json=reply["certificate_sha256"]),
            "inputs": [cite(folder, "J.json", rows=J["rows"], columns=J["columns"]),
                       cite(folder, "S.json", rows=S["rows"], columns=S["columns"])],
            "expect": {"gap": 0},
        })
        print(case, {"gap": 0}, flush=True)
    for case, p, extra in W3DEG2:
        folder = OUT / case
        command = ["roadmap/w3deg2.py", "field", str(p), *extra, "--certify", f"roadmap/evidence/{case}"]
        done = subprocess.run([sys.executable, "-B", *command], cwd=ROOT, check=True, capture_output=True, text=True)
        line = json.loads(done.stdout.strip().splitlines()[-1])
        reply, _ = replay(folder)
        assert reply["checked"] and reply["replay"]["gap"] == line["gap_bound"] == 0
        J = json.loads((folder / "J.json").read_text())
        S = json.loads((folder / "S.json").read_text())
        if "--family" in extra:
            statement = (f"Weight 3 at t-degree <= 2 over F_{p}: on all {line['symbols']} inversion classes of "
                         f"nonconstant symbols of t-degree <= 2 (rank J = {line['rank_J']}, kernel {line['kernel']}), "
                         f"the three-term relations and the 22-term family E(a, u, w; g) of roadmap/W3.md "
                         f"({line['instances_22']} instances, {line['distinct_columns']} distinct columns in all) "
                         "span ker J modulo constants: dim ker J - rank S = 0.")
            scope = (f"every symbol of t-degree <= 2 over F_{p}; exhaustive for one field. Over a finite field the "
                     "statement is true by KRS Thm 10.9; the content is that one bounded family suffices")
        else:
            statement = (f"Weight 3 at t-degree <= 3, level 2, over F_{p}: on all {line['symbols']} inversion classes "
                         f"of nonconstant symbols f of t-degree <= 3 such that f and 1 - f have no prime of degree "
                         f"above 2 (rank J = {line['rank_J']}, kernel {line['kernel']}), the three-term relations "
                         f"and all 22-term instances whose arguments are such symbols ({line['instances_22']} "
                         f"instances, {line['distinct_columns']} distinct columns in all) span ker J modulo "
                         "constants: dim ker J - rank S = 0.")
            scope = (f"every level-2 symbol of t-degree <= 3 over F_{p}; exhaustive for one field. The finite-field "
                     "shape of the degree reduction Gen_2 of roadmap/W3.md; true by KRS Thm 10.9, and the content "
                     "is that no symbol of higher degree or with a cubic prime is needed")
        added.append({
            "id": case,
            "statement": statement,
            "scope": scope,
            "source": "roadmap/w3deg2.py",
            "command": " ".join(["python", "-B", *command]),
            "certificate": cite(folder, "gap.json", kind="gap", sha256_of_certificate_json=reply["certificate_sha256"]),
            "inputs": [cite(folder, "J.json", rows=J["rows"], columns=J["columns"]),
                       cite(folder, "S.json", rows=S["rows"], columns=S["columns"])],
            "expect": {"gap": 0},
        })
        print(case, {"gap": 0}, flush=True)
    return added


def main():
    registry_path = OUT / "registry.json"
    registry = json.loads(registry_path.read_text())
    deg2_only = "--deg2-only" in sys.argv
    if deg2_only:
        kept = [e for e in registry["entries"] if not e["id"].startswith(("w2-deg2-", "w3-"))]
    else:
        kept = [e for e in registry["entries"] if not e["id"].startswith(("w2-", "w3-"))]
    added = deg2_entries()
    for case, args in ([] if deg2_only else CASES):
        folder = OUT / case
        command = ["roadmap/weight2.py", *args, "--certify", f"roadmap/evidence/{case}"]
        done = subprocess.run([sys.executable, "-B", *command], cwd=ROOT, check=True, capture_output=True, text=True)
        line = json.loads(done.stdout.strip().splitlines()[-1])
        certificate = json.loads((folder / "gap.json").read_text())
        J = json.loads((folder / "J.json").read_text())
        S = json.loads((folder / "S.json").read_text())
        old = (folder / "old.json").is_file()
        replay = subprocess.run([str(x) for x in [__import__("os").environ["ENCABULATOR_LINEAR"], "check",
                                 folder / "gap.json", folder / "J.json", folder / "S.json",
                                 *(["--old-columns", folder / "old.json"] if old else [])]],
                                capture_output=True, text=True, check=True)
        reply = json.loads(replay.stdout.strip().splitlines()[-1])
        assert reply["checked"] and reply["replay"]["gap"] == line["gap"]
        expect = {k: reply["replay"][k] for k in (("gap", "inherited", "new") if old else ("gap",))}
        record = {
            "id": case,
            "statement": (f"Rung W2 (weight two), list {line['label']}: {line['symbols']} two-term orbits of symbols, "
                          f"rank J2 = {line['rank_J2']}, and with S the {line['five_term']} distinct five-term columns and "
                          f"the {line['base']} x-free symbols, dim ker J2 - rank S = {expect['gap']}"
                          + (f" ({expect['inherited']} inherited, {expect['new']} new)." if old else ".")),
            "scope": (f"the {line['symbols']} symbols of roadmap/weight2.py for this list; a finite calibration of a "
                      "statement known to be true (Suslin), not a proof of it"),
            "source": "roadmap/weight2.py",
            "command": " ".join(["python", "-B", *command]),
            "certificate": cite(folder, "gap.json", kind="gap", sha256_of_certificate_json=reply["certificate_sha256"]),
            "inputs": [cite(folder, "J.json", rows=J["rows"], columns=J["columns"]),
                       cite(folder, "S.json", rows=S["rows"], columns=S["columns"])],
            "expect": expect,
        }
        if old:
            record["old_columns"] = cite(folder, "old.json")
        added.append(record)
        print(case, expect, flush=True)
    registry["entries"] = kept + added
    registry_path.write_text(json.dumps(registry, indent=1, ensure_ascii=False) + "\n")
    print(f"registry: {len(kept)} kept, {len(added)} w2 and w3 entries")


if __name__ == "__main__":
    main()
