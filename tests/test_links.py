"""Every relative Markdown link in the repository resolves. Run: python3 -IB tests/test_links.py

For each tracked .md file, every link target that is not a URL must exist. A #anchor into a Markdown
file must match one of its headings, slugged as GitHub does: lower case; characters other than
letters, digits, spaces, hyphens and underscores removed; spaces become hyphens; repeated headings
get -1, -2, ... appended.
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6} (.*)$")


def slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors(path, cache={}):
    if path not in cache:
        seen, out = {}, set()
        for line in path.read_text().splitlines():
            m = HEADING.match(line)
            if m:
                s = slug(m.group(1))
                n = seen.get(s, 0)
                seen[s] = n + 1
                out.add(s if n == 0 else f"{s}-{n}")
        cache[path] = out
    return cache[path]


def broken_links():
    files = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True,
                           check=True).stdout.split()
    bad = []
    for name in files:
        src = ROOT / name
        for target in LINK.findall(src.read_text()):
            if re.match(r"[a-z]+:", target):
                continue
            path, _, anchor = target.partition("#")
            dest = (src.parent / path).resolve() if path else src
            if not dest.exists():
                bad.append(f"{name}: missing {target}")
            elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
                bad.append(f"{name}: no heading for {target}")
    return files, bad


def test_relative_links_resolve():
    files, bad = broken_links()
    assert len(files) > 50, files
    assert not bad, "\n".join(bad)


if __name__ == "__main__":
    test_relative_links_resolve()
    print("ok test_relative_links_resolve")
