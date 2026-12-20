# Universal correction pilot

The accompanying Beilinson-Soule-Closure-Plan.md gives the proposed reduction, evidence and next experiments. This directory is a reproducible research supplement. It does not modify the Git checkout. Run all commands from the root of [the Campaign 9 repository at fdf3891](https://github.com/HMarcusWH/beilinson-soule-encabulator/tree/fdf38913733f62feeec5fd4c7fadad07792c43ba). Point P at the extracted pilot directory.

## Replay

Use Linux with POSIX fork, GNU sha256sum, Python 3.12, python-flint 0.9.0 and SymPy 1.14.0. Enable assertions. No network, fresh solver, or live GitHub access is required once these and the checkout are present.

~~~sh
P=/absolute/path/to/BS-Closure-Pilot
JOBS=6 sh "$P/replay.sh"
~~~

The script checks file hashes and runs the following stages.

- identities.py checks signed rational functions symbolically. This includes the auxiliary-variable subdivision formula and a deliberately corrupted instance. The valuation argument is in the plan.
- lifts.py derives tails.json.gz from all 7,599 input vectors in campaign9/witnesses.json.gz. The list records chart, curve, basis column, number of nonzero lifted boundary entries, number of star edges, and the final signed principal-unit list. A unit is encoded by polynomial numerator, polynomial denominator and coefficient. Inversion is assigned a sign.
- wedge.py recomputes exterior products from rational constants and monic factors, checks zero on the full matrices and checks 367 cached rank inputs for the 512 surviving cases. rank.json.gz contains the corresponding RE2 evidence.
- edges.py, more.py, sunit.py and allfaces.py generate finite lists. Their outputs are narrow.json.gz, wide.json.gz, extra.json.gz, sunit.json.gz and face.json.gz. Each later list uses the order of the unsolved cases from the preceding pass. A row gives status (0 or 1 for solved, 2 for a miss), column count, and nonzero solutions indexed by the two oriented unit choices. Expanded lists can include the unit pool in a fourth field. The unit order places each listed representative immediately before its inverse. Unused units and candidate counts are discovery metadata. Full regeneration below is needed to reproduce the discovery history.
- verify.py checks all 456 surviving positive solutions by forming the actual five-point words, checking collisions modulo the curve polynomial and recomputing alternating deletion with all rational rows. It replays proof.json.gz on compressed systems, tests the effect of deleting the first coefficient, and checks misses.json. The latter is sorted by number of symbols, chart, curve, column.
- negative.py reconstructs the final ratio candidate matrix after pruning columns forced to vanish by a row outside the target. It checks all 56 left witnesses against the last stored unit pools. The entries in negative.json.gz give chart, curve, column, pool size, retained column count, rank, independent row indices and coefficients of a functional evaluating to one on the target. This statement concerns only those last lists.
- transport.py checks an alternative solution on each of the 56. In transport.json.gz a record gives chart, curve, column, maximum number of substituted labels, surviving column count and a solution. Each solution term is a left word, right word, matching permutation of the right word and coefficient. Subtract the permuted right word from the left. An odd self-match is allowed. The checker verifies two cross ratios modulo the curve equation and the full four-face identity upstairs. transport-rank.json.gz records the reduced systems. No prior six-chain is supplied to the solver.
- compare.py independently tests the one-label substitution list against the lifted boundary on all 512 nonzero tails. compare.json.gz records success as 1, failure on this list as 0. The calculation uses the existing signed projective partition and exact rational elimination. The per-certificate tests for transport.py cover its 56 primary cases.

The results certify finite linear statements about the specified inputs. No claim is made that the lists exhaust arbitrary supports, that all five-point solutions have already been expanded into pure principal-unit moves, or that a universal theorem has been established. The adapters reuse Campaign 9 normalization and earlier verified linear algebra. A proof audit should also commission an implementation with independent conventions.

## Regeneration

Use a fresh copy of the supplement. This overwrites its generated evidence. Use the actual installed [RE2 at a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2) for the three marked generation steps. Its Python environment must also see the two packages above. The shell variable ENC should refer to its .mcp-local directory.

~~~sh
set -eu
export JOBS=6
python3 -B "$P/identities.py"
python3 -B "$P/lifts.py" --generate
"$ENC/venv/bin/python" -B "$P/wedge.py" --generate
python3 -B "$P/edges.py"
python3 -B "$P/edges.py" --expand
python3 -B "$P/more.py"
python3 -B "$P/sunit.py"
python3 -B "$P/allfaces.py"
"$ENC/venv/bin/python" -B "$P/verify.py" --generate
python3 -B "$P/negative.py" --generate
"$ENC/venv/bin/python" -B "$P/transport.py" --generate
python3 -B "$P/compare.py" --generate
~~~

Compare decompressed JSON when gzip versions differ. The supplied SHA256SUMS covers this distribution. Do not refresh it merely to suppress a mismatch. Native calls are cached separately by script. The direct witness checker runs on every successful native case during generation. Offline replay uses exact matrix operations on the saved results. The stronger generation claim in the report counts calls during successful fresh generation only.
