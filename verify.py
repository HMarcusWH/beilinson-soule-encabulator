"""Read-only checks for the research archive, the Campaign 22 pilot and the roadmap evidence."""
import argparse
import hashlib
import importlib.util
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def check_manifest(directory):
    entries = (directory / "SHA256SUMS").read_text().splitlines()
    if not entries:
        raise ValueError(f"Empty manifest in {directory}")
    for line in entries:
        expected, name = line.split("  ", 1)
        path = (directory / name).resolve()
        if not path.is_relative_to(directory):
            raise ValueError(f"Unexpected path {name} in {directory}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Checksum mismatch: {path.relative_to(ROOT)}")
    return len(entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--archive", action="store_true", help="manifests only, standard library")
    modes.add_argument("--enumerate", action="store_true", help="also regenerate all six symbol lists")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Assertions must be enabled")
    manifests = [ROOT / f"campaign{n}" for n in range(4, 23)]
    manifests.append(ROOT / "campaign22/pilot")
    manifests.append(ROOT / "roadmap/evidence")
    total = sum(check_manifest(d) for d in manifests)
    print(f"PASS. {total} manifest entries matched in Campaigns 4–22 and the roadmap evidence.", flush=True)
    if args.archive:
        return

    packages = {"sympy": "sympy==1.14.0"}
    if args.enumerate:
        packages["flint"] = "python-flint==0.9.0"
    for module, requirement in packages.items():
        if importlib.util.find_spec(module) is None:
            parser.error(f"Install {requirement} in this environment or use --archive")

    def run(script, *extra):
        subprocess.run([sys.executable, "-B", script, *extra], cwd=ROOT, check=True)

    run("campaign22/pilot/check_lift.py")
    run("campaign22/search.py")
    if args.enumerate:
        run("campaign22/pilot/pilot.py", str(ROOT))
        # Exact replay of the smallest anti-invariant certificates (all of them: sh roadmap/check.sh)
        run("roadmap/evidence.py", "check", "roadmap/evidence/generic_u4r2_torsion_completion.json.gz",
            "roadmap/evidence/generic_u4r2_line.json.gz")
    print("Finite checks passed. Universal correction remains open.")


if __name__ == "__main__":
    main()
