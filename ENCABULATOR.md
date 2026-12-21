# How to run the next five campaigns

[Overview](README.md) · [Mathematical argument](campaign22/PLAN.md) · [Pilot and follow-up](campaign22/README.md) · [Earlier work](CAMPAIGNS.md)

**Goal.** Convert finite searches into a proof that works for an unbounded number of symbols. The next deliverable is an exact identity for a generic split quadratic, with explicit treatment of the exceptional parameter values. It is the first place to try producing a reusable rule instead of a list of examples.

## Run now

These commands start at the repository root. Full replay needs Python 3.12, SymPy 1.14.0 and python-flint 0.9.0. After installation, the replay works offline. Run Python with assertions enabled.

~~~sh
python3 -m venv .venv
.venv/bin/python -m pip install sympy==1.14.0 mpmath==1.3.0 python-flint==0.9.0
.venv/bin/python -B verify.py --enumerate
~~~

| Check | What a pass establishes |
|---|---|
| `python3 -B verify.py --archive` | Standard library only. The files listed by the Campaign 4–22 manifests match their recorded hashes. |
| `python3 -B verify.py` | With SymPy, additionally reconstruct the two critical column lists, verify both certificates, replay the minimum-support search and check integer parity. |
| `python3 -B verify.py --enumerate` | With FLINT, also enumerate six alphabets and replay the 115 recorded native requests of the original pilot. |
| `python3 -IB tests/audit_claims.py` | Audit the historical claim graph. Read the unverified citation warnings even on a passing run. Later campaign notes have separate scope statements. |

[verify.py](verify.py) leaves research data untouched. To rerun earlier computations use the [campaign index](CAMPAIGNS.md#reproduction). The root [run_all.sh](run_all.sh) is the original generator for Campaigns 1–3 and can rewrite their outputs.

## Regenerate the pilot

For new native evidence, use a disposable checkout of this repository, Linux x86-64, Python 3.12 and the [pinned RE2 setup](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/a451445f641d75728bd57e2e3af860cc90af2eb2/companions/mcp/README.md). If the pinned installation already exists, start at the `ENC` assignment. These commands create an isolated dependency directory and replace the two JSON archives in the disposable checkout.

~~~sh
set -eu
git clone https://github.com/HMarcusWH/Riemann-Encabulator-2 ../Riemann-Encabulator-2
(
  cd ../Riemann-Encabulator-2
  git checkout --detach a451445f641d75728bd57e2e3af860cc90af2eb2
  python3 -I companions/mcp/install.py --full
)
ENC="$(cd ../Riemann-Encabulator-2/.mcp-local && pwd)"
PY="$ENC/venv/bin/python"
deps=$(mktemp -d)
trap 'rm -rf "$deps"' EXIT
"$PY" -m pip install --target "$deps" sympy==1.14.0 mpmath==1.3.0 python-flint==0.9.0
export PYTHONPATH="$deps"
"$PY" -B campaign22/pilot/pilot.py . --generate
"$PY" -B campaign22/search.py --generate
"$PY" -B verify.py --enumerate
git diff --exit-code -- campaign22/pilot/evidence.json campaign22/search.json
~~~

If regeneration changes a file, inspect the first changed inputs, pivot order, versions and lifted equations before accepting new evidence. Deterministic output is a regression test. Different valid witnesses can exist.

## Use each tool for a specific question

The [RE2 core](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/a451445f641d75728bd57e2e3af860cc90af2eb2/companions/mcp/CORE.md), [arithmetic profiles](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/a451445f641d75728bd57e2e3af860cc90af2eb2/companions/mcp/PROFILES.md) and [discovery companion](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2/companions/discovery) have different contracts. The first three rows below are in the pilot or the follow-up. Later rows describe proposed runs.

| Question | Tool | Acceptance check |
|---|---|---|
| Is the target in this column span? | `core_linear`, `core_rank_check` | Return either coefficients or a separating row. Multiply back against the original matrix with every exterior row present. |
| Which integral combinations cancel the new symbols? | `lattice_smith` | Check both changes of basis and inverses. Restore every omitted equation. |
| Does the proposed generator span the integer kernel on the selected block? | `lattice_homology` | Verify both Smith forms and the zero composite. Check free rank and torsion independently. |
| Which signs or congruences survive? | `lattice_hermite`, `lattice_module` | Replay transforms and all residue constraints on the uncompressed input. Return integer witnesses. |
| Which substitutions or repeated roots fail early? | `multivariate_polynomial`, `multivariate_residue`, `multivariate_roots` | Screen small parameter charts and suitable primes. Recompute final polynomial identities over the exact characteristic-zero field. |
| Does a repeated operation admit a smaller model? | `discover_quotient`, `strategy_cli.py`, `strategy_check.py` | First specify a fixed linear transition and output map. Prove the quotient intertwines that transition and reproduces all required outputs. Check a fresh family. |
| Can a candidate rule be applied unboundedly? | Exact symbolic algebra and Lean | State side conditions, prove the lifted identity and well-founded decrease, and show that the rules cover the entire required kernel. |

The native linear interface takes at most 24 rows and 24 columns. The integer matrix profile takes at most 12 of each. Use [the existing engine](campaign6/engine.py) for exact rational reduction and recovery. Independent rational row selection preserves the kernel of homogeneous integer equations when the original rows are checked again. It need not preserve an integral image. Preserve unimodular maps for integral quotient claims.

## Search protocol

1. **Freeze the question.** Record the coefficient field, ordering, parameter domain, input symbols, tensor convention and bounds. Separate known positives, discovery examples and unseen tests. Compute the kernel before looking for useful identities.
2. **Solve the restricted problem.** Work modulo declared base symbols. Save a basis, relation instances, pivots and a dual witness for each missed direction. Both the tensor and relation matrices must use exactly the same ordered symbols.
3. **Use a failure to choose candidates.** Inspect the support of the dual witness. Try sign changes, reciprocals, cross-ratios and factors of $1-uv$. For a desired argument $U=1+(a-1)b$, recover $b=(U-1)/(a-1)$ and solve the cyclic conditions on the remaining parameter. Reject all undefined arguments.
4. **Cancel new rows first.** For relation matrix $C$ split into old and exterior rows, form $H$ spanning $\ker C_E$. Solve with $C_SH$, or compare its image against the old span. A candidate hitting the dual individually can be useless once new rows must cancel. Preserve literal coefficient vectors.
5. **Minimize and explain.** Start with independent supports. Remove a column when the same pairing survives. For small supports prove minimality by exhausting every smaller possibility. Use the resulting parameter pattern to propose a symbolic substitution.
6. **Replay and attack the rule.** Reconstruct the full unreduced equations using another representation. Change one sign, delete one exterior contribution, collide two marked points and introduce a nontrivial rational factor. Distinguish invalid inputs from valid identities with repeated fibres.
7. **Promote only a proved operation.** Record all remaining denominators, exceptional strata, algebraic extensions, new factors and the value of the proposed decreasing measure before and after each operation. File any unresolved instance with the exact finite search domain.

Cache only exact repeated requests, keyed by operation, ordered inputs and backend revision. Retain the matrix reductions separately. Report the dimension of the unresolved quotient, the smallest surviving example and the number of usable rules. An overflow, timeout or empty search result has no mathematical verdict.

## Execution queue

| Campaign | Input and output | When to change course |
|---|---|---|
| **22 · Audit the test** | The [pilot](campaign22/pilot/README.md) and [sign search](campaign22/README.md) are available. Next implement a second divisor encoder including infinity with degree weights. Check the full and relative kernels for constants 2 and 3, repeated roots and irreducible primes. | If the two kernels differ after base projection, isolate a single vector. Resolve the discrepancy before using the smaller matrix. |
| **23 · Produce a reusable identity** | Over $\mathbb Q(a,b)(t)$ use the marked points $0,\infty,1,a,b,ab$. Compute the unique degree-one expansion first. Seek a formal derivation for $f=(1-a)(1-b)t/((t-a)(t-b))$. Test branch collisions separately. | If the generic rule needs a new one-fibre that fails to split, combine several moves before recursion or hand that case to 24. |
| **24 · Descend over the original field** | Start with one irreducible quadratic, two overlapping quadratics and a cubic. Lift products of residue representatives by Euclidean division. Fit the resulting five-term witnesses simultaneously, allowing six-boundaries. | A proof must decrease map height or a proved alternative on the whole combination. Passing to a splitting field alone leaves descent open. |
| **25 · Try to break it** | Keep the 105 six-field incidence patterns, containment cases and one to five active fields as an independent line of research. Test the new rules on held-out families with large multiplicities. | A comparison of groups does not automatically give a chain converter. Keep the two lines separate until one is constructed. |
| **26 · Return to triangles** | Prove top-degree generation for every height and every rational base, then apply the comparison sequence. Recover $w=z-du$ and check both equations on the original chains. | If even one uniformity, specialization or field dependency remains, identify it in the report and leave the theorem open. |

**Review priority.** The most valuable immediate review is the mixed-tensor argument in [§3 of the plan](campaign22/PLAN.md#3-a-proposed-exact-matrix-test). The most valuable computation is a symbolic quadratic derivation. A longer list of rank calculations cannot replace either one.
