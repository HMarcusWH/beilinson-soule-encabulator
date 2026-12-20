#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B verify.py
python3 -B negative.py
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp configurations.py verify.py certificates.json saturation.py triangles.py "$work"
(cd "$work" && python3 -B saturation.py && python3 -B triangles.py)
cmp extensions.json "$work/extensions.json"
cmp triangles.json "$work/triangles.json"
sh check-lean.sh
sha256sum --quiet -c SHA256SUMS
