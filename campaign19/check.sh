#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
for i in 10 11 12 13 14 15 16 17 18 19; do
    (cd "campaign$i" && sha256sum --quiet -c SHA256SUMS)
done
for name in 16/pilot 16/edges 17/six 17/parity 18/glue 18/external 19/return_check 14/verify 14/paths; do
    echo "campaign$name.py"
    python3 -B "campaign$name.py"
done
sh campaign19/lean.sh
if [ "${EXTENDED:-0}" = 1 ]; then
    sh campaign15/check.sh
    python3 -B campaign16/unfiltered.py
    python3 -B campaign17/parity.py --reverse
    python3 -B campaign18/glue.py --exact
fi
