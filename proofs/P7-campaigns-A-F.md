# P7 — Campaigns A–F (continuation mission §8)

Notation as in P6: α ∈ Hom(M₁(E), Q(q)[p]), q ≥ 2, p ≤ 0, E a curve of genus ≥ 1 over K.

## Campaign A — correspondence algebra: closed, no new relation

1. *Endomorphisms.* End(M₁(E)) = End(E)⊗Q (I-END) acts on the α-group by precomposition. Every
   element acts invertibly on the cyclic submodule it generates, or by 0. Proposition SA applies
   (P6 §1): no detection.
2. *Correspondences to other curves.* Hom(M₁(C′), M₁(E)) = Hom(J(C′), J(E))⊗Q. Composing α with them
   gives elements of Hom(M₁(C′), Q(q)[p]). These are BS-range atoms of other curves, so OB-1 again.
   Composing in the other direction lands in the α-group of E.
3. *Pairings with motivic homology.* For β ∈ Hom(Q(a)[b], M₁(E)), the composite
   α∘β ∈ Hom(Q(a)[b], Q(q)[p]) = H^{p−b}(K, Q(q−a)). By duality, M₁(E)^∨ = M₁(E)(−1)[−2], these are
   the pairings π_*(α ∪ γ) of Lemma R (P5), and they vanish identically (X6).
4. *Tensor powers.* See Campaign B.

Conclusion: the correspondence algebra maps the α-group into (i) itself, (ii) the α-groups of other
curves, or (iii) base groups where X6 shows the pairing is 0. None of these is a relation with a
nonzero α-coefficient into a known group. Status: PROVED, relative to the registry of
`adapters/typed_ops.py`.

## Campaign B — tensor compatibility / Kimura

- Proposition K (P6 §2): for even p, α⊗α = 0. This is PROVED modulo I-KUN.
- Mordell–Weil control: β⊗β = 0 for nonzero β. So nilpotence never implies vanishing, and the rule
  "do not infer α = 0 from nilpotence" is respected.
- Odd p is OPEN (OB-9).
- A variant was also examined: Sym^n M₁(E) = 0 for n ≥ 3 makes α^{⊗3} factor through Sym³ or Λ³
  pieces. Λ³ M₁(E) is Kimura-dual to Sym³ of a 2-dimensional even object, which is nonzero. No
  vanishing follows, so this route was dropped.

## Campaign C — descent and transfer

For a finite Galois L/K with group G, res: H(E_K) → H(E_L)^G is an isomorphism with Q coefficients,
because cor∘res = [L:K] and res∘cor = Σ_g g; word sums W7 and W8 check this in the model. So BS for
E/K is equivalent to BS for E_L/L, restricted to G-invariants. Descent is an isomorphism and gives no
new relation; in the model, family Q3 satisfies SA.

**Countermodel C-B1 (level B).**
- Assign to every finite extension L/K the space V_L = Q·α_L.
- Set res = identity, cor = multiplication by [L′:L], G acting trivially, ψ^k = k^q, [n] = n,
  CK projectors (1, 0, 0), and realizations, specializations and base pairings equal to 0.
- Set α⊗α = 0 (formally, for p even).

This satisfies every axiom in the registry: the transfer formulas, the projection formula for
[n]_*[n]^*, the projector identities, Adams multiplicativity and Lemma R. It is only a compatible
system of vector spaces, not a cohomology theory. It shows that these axioms *as a list* do not imply
α = 0.

## Campaign D — localization and coniveau

Let 𝓔 be a regular proper model of E over O_K; it exists for curves by Lipman.

**Proposition D1 (the integral model is invisible).** Restriction H^0(𝓔, Q(2)) → H^0(E, Q(2)) is an
isomorphism. The same holds for the h¹-parts.

*Proof (modulo I-LOC: Levine's localization sequence for higher Chow groups of schemes of finite
type over a Dedekind ring).* Remove one closed fibre Z, a curve over a finite field (possibly
reducible and singular). The localization sequence reads

  CH¹(Z, 4)_Q → CH²(𝓔, 4)_Q → CH²(𝓔∖Z, 4)_Q → CH¹(Z, 3)_Q.

Here CH¹(Z, n) = CH₀(Z, n), the zero-cycles on a 1-dimensional scheme. Localization on Z, with S its
finite singular set, gives CH₀(S, n) → CH₀(Z, n) → CH^1(Z∖S, n). For n ≥ 1, CH₀(S,n) = CH⁰(S,n) = 0.
For n ≥ 2, CH¹(Z∖S, n) = H^{2−n}(Z∖S, Q(1)) = 0 by the weight-one computation for smooth schemes.
So both outer terms vanish for n = 4 and n = 3, and the middle map is an isomorphism. Passing to the
limit over finitely many fibres gives the claim. ∎

**Proposition D2.** H^0(E, Q(2)) → H^0(K(E), Q(2)) is injective. This is the same argument along
closed points of E, with residue fields k(x) finite over K: CH¹(x, n) = 0 for n ≥ 2.

**Consequence (exclusion X8).** Localization in either the arithmetic or the geometric direction
gives isomorphisms or injections *between BS-range groups*. The relations it produces, α = α_𝓔 and
α ↦ α_{K(E)}, have nonzero α-coefficient but link α only to equally unknown coordinates. The
exclusion loop (rounds 4 and 5 of the table) confirms this. Those rounds make α "visible", because a
row involves it, but not forced, and the ambiguity dimension stays at 3. The specialization maps
sp_v: H^0(𝓔) → H^0(E_v) = 0 are not part of the localization sequence. Whether ∩_v ker sp_v = 0 is
the OPEN link H2 (OB-8).

Comparison with Q(t) (P0 control). There, localization *plus homotopy invariance* yields the
relation α = π^*β with β ∈ H^0(Q, Q(2)) = 0, and that forces α. The genus-≥1 analogue of homotopy
invariance is exactly what fails, because M(E) ≠ M(pt) ⊕ Tate.

## Campaign E — higher Chow cycles at chain level

There is no chain-level proof of BS even for K = Q. Borel's theorem uses the homology of arithmetic
groups, and Beilinson's comparison goes through K-theory. The workspace checks only the cubical face
combinatorics: ∂ = Σ (−1)^i (∂_i^0 − ∂_i^∞) satisfies ∂² = 0 for cubes up to dimension 5
(`campaign2/campaign2-report.json`, key `campaignE_cubical_d2_zero`, and the regression test).

A cycle-level attack on CH²(E, 4)_Q would need a moving lemma or a dimension count over the cubical
complex z²(E, •), together with a mechanism that kills cycles of E × □⁴ which are not boundaries.
None is known, and nothing here substitutes for it. Status: OPEN; no claim is made.

## Campaign F — comparative controls (all run through the engine)

| Control | Mechanism that forces vanishing | Encabulator verdict | Present for OB-1? |
|---|---|---|---|
| Q(t), weight 2 (P0) | localization + A¹-invariance give the relation α = π^*β, with β = 0 by Borel | forced, word [] | no (D: genus ≥ 1 breaks A¹-invariance) |
| Weight 1 | H^p(X, Q(1)) = 0 for p ≤ 0 (O^*, Pic): a structural identification | trivial | no (weight 2) |
| Genus 0 | M₁(P¹) = 0 | trivial (dimension 0) | no |
| Finite fields (Prop F) | weight separation: Frobenius acts by r^q, and P(r^q) ≠ 0 | forced in every mode and policy | no (X7) |
| Known nonzero group, MW E(K)⊗Q | none: the engine keeps β = 1 consistent while forcing β⊗β = 0 | consistent, forced β⊗β = 0 | n/a (shows nilpotence ≠ vanishing) |
| Earlier countermodels (Lean fakeModel, S1b direction) | none | ambiguous, escape e_α | n/a |

In each positive control, α is forced by a *relation* with nonzero α-coefficient that comes from a
proved theorem. Corollary SA-2 (as corrected in Campaign 3, see P6 §1) together with SA\* says this is the only
mechanism for *detection*; operators alone can additionally produce trivial or transferred control,
neither of which reads α. For OB-1 every candidate
relation is either circular (H1), open (H2) or unavailable (H3/X7).

## Countermodel levels (§10)

| Level | Meaning in this workspace | Instances | Status |
|---|---|---|---|
| A | a finite linear model consistent with all encoded rows in which α ≠ 0 | S0 and S1b escape vectors; loop fixed point (ambiguity dimension 3) | MODEL_ONLY |
| B | a compatible system satisfying a stated list of functorial axioms | C-B1 (Campaign C) | MODEL_ONLY |
| C | a genuine cohomology theory, or a realization-compatible fake motivic theory, violating BS | none constructed | — |
| D | an actual counterexample to BS | none; not expected (BS is believed true) | — |

No countermodel is promoted from one level to the next.
