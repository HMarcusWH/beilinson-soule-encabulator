#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
(cd campaign21 && sha256sum --quiet -c SHA256SUMS)
for name in census seeds prefix short recheck21 seven six variation; do
    echo "campaign21/$name.py"
    python3 -B "campaign21/$name.py"
done
if [ "${EXTENDED:-0}" = 1 ]; then
    sh campaign20/check.sh
fi
