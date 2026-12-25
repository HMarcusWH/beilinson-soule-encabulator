"""Quick checks of the December 2026 plan's scripts (roadmap/PLAN.md). Run: .venv/bin/python -B tests/test_plan.py

Needs SymPy and python-flint, as pinned in .github/workflows/research.yml. Covers rung W2 at t-degree <= 2
(roadmap/W2.md), the proof of (L) for Z and the models of W3.md section 7, and the quick rows of
roadmap/evidence/w3-tables.json (roadmap/W3.md), which are recomputed and compared field by field.
The long rows are recomputed by roadmap/w3tables.py without --quick; the finite-field certificates
are checked by tests/audit_evidence.py.
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def script(name, *args):
    out = subprocess.run([sys.executable, "-B", str(ROOT / "roadmap" / name), *args], capture_output=True,
                         text=True, check=True, cwd=ROOT).stdout
    return out


def test_w2_degree_two_over_F3():
    res = json.loads(script("w2deg2.py", "field", "3").splitlines()[-1])
    assert res["gap_bound"] == 0 and res["gap_without"] == {"F0": 0, "F1": 3, "F2": 0, "F3": 9}, res


def test_w2_identities():
    lines = [json.loads(x) for x in script("w2deg2_identities.py").splitlines() if x.startswith("{")]
    assert lines and all(x["ok"] for x in lines), [x for x in lines if not x["ok"]]


def test_w3_family_E():
    assert "OK: 22 arguments of degree <= 2" in script("w3family.py")


def test_w3_local_closure_over_Z():
    out = script("w3z.py", "check", "30")
    assert out.strip().endswith("ok") and "lemma 4" in out, out
    out = script("w3z.py", "window", "7")
    assert "every basis vector reduced" in out, out


def test_w3_edge_and_invariant_models():
    rows = [json.loads(x) for x in script("w3ring.py", "3", "4", "6", "2,2").splitlines()]
    got = {r["group"]: (r["dim_K"], r["gap"], r["rank_Lambda_Delta"]) for r in rows}
    assert got == {"Z/3": (1, 1, 1), "Z/4": (5, 0, 5), "Z/6": (26, 0, 26), "Z/2 x Z/2": (6, 0, 6)}, got


def test_w3_tables_quick_rows():
    out = script("w3tables.py", "--check")
    assert out.strip().endswith("w3 tables ok"), out


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
