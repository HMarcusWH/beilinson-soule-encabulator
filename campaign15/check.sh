#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
for i in 10 11 12 13 14 15; do
    (cd "campaign$i" && sha256sum --quiet -c SHA256SUMS)
done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -Wall -Wextra -Werror campaign15/columns.cpp -o "$tmp/columns"
"$tmp/columns" >"$tmp/rows"
python3 -B campaign15/incidence.py "$tmp/rows"
for name in signs realize anchored controls cuts grids lift cubic; do
    echo "campaign15/$name.py"
    python3 -B "campaign15/$name.py"
done
lean -DwarningAsError=true campaign15/Descent.lean
