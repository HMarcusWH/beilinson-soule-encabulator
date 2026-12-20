#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
for i in 10 11 12 13 14; do
    (cd "campaign$i" && sha256sum --quiet -c SHA256SUMS)
done
for name in search verify paths audit trace; do
    echo "campaign14/$name.py"
    python3 -B "campaign14/$name.py"
done
lean -DwarningAsError=true campaign14/Incidence.lean
