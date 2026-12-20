#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
for i in 10 11 12 13; do
    (cd "campaign$i" && sha256sum --quiet -c SHA256SUMS)
done
sh campaign10/pilot/replay.sh
for p in campaign10/check_moves campaign10/frontier campaign11/extend campaign11/descent \
         campaign12/ten campaign12/smith campaign12/blind campaign12/orbits campaign12/alltri campaign12/direct_tri \
         campaign13/quadratic campaign13/grid; do
    echo "$p"
    python3 -B "$p.py"
done
lean -DwarningAsError=true campaign13/Descent.lean
