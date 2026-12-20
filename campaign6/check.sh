#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
python3 -B cubic.py
python3 -B research.py
python3 -B examples.py
python3 -B elliptic.py
python3 -B independent.py
python3 -B witnesses.py
sh check-lean.sh
