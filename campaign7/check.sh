#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
(cd ../campaign6 && sha256sum --quiet -c SHA256SUMS)
python3 -B census.py
python3 -B nonlinear.py
python3 -B examples.py
python3 -B solve.py
python3 -B four.py
python3 -B audit.py
python3 -B verify.py
