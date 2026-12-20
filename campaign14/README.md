# Campaign 14 · Distinct, unramified endpoints

**The universal correction problem remains open.** The new argument for review proves finite existence for all sums with at most four nonalgebraic projected five-classes under the earlier rational-field result. It also covers several families of unbounded length. The explicit correction procedure uses at most three moving points per output word, all linear fractional. It still needs a finite six-chain filling of the associated cycle.

| Read | Result and inputs |
|---|---|
| [Plan](PLAN.md) | Starting question, tests and success conditions |
| [Motion](Motion.md) | Direct chain construction, including independent scales and a repeated point over 1. Given a filling with $M$ terms for $N$ normalized inputs, at most $34N+240M$ words suffice. The reverse implication uses the earlier endpoint comparison. |
| [Four](Four.md) | Exhaustive argument for up to four nonalgebraic words. Uses exact computation and vanishing over rational fields over number fields. No bound on the number of algebraic terms. |
| [Descent §§1–2](Descent.md) | Gluing across rational subfields. A cycle with at most three words lacking an algebraic face bounds regardless of length. Uses the earlier field result and rational Bloch-group inputs. |
| [Descent §3](Descent.md#3-averaging-over-a-finite-galois-group) | A projector for common finite Galois covers, under naturality and transfer as specified in Campaign 13. |

A smallest surviving circuit would require at least **five nonalgebraic five-classes**, including at least **four without any algebraic deleted face**. These counts refer to signed projective classes, not reciprocal pairs or algebraic constraints. We have no proof that every larger circuit splits using the indicated fields, or that introducing auxiliary labels always terminates. The conjecture and the claim registry are unchanged.

## Finite evidence

The three sets are those from [Campaign 13](../campaign13/grid.py). The search reads their labels only, constructs the full signed matrix anew, and tries additional integers in order $2,-2,3,-3,\ldots$ skipping labels already present. Failed solves retain exact left witnesses for the tested finite matrices.

| Initial labels besides $\infty,0,1,-1$ | Five-classes | Kernel dimension | Original six-boundary rank | Extra label used | Output words |
|---|---:|---:|---:|---:|---:|
| $3,5,-4$ | 18 | 6 | 5 | $2$ | 1,133 |
| $2,3,6,16$ | 49 | 20 | 19 | $-2$ | 7,388 |
| $2,-2,3,7,8$ | 65 | 36 | 35 | $4$ | 26,547 |

All 62 basis identities are checked on actual rational functions in [verify.py](verify.py). All 35,068 emitted terms are individually bad at both endpoints. These rational examples already have abstract existence. They test the constructive bound and all signs. [paths.py](paths.py) checks another 240 presentation changes with 6,720 terms. The four-word proof uses 1,689 polynomial cases and 196,384 nonzero candidate projections. Its 18 hits occur on three curves rational over $\mathbb Q(\sqrt{-3})$.

The [RE2 backend](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2) ran 493 distinct core_linear requests and 493 corresponding core_rank_check calls. The breakdown by script is 215 systems in search, 252 in audit and 26 in trace. Identical payloads within a run use the cache. [Engine](../campaign6/engine.py) uses exact elimination to fit the 24-column interface. All lifted solutions and separating functionals are checked on the unreduced systems. The native tools certify linear algebra. The polynomial case generation, factorization, mathematical coverage, group algebra arguments and external field inputs require their own checks. [Incidence.lean](Incidence.lean) checks only the listed arithmetic implications.

## Replay

From the checkout root on Linux, use Python 3.12 with python-flint 0.9.0, SymPy 1.14.0, GNU coreutils and Lean 4.35.0. Assertions must be enabled. The normal replay needs no network or installed Encabulator.

~~~sh
python3 -IB tests/audit_claims.py
python3 -IB tests/test_workspace.py
JOBS=6 sh campaign14/check.sh
~~~

This checks manifests for Campaigns 10–14, rebuilds every search, verifies all archived native certificates, checks the direct boundaries with four negative controls, repeats the polynomial classification and group algebra tests, and runs Lean. Older full computational replays have their own entry points, including [campaign13/check.sh](../campaign13/check.sh).

For fresh backend calls in a disposable checkout, use the RE2 interpreter with the indicated Python dependencies visible. The following commands overwrite the local gzip evidence in that checkout.

~~~sh
"$ENC/venv/bin/python" -B campaign14/search.py --generate
JOBS=6 "$ENC/venv/bin/python" -B campaign14/audit.py --generate
"$ENC/venv/bin/python" -B campaign14/trace.py --generate
~~~

Here ENC points to the installed RE2 .mcp-local directory. The four gzip files are plain JSON. Native records are keyed by request digest. The search also saves the finite rank tables and dual vectors in native.json.gz. In words.json.gz each grid carries targets $(s,r,n)$ and output coefficients with five homogeneous labels each, encoded as $(a,b,c,d)$ for $(a+bz:c+dz)$. Curves are keyed by family and defining polynomial in curves.json.gz, with completion indices in the order of [third.py](third.py). The last archive trace.json.gz contains only native records.
