#!/usr/bin/env bash
# Original Campaigns 1–3 generator. This can rewrite tracked experiments.
# For a read-only replay of the current experiment see verify.py.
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
"$LEAN" lean/BSLinear.lean          # campaign 3: corrected SA-2, SA*, dual witness, contractions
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
# Campaign 3 (needs Singular >= 4.3 and python-flint for the cycle parts)
python3 -B adapters/campaign3.py sa
python3 -B adapters/relation_generator.py > campaign3/relations/run.log
if command -v Singular >/dev/null; then
  python3 -B adapters/campaign3.py weight1
  python3 -B adapters/k2_symbolic.py > /dev/null
  # long runs (~15 min each), enable with C3_LONG=1:
  if [ "${C3_LONG:-0}" = 1 ]; then
    python3 -B adapters/campaign3.py k2 > campaign3/k2.log
    python3 -B adapters/e_cycles.py E32 30 15 > campaign3/e32.log
    python3 -B adapters/e_cycles.py E37 20 10 > campaign3/e37.log
  fi
fi
python3 -I tests/test_campaign3.py
