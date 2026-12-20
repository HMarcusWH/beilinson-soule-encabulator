# Campaign 7 plan

The goal is a finite correction for every closed rational triangle combination over a characteristic-zero field that dies in affine coinvariants and changes sign under inversion. Use the notation of [Campaign 6](../campaign6/Support.md). Focus on the support remaining after [pruning](../campaign6/Pruning.md). For a reciprocal pair represented by u, measure the degree over the field of the *other* pairs.

1. **Baseline.** Replay Campaign 6 from a clean export. Check the head, parent, claims, checksums and Lean dependencies before merging.
2. **Local transformations.** Treat a rationally expressed label and a genuinely quadratic extension separately. Test deletion, change by a six-point boundary and descent under conjugation as distinct statements. Keep the known quadratic failure of literal deletion as a control.
3. **Classification.** Start with three reciprocal pairs, including the fixed labels and both anchors. Factor affine comparison polynomials, track coincidences on intersections, and use inversion and permutation symmetries only when they preserve the hypotheses. Seek sufficient conditions applying to whole families. Count unexamined cases separately.
4. **Exact solutions.** Use RE2 on the resulting systems. Verify the kernel on all rows, projective orbit signs and ordinary boundary on the original labels. For a surviving projected image seek explicit six-point fillings, enlarging the support when necessary. A failure at finite support is relative to that support.
5. **Audit and release.** Independently recompute, mutate certificates and replay in a clean tree. Distinguish finite checks from general arguments and identify any remaining gap. Publish on a research branch.
