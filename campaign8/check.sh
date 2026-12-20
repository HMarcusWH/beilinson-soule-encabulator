#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
(cd ../campaign6 && sha256sum --quiet -c SHA256SUMS)
(cd ../campaign7 && sha256sum --quiet -c SHA256SUMS)
python3 -B verify.py
python3 -B atlas.py
python3 -B audit_atlas.py
python3 -B scan.py
python3 -B audit_scan.py
python3 -B solve.py
python3 -B audit_spans.py
python3 -B anchors.py
