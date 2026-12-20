# Campaigns 16–19 · Finite correction in weight two

**Universal correction remains open.** In characteristic zero with rational coefficients the new computer-assisted argument for review covers **at most five exceptional five-classes**, with arbitrarily many other words. A class is exceptional when none of its four-point faces has algebraic cross-ratio. Count signed classes after collection. This improves the four-exception result of Campaign 15 and retains its comparison and transfer assumptions. It gives no universal bound on exceptional support.

| Campaign | Result | Boundary of the claim |
|---|---|---|
| [16](../campaign16/Reduction.md) | Remove nonexceptional words, using directed edges grouped by embedded rational fields. Reconstruct closed lifts. | The inverse on homology uses field vanishing and the four-row quotient injection. |
| [17](../campaign17/FiveExceptions.md) | Classify a possible five-exception failure by its active fields. The one-group search excludes it and the several-group calculation produces a smaller dependence. | Conditional on Campaigns 14–15 and the stated geometric and external field inputs. |
| [18](../campaign18/Gluing.md) | Express all compatibility conditions using one odd function on multiplicative classes. Reduce to labels involved in comparisons of degree at most two per label. Verify finite systems and strict cuts. | A proof of simultaneous consistency or a complete descent step is still missing. |
| 19 | Check the chain arithmetic in Lean, return finite deletion calculations to unreduced matrices, verify triangle and split-quadratic controls. | These checks supply no geometric existence theorem for arbitrary support. |

## Full return checks

[return_check.py](return_check.py) restores five-words with algebraic faces, including the ones with vanishing four-faces. For each of three ten-label sets it recomputes 120 signed orderings per five-set and checks the literal, full and reduced matrices against one another, transporting the two independently assigned edge numberings. It exhibits a basis of actual six-deletions whose reduced images span the reduced kernel, and checks their full signed boundaries. The full five-spaces have dimensions 252, 213 and 232. Their reduced spaces have dimensions 246, 204 and 221, with kernel dimensions 126, 111 and 120. An arbitrary closed lift may still differ from the selected lifted cycle by a closed chain in the discarded subspace. The [kernel argument](../campaign16/Reduction.md#2-why-it-computes-the-desired-quotient) handles this difference.

For triangle controls the code uses ten labels consisting of the two anchors, the two fixed points and three reciprocal pairs. It checks $dc=0$, affine triviality, inversion anti-invariance, $z=h_\infty h_0c$, $w=z-du$, $\pi w=0$ and $dw=(h_0-h_\infty)c$ on the entire tested space of canonical extensions. On five selections over $y^2=x^3-x$ there are 8, 3, 3, 3 and 5 directions and the projected double cone is already zero. The curve $x^2y-xy^2-xy+1=0$ gives twelve directions with three independent nonzero projected images. The code solves those, reconstructs the other columns and rejects removal of a needed term and reversal of a coefficient. These are explicit finite examples over the input fields.

For the split-quadratic return, [verify.py](../campaign14/verify.py) reconstructs the boundary and checks both specializations including the required collisions, on 35,068 terms with four mutations rejected. [paths.py](../campaign14/paths.py) checks 240 independent scale and ordering comparisons. The general conversion from a filling is [Motion](../campaign14/Motion.md). These are regression checks on the earlier endpoint evidence, separate from the new triangle examples.

[Bridge.lean](Bridge.lean) checks coning of a closed finite chain, recovery from a projected boundary using a kernel-filling hypothesis, the abstract equivalence under lifting and reflection, strictly decreasing binary induction for $s<\min(a,b)$, and the two return identities. It uses integral chain arithmetic after clearing denominators. It does not formalize the field comparison, transfer, geometric classifications, completeness of the searches or existence of a reducing step. The field assumptions are listed in [the input audit](../campaign16/README.md). Historical citation warnings in the workspace audit remain. No conditional result has been promoted into the unconditional registry.

## Reproduction

Use Linux with Python 3.12, python-flint 0.9.0, SymPy 1.14.0, GNU coreutils and Lean 4.35.0. Assertions must be enabled. Replay requires neither network access nor a native installation.

~~~sh
python3 -IB tests/audit_claims.py
python3 -IB tests/test_workspace.py
JOBS=8 sh campaign19/check.sh
~~~

Set EXTENDED=1 for the Campaign 15 replay including its C++17 incidence generator, the additional unfiltered five-class search, reversed Hermite input and unfiltered Campaign 18 gluing check. The checksum lists cover the local campaign folders. The scripts use the earlier repository sources at the same commit.

The archived regenerations used [Encabulator 2](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2). The native dictionaries contain 6, 125, 2,113, 167, 57 and 29 entries in the order below. That is 2,497 archived linear solves and corresponding rank checks on 2,496 distinct request digests. Repeated requests within one dictionary reuse its certificate. Separate discovery and strategy runs each processed six dual problems, each also checked by its own verifier. Large coefficient matrices in the chart test required exact row reduction after an initial native arithmetic overflow. The full polynomial matrices and kernels are checked in replay. The successful archives exclude failed development attempts.

The gzip files contain JSON. [The independent replay](../campaign6/engine.py) checks a nonzero minor, dependencies, kernel and any supplied solution or obstruction. The discovery proof records have a separate rational multiplication check in [glue.py](../campaign18/glue.py). The external-label survey uses exact FLINT ranks separately.

To regenerate evidence in a disposable copy set ENC to the installed RE2 .mcp-local directory and expose the same Python packages to its interpreter. This overwrites the evidence and requires refreshing checksums if bytes change.

~~~sh
for entry in 16/pilot 16/edges 17/six 17/parity 18/glue 19/return_check; do
    JOBS=8 "$ENC/venv/bin/python" -B "campaign$entry.py" --generate
done
python3 -B campaign18/external.py --generate
~~~

## What would finish the argument

[The missing implication](../campaign18/Gluing.md#5-the-precise-outstanding-statement) asks whether every finite reduced kernel becomes a deletion span upon adjoining some finite set of auxiliary labels. The first open support size in the present induction is six. A proof for that size alone would still leave arbitrary support. Even a full solution of this correction problem would address the characteristic-zero weight-two degree-zero case under the comparison, leaving other Beilinson–Soulé bidegrees separate.
