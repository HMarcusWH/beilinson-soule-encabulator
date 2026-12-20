#!/bin/sh
set -eu
p=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
echo 'aa433b18e42cdb172ddff580e4688e218eeefc791787dd69bc881f04e34dcc57  campaign9/witnesses.json.gz' | sha256sum -c -
for k in 6 7 8 9; do
    (cd "campaign$k" && sha256sum --quiet -c SHA256SUMS)
done
if test -f "$p/SHA256SUMS"; then (cd "$p" && sha256sum --quiet -c SHA256SUMS); fi
python3 -B "$p/identities.py"
python3 -B "$p/lifts.py"
python3 -B "$p/wedge.py"
python3 -B "$p/verify.py"
python3 -B "$p/negative.py"
python3 -B "$p/transport.py"
python3 -B "$p/compare.py"
