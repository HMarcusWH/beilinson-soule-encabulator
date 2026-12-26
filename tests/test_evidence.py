"""Mutation tests for tests/audit_evidence.py. Run: python3 -I tests/test_evidence.py [ENGINE_CHECKOUT]

CI separately runs audit_evidence.py on the full registry. Here the positive control and each
mutation use the same two fixtures, so we never repeat the full audit just to test the harness.
The audit runs with the standard-library checkers of the Riemann-Encabulator-2 checkout (default
../Riemann-Encabulator-2), so no executable is needed. Without the default checkout the tests are skipped;
a checkout named on the command line must exist.
"""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Remove -O/-OO and unset PYTHONOPTIMIZE.")

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "roadmap/evidence"
ENGINE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT.parent / "Riemann-Encabulator-2"
CASE = "pilot-wide4"                      # gap 1: the certificate carries a functional
OLD_CASE = "elliptic-d5"                  # the split certificate uses old columns


def audit(folder):
    done = subprocess.run([sys.executable, "-I", str(ROOT / "tests/audit_evidence.py"), "--evidence", str(folder),
                           "--engine", str(ENGINE), "--require-recheck", "--python-only"],
                          capture_output=True, text=True)
    return done.returncode, (done.stdout + done.stderr).strip()


class Copy:
    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name) / "evidence"
        self.registry = json.loads((EVIDENCE / "registry.json").read_text())
        fixtures = (CASE, OLD_CASE)
        entries = [e for e in self.registry["entries"] if e["id"] in fixtures]
        assert sorted(e["id"] for e in entries) == sorted(fixtures)
        self.registry["entries"] = entries
        for case in fixtures:
            shutil.copytree(EVIDENCE / case, self.folder / case)
        self.save()
        return self

    def __exit__(self, *exc):
        self.tmp.cleanup()

    def entry(self, eid=CASE):
        return next(e for e in self.registry["entries"] if e["id"] == eid)

    def rewrite(self, relative, change, register=True):
        """Change a JSON file in the copy; with register, also record its new digest in the registry."""
        path = self.folder / relative
        data = json.loads(path.read_text())
        change(data)
        path.write_text(json.dumps(data, separators=(",", ":")) + "\n")
        if register:
            for e in self.registry["entries"]:
                for item in [e["certificate"], *e["inputs"], e.get("old_columns"), e.get("factorizations")]:
                    if item and item["file"] == relative:
                        item["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
                        item.pop("sha256_of_certificate_json", None)
            self.save()

    def save(self):
        (self.folder / "registry.json").write_text(json.dumps(self.registry, indent=1) + "\n")


def expect_failure(folder, reason):
    code, text = audit(folder)
    assert code != 0 and reason in text, f"expected failure with {reason!r}, got {code}: {text}"


def bump(value):
    return str(int(value) + 1) if value.lstrip("-").isdigit() else value + "0"


def test_unchanged_evidence_passes():
    with Copy() as c:
        code, text = audit(c.folder)
        assert code == 0 and text.startswith("evidence ok: 2 entries, 4 certificates rechecked"), text


def test_unknown_registry_is_rejected():
    with Copy() as c:
        c.registry["format"] = "unknown"
        c.save()
        expect_failure(c.folder, "unknown registry format")


def test_changed_certificate_fails_on_its_digest():
    with Copy() as c:
        c.rewrite(f"{CASE}/gap.json", lambda d: d["certificate"]["J"]["kernel"]["vectors"][0][0].__setitem__(1, "2"),
                  register=False)
        expect_failure(c.folder, "does not match its registered SHA-256")


def test_changed_kernel_vector_is_rejected_by_the_checker():
    with Copy() as c:
        c.rewrite(f"{CASE}/gap.json", lambda d: d["certificate"]["J"]["kernel"]["vectors"][0][0].__setitem__(1, "2"))
        expect_failure(c.folder, "certificate rejected")


def test_changed_functional_is_rejected_by_the_checker():
    def change(d):
        entry = d["certificate"]["total"]["functionals"][0][0]
        entry[1] = bump(entry[1])
    with Copy() as c:
        c.rewrite(f"{CASE}/gap.json", change)
        expect_failure(c.folder, "certificate rejected")


def test_smaller_claimed_gap_is_rejected():
    with Copy() as c:
        c.rewrite(f"{CASE}/gap.json", lambda d: d["certificate"].__setitem__("gap", 0))
        expect_failure(c.folder, "certificate rejected")


def test_changed_input_matrix_is_rejected():
    def change(d):
        d["entries"][0][2] = bump(d["entries"][0][2])
    with Copy() as c:
        c.rewrite(f"{CASE}/J.json", change)
        expect_failure(c.folder, "certificate rejected")


def test_registry_must_state_the_replayed_value():
    with Copy() as c:
        c.entry()["expect"]["gap"] = 0
        c.save()
        expect_failure(c.folder, "the registry states 0")


def test_changed_factorization_is_rejected():
    def change(d):
        reply = next(r for r in d["replies"] if len(r["factors"]) > 1)
        reply["factors"][0]["factor"] = reply["factors"][0]["factor"] + " + 1"
    with Copy() as c:
        c.rewrite(f"{CASE}/factorizations.json", change)
        expect_failure(c.folder, "factorizations rejected")


def test_changed_old_columns_are_rejected():
    case = OLD_CASE
    with Copy() as c:
        path = c.folder / case / "old.json"
        columns = json.loads(path.read_text())
        path.write_text(json.dumps(columns[:-1], separators=(",", ":")) + "\n")
        c.entry(case)["old_columns"]["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        c.save()
        expect_failure(c.folder, f"{case}:")


if __name__ == "__main__":
    if not (ENGINE / "verification/check_linear.py").is_file():
        if len(sys.argv) > 1:
            sys.exit(f"no Riemann-Encabulator-2 checkout at {ENGINE}")
        print(f"skipped: no Riemann-Encabulator-2 checkout at {ENGINE}")
        sys.exit(0)
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
