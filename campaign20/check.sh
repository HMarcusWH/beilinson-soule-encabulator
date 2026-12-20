#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
(cd campaign20 && sha256sum --quiet -c SHA256SUMS)
for name in previous curves multiple links odd last even residual recheck; do
    echo "campaign20/$name.py"
    python3 -B "campaign20/$name.py"
done
if [ "${EXTENDED:-0}" = 1 ]; then
    sh campaign19/check.sh
fi
