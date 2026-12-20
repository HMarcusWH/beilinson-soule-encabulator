# Campaign 6 plan

## Target and decision rule

Fix an arbitrary characteristic-zero field F. Use rational, finite, alternating chains on the projective line, with repeated labels zero. For every closed triangle chain c that vanishes in affine coinvariants and changes sign under inversion, seek a finite sum w of projective five-point differences with d w = (h₀ − h∞)c. Points added in a correction must lie in F. A finite-support rank defect alone cannot disprove the assertion. Success requires an identity, termination theorem, or independent vanishing theorem valid for all inputs. A counterexample needs an obstruction surviving all enlargements.

## Work packages

1. **Baseline.** Fetch both heads, check the exact Campaign 5 diff, proof hypotheses, earlier tests, clean archive, hashes, Lean and CI availability. Fast-forward only after passing. Preserve the tested head.
2. **Direct encoding.** Eliminate the two anchor points from the triangle variables. Prove what ambiguity remains and reconstruct full triangles. Compare dimensions to direct equations on the original chain space. Include fixed points of inversion, repeated labels and odd stabilizers.
3. **Exact discovery.** Generate full kernels on inversion-stable supports. Run RE2 on independent equations. Compare triangles projecting to zero with those needing six-point boundaries. For every accepted correction verify the original conditions, projective orbit membership and ordinary boundary. Preserve failures and look for additional points before drawing conclusions.
4. **Uniform identities.** Search for linear combinations of natural operators built from triangle faces and Möbius transformations. Require symbolic checks over arbitrary fields. Test specializations with coincident transformed labels. Record obstructions with the exact operator family they exclude.
5. **Independent comparison.** Compute the obstruction via the rational projective configuration resolution. Compare with group homology, algebraic K-theory and literature. Check whether a known vanishing theorem applies or the desired conclusion would itself imply the outstanding conjecture. Pursue field-independent restrictions on a minimal counterexample.
6. **Adversarial replay and release.** Recalculate ranks and orbit signs independently, mutate evidence, check source conventions, run the full replay in a clean tree, and separate proved statements from conditional results and bounded experiments. Keep the new work on a separate research branch.
