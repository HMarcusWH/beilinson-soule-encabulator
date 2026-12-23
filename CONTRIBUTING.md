# Reviewing the research

[Campaign index](CAMPAIGNS.md) · [Current problem](campaign22/PLAN.md) · [Reproduction](ENCABULATOR.md)

A useful review can be a single missing hypothesis, a smaller failing example or an independently checked identity.

## Mathematical corrections

Identify the commit, section and precise step. Give the coefficient field and relevant hypotheses. If a statement fails only at a repeated root, a zero denominator or a particular specialization, include those parameters. Explain which later conclusions use the step.

The current review priorities are:
- the reduction to (G3) and its Lean-checked Step 2 ([main document §24](final-report.md#24-roadmap-and-phase-2--the-first-open-prime-branch-claudedetermined-bardeen-nrol2a));
- σ-descent ([§25](final-report.md#25-the-rank-free-test-and-σ-descent));
- the persistent anti-invariant vectors at $y^3-y$ ([§27](final-report.md#27-curve-specific-anti-invariant-lists), [next steps](roadmap/README.md#phase-2--the-first-open-prime-milestone-m1));
- the mixed-tensor argument in [Campaign 22](campaign22/PLAN.md#3-a-proposed-exact-matrix-test);
- the [comparison with projective homology](campaign6/Comparison.md). Source corrections should include a theorem number, version and the hypotheses needed here.

## Computational evidence

Include the smallest input you can reproduce, the exact command, dependency versions and expected and actual output. For a proposed identity, give the ordered symbol list, relation parameters and rational coefficients. Include every auxiliary row and show how it cancels.

For a failed search, specify the alphabet, degree cutoff, permitted relation family and any pruning. A row annihilating the searched columns is a witness about that search. A counterexample to the universal statement would need an argument covering all permitted relations.

## Changes to the repository

- Run `python3 -B verify.py` and the relevant [campaign checks](CAMPAIGNS.md#reproduction). Run `python3 -B verify.py --enumerate` for changes to the pilot, and `sh roadmap/check.sh` for changes to the roadmap tools.
- Store every certified gap you report as an evidence file, following the [roadmap conventions](roadmap/README.md#conventions-for-new-runs).
- Keep generation separate from replay. Compare regenerated evidence with the original and explain intentional changes before updating a manifest.
- Distinguish finite calculations, formal proofs, imported results and open hypotheses. State the scope of any minimum or completeness claim.
- Keep earlier evidence available when a correction changes its interpretation. Link to the correcting argument and identify the affected cases.
