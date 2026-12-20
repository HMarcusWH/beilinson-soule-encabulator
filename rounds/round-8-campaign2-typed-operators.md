# Round 8 — Campaign 2: typed operators, quotient families, word search, controls, exclusion loop

Driver: `adapters/campaign2.py` (all engine calls persisted under `campaign2/`). Mathematics:
`proofs/P6-campaign2-obstructions.md`, `proofs/P7-campaigns-A-F.md`.

## Per-round comparison table (adaptive exclusion loop)

"α visible" means some constraint row has a nonzero α-coefficient, equivalently e_α ∉ ker R.
"α forced" means the engine certifies the value of α (the target after word ψ²∘[2]^*).
Hypothetical rounds add CIRCULAR or OPEN inputs to the fixed point. They are not admitted.

| Round | Representation | Operators | Constraint rank | Ambiguity dimension | Invariant quotient dimension | α visible? | α forced? | New mathematical input | Input status | Verification status |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | L0 (S0 model) | psi2, mul2 | 5 | 4 | 1 | no | no | realization/specialization rows | STANDARD_INPUT_UNVERIFIED | accepted / route accepted |
| 1 | +I1-borel-pairing | psi2, mul2 | 7 | 2 | 1 | no | no | Lemma R: <alpha,gamma> in H^1(K,Q(5)) and r_D injective there (S1 rows) | PROVED | accepted / route accepted |
| 2 | +I2-galois-descent | psi2, mul2, sigma | 8 | 3 | 2 | no | no | res/cor for a quadratic L/K (conjugate coordinate) | STANDARD_INPUT_VERIFIED | accepted / route accepted |
| 3 | +I3-kimura-square | psi2, mul2, sigma | 10 | 3 | 2 | no | no | Prop K: alpha(x)alpha = iota(b), b in H^{-2}(K,Q(3)) = 0 (needs I-KUN) | STANDARD_INPUT_UNVERIFIED | accepted / route accepted |
| 4 | +I4-integral-model | psi2, mul2, sigma | 11 | 3 | 2 | yes | no | Prop D1: alpha extends uniquely to the regular model (I-LOC) | STANDARD_INPUT_UNVERIFIED | accepted / route accepted |
| 5 | +I5-generic-point | psi2, mul2, sigma | 12 | 3 | 2 | yes | no | Prop D2: H^0(model,Q(2)) -> H^0(K(E),Q(2)) injective | STANDARD_INPUT_UNVERIFIED | accepted / route accepted |
| 6 | fixed point +H1-pairing-link [hypothetical] | psi2, mul2, sigma | 13 | 2 | 2 | yes | yes | <alpha,gamma> = alpha (pairing injective on alpha) | CIRCULAR (hypothetical) | accepted / route accepted |
| 7 | fixed point +H2-specialization-link [hypothetical] | psi2, mul2, sigma | 13 | 2 | 2 | yes | yes | sp_v injective on alpha (equivalent to OB-8) | OPEN (hypothetical) | accepted / route accepted |
| 8 | CONTROL F-Frob control: E/F_5, a_v=2, weight 2 | frob | 2 | 0 | 2 | yes | yes | Soule 1984 (Frobenius = qf^w); End(M1)=End(E) (x) Q | STANDARD_INPUT_UNVERIFIED | accepted |
| 9 | CONTROL Q(t) control: localization + homotopy invariance | psi2 | 3 | 0 | 1 | yes | yes | P0 (localization, A1-invariance); Borel | PROVED | accepted |

## What happened

1. **Baseline.** S0–S2b were rebuilt from `stack/` and the λ-certificates. Their SHA-256 hashes are
   identical to the originals, and every replay is accepted: local discover.py/verify.py and
   strategy_cli/strategy_check, and MCP discover_quotient/check_quotient on S2b.
2. **Diagnostics.** For every layer the run records the rank, nullspace, ambiguity space, invariant
   closures, the invisible invariant subspace and the eigenvalues on α. In S0, S1b and families
   Q0, Q2, Q3 and Q4, α spans a common invariant line, or a common invariant plane under CM/Galois,
   with invertible action. **Proposition SA** therefore proves that *no word in any alphabet of these
   operators* can force α. By Cor SA-2, forcing requires a relation with nonzero α-coefficient.
3. **Typed library.** 20 operators in families A–K and 13 typed objects; no object has an assumed
   finite dimension. Of the two-letter words, 141 are well typed and 259 ill-typed ones were
   rejected. There were 17 refusals to export matrices with unknown entries.
4. **Quotient and word search.** The search covers 11 families, with exhaustive enumeration up to
   length 6 (length 4 for 4 operators). The engine checked the characteristic words with reused
   quotient evidence, every reuse was admitted, and engine and exact computation agreed on every word.
5. **Strategy grid.** 6 modes and 5 policies were run on S0, S2b and F-Frob. Every verdict is
   identical across them, and every check is accepted. `research` refuses observables ("requires a
   research goal") but works on word sums, with knowledge replay. quotient-auto knowledge is admitted
   by every quotient policy on S0 and S2b; on F-Frob it is rejected, and that is recorded.
6. **Word sums.** W0–W9 are zero on a full basis, each with its bridge status.
7. **New mathematics.**
   - Proposition K: α⊗α = 0 for even p, modulo I-KUN. The Mordell–Weil control shows this is
     nilpotence only.
   - Proposition F: Soulé's finite-field vanishing, recast as weight separation.
   - X7: weight separation is unavailable in characteristic 0.
   - D1/D2 and X8: localization is closed on BS-range groups.
   - A-CORR: the correspondence algebra closes.
   - Level-B countermodel C-B1.
   - OB-9 (odd p) and OB-10 (the missing relation).
8. **§7.** No polynomial/tangent system is mathematically justified, so none was fabricated.

The conjecture remains unproved. The fixed point is unchanged in substance from OB-8, but it is now
characterised: a relation with nonzero α-coefficient into a group of known value is required. In
every known positive case that relation comes from weight separation (finite fields) or from
A¹-invariance (rational function fields). Neither is available for OB-1.
