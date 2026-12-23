#!/bin/sh
# Replay of the roadmap evidence (main research document §26-27); see roadmap/README.md §8.
#   sh roadmap/check.sh            exact lower bounds over Q for every stored certificate (about 20 minutes)
#   sh roadmap/check.sh --small    only lists of at most 6,000 symbols (a few minutes)
#   sh roadmap/check.sh --full     also recompute every modular upper bound (hours, about 8 GB of memory)
set -eu
cd "$(dirname "$0")/.."
PY="${PYTHON:-.venv/bin/python}"
[ -x "$PY" ] || PY=python3
(cd roadmap/evidence && sha256sum --quiet -c SHA256SUMS)
case "${1:-}" in
    --small) exec "$PY" -B roadmap/evidence.py check roadmap/evidence/*.json.gz --max-symbols 6000 ;;
    --full) exec "$PY" -B roadmap/evidence.py check roadmap/evidence/*.json.gz --full ;;
    *) exec "$PY" -B roadmap/evidence.py check roadmap/evidence/*.json.gz ;;
esac
