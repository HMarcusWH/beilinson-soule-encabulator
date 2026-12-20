#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
for old in ../campaign6 ../campaign7 ../campaign8; do
    (cd "$old" && sha256sum --quiet -c SHA256SUMS)
done
python3 -B examples.py
python3 -B obstruction.py
python3 -B private.py
python3 -B audit.py
python3 -B census.py
python3 -B spaces.py
python3 -B replay.py
python3 -B extract.py
python3 -B direct.py
python3 -B defects.py
python3 -B single.py
