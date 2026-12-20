#!/usr/bin/env bash
# Reproduce every computational artifact in this workspace.
set -euo pipefail
cd "$(dirname "$0")"
LEAN="${LEAN:-$(command -v lean || echo ../Riemann-Encabulator-2/.mcp-local/lean/lean-4.35.0-linux/bin/lean)}"
for m in unconditional assume-h1-delta1 assume-h1-all; do
  python3 -I adapters/devissage.py "$m" > "experiments/devissage-$m.json"
done
python3 -I adapters/coniveau.py > experiments/coniveau-support.json
python3 -I tests/test_workspace.py
"$LEAN" lean/BSSkeleton.lean
"$LEAN" lean/BSCountermodel.lean
python3 -I tests/test_campaign2.py
python3 -I tests/audit_claims.py
# Campaign 2 engine runs (needs the sibling Riemann-Encabulator-2 checkout; skipped otherwise)
ENC="${ENCABULATOR_DISCOVERY:-../Riemann-Encabulator-2/companions/discovery}"
if [ -f "$ENC/discover.py" ]; then
  python3 -B adapters/campaign2.py --enc "$ENC" > campaign2/run.log
  python3 -I tests/test_campaign2.py
else
  echo "campaign2: Encabulator not found at $ENC; persisted records checked only"
fi
