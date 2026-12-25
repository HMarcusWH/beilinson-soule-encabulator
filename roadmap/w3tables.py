"""Recompute every table of roadmap/W3.md and write them to roadmap/evidence/w3-tables.json.

Each row is the JSON line printed by one command of w3deg2.py, w3local.py or w3torus.py, stored with
that command.  The finite-field certificates are separate: they are the registry entries w3-deg2-F3,
w3-deg2-F5 (section 1) and w3-deg3-F3-level2 (section 6.3), built by weight2_evidence.py.

    .venv/bin/python -B roadmap/w3tables.py            # all rows, about an hour and a half
    .venv/bin/python -B roadmap/w3tables.py --quick    # the rows that take under a minute
    .venv/bin/python -B roadmap/w3tables.py --check    # recompute the quick rows and compare with the file
    .venv/bin/python -B roadmap/w3tables.py --missing  # only the rows not yet in the file
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
OUT = HERE / "evidence" / "w3-tables.json"

# (section of W3.md, script, arguments, quick?)
ROWS = [
    ("1", "w3deg2.py", "field 3", True),
    ("1", "w3deg2.py", "field 3 --family E", True),
    ("1", "w3deg2.py", "field 5 --family E", False),
    ("1", "w3deg2.py", "field 5", False),
    ("1", "w3deg2.py", "field 5 --family E --constant 2", False),
    ("1", "w3deg2.py", "field 5 --family E --constant 3", False),
    ("1", "w3deg2.py", "field 5 --family E --constant 4", False),
    ("3", "w3deg2.py", "stepA 3", True),
    ("3", "w3deg2.py", "stepA 5", False),
    ("4", "w3local.py", "cyclic 4", True),
    ("4", "w3local.py", "cyclic 6", True),
    ("4", "w3local.py", "cyclic 8", True),
    ("4", "w3local.py", "cyclic 10", False),
    ("4", "w3local.py", "cyclic 12", False),
    ("4", "w3local.py", "group 2,2 0", True),
    ("4", "w3local.py", "group 2,4 0", True),
    ("4", "w3local.py", "group 3,3 0", True),
    ("4", "w3local.py", "window 4 6", True),
    ("4", "w3local.py", "window 6 8", False),
    ("4", "w3local.py", "window 8 12", False),
    ("4", "w3local.py", "window 10 14", False),
    ("4", "w3local.py", "group 0,2 2 4", False),
    ("4", "w3local.py", "group 0,0 1 2", True),
    ("6.1", "w3torus.py", "cyclic 4", True),
    ("6.1", "w3torus.py", "cyclic 6", True),
    ("6.1", "w3torus.py", "cyclic 8", False),
    ("6.1", "w3torus.py", "group 0 2 4", True),
    ("6.2", "w3torus.py", "split 4", True),
    ("6.2", "w3torus.py", "split 6", True),
    ("6.2", "w3torus.py", "split 8", True),
    ("6.2", "w3torus.py", "split 0 2 4", True),
    ("6.2", "w3torus.py", "split 0 3 6", False),
    ("6.2", "w3torus.py", "split 0 4 8", False),
    ("6.2", "w3torus.py", "split 0 3 9", False),
    ("6.2", "w3torus.py", "split 2,0 1 3", True),
    ("6.2", "w3torus.py", "split 2,0 1 4", False),
    ("6.2", "w3torus.py", "split 2,0 2 5", False),
    ("6.2", "w3torus.py", "split 0,0 1 2", False),
    ("6.2", "w3torus.py", "splitcentre 4 0 0", True),
    ("6.2", "w3torus.py", "splitcentre 6 0 0", True),
    ("6.2", "w3torus.py", "splitcentre 8 0 0", False),
    ("6.2", "w3torus.py", "splitcentre 0 2 4", True),
    ("6.2", "w3deg2.py", "split 3", True),
    ("6.2", "w3deg2.py", "split 5", True),
    ("6.2", "w3deg2.py", "split 7", False),
    ("6.3", "w3deg2.py", "field 3 --maxdeg 3 --level 2", False),
    ("6.3", "w3deg2.py", "field 3 --maxdeg 3", False),
    ("6.3", "w3deg2.py", "field 3 --maxdeg 3 --aux 4", False),
]

DROP = {"seconds"}      # timing fields are not compared


def run(script, args):
    t0 = time.time()
    out = subprocess.run([sys.executable, "-B", str(HERE / script), *args.split()], capture_output=True,
                         text=True, check=True, cwd=HERE.parent).stdout
    line = [x for x in out.splitlines() if x.startswith("{")][-1]
    return json.loads(line), round(time.time() - t0)


def key(section, script, args):
    return f"{script} {args}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--missing", action="store_true")
    a = ap.parse_args()
    stored = json.loads(OUT.read_text()) if OUT.exists() else {"rows": {}}
    rows = [r for r in ROWS if r[3] or not (a.quick or a.check)]
    if a.missing:
        rows = [r for r in ROWS if key(*r[:3]) not in stored["rows"]]
    bad = 0
    for section, script, args, _ in rows:
        k = key(section, script, args)
        res, secs = run(script, args)
        print(f"[{secs:5d}s] {k}: {json.dumps(res)}", flush=True)
        if a.check:
            old = {x: v for x, v in stored["rows"].get(k, {}).get("result", {}).items() if x not in DROP}
            new = {x: v for x, v in res.items() if x not in DROP}
            if old != new:
                print(f"MISMATCH {k}: stored {old}", flush=True)
                bad += 1
        else:
            stored = json.loads(OUT.read_text()) if OUT.exists() else stored     # another run may have written
            stored["rows"][k] = {"section": section, "command": f".venv/bin/python -B roadmap/{script} {args}",
                                 "result": res, "seconds": secs}
            OUT.write_text(json.dumps(stored, indent=1, sort_keys=True) + "\n")
    if a.check:
        print("w3 tables ok" if not bad else f"{bad} mismatches")
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
