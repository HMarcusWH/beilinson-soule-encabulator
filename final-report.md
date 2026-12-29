# Beilinson–Soulé · Main research document

[Overview](README.md) · [Campaign index](CAMPAIGNS.md) · [Latest experiment](campaign22/README.md) · [Plan for Campaigns 22–26](campaign22/PLAN.md) · [Roadmap](roadmap/README.md) · [Status paper](paper/weight-two.pdf)

This is the project's main research document. It records everything established so far, what each result depends on, and what remains open. §24 covers the roadmap, the Encabulator assessment, Phase 2 at a genus-one prime, and the Lean proof of Step 2. §25 covers the newest work, the December 2026 plan.

### Status at a glance

| Kind | Result | Where |
|---|---|---|
| Open | Rational Beilinson–Soulé, including weight 2, degree 0, characteristic 0 | §7, §24.7 |
| Machine-checked (Lean + Mathlib) | Step 2 of the Campaign 22 reduction: mixed terms cannot hide a condition | §24.4 |
| Machine-checked (core Lean) | Skeletons of Theorems A and H, a consistency model and the countermodel X4 | §3 (E5) |
| Proved, pending novelty review | Theorem A (weight 2 for purely transcendental extensions), Theorem H (reduction to h¹ of curves), exclusion principles X1–X6 | §5 |
| Proved modulo [KRS](https://arxiv.org/abs/2606.23863) | Weight-2 BS in characteristic 0 ⇔ the linear generation statement (G3) for all $n$ | §24.1 |
| Certified computation | Campaign 22 pilot; first 22-term relations at a genus-one prime, with gap 0 on every list tested | §23, §24.3 |
| Computer-aided proof, not refereed | KRS Remark 10.10 (OB-10) for residue characteristic 0 | §25.1 |
| Proof, not refereed | Formal weight-2 homotopy invariance at t-degree ≤ 2, from five-term relations only | §25.2 |
| Certified computation | Formal weight-3 homotopy invariance at t-degree ≤ 2 over $\mathbb F_3$ and $\mathbb F_5$, from one family of 22-term relations | §25.4 |
| Reduction proved; evidence, not a proof | Over Hilbertian fields of characteristic 0, weight 3 at t-degree ≤ 2 reduces to two statements about a torus model. Both hold in every case tested | §25.4 |

**Bottom line.** The conjecture is **not** proved. Success levels S1 and S2 were not reached in an
established way. The strongest defensible results are:

- an unconditional weight-2 result for a class of fields beyond those the sources read here state
  (S2-candidate, pending novelty review);
- an equivalence reducing the conjecture to h¹ of curves over finitely generated fields
  (S3-candidate);
- a set of proved exclusion principles (S4);
- a reusable dévissage engine with Lean skeletons (S6);
- an exact linear reformulation (G3) of the weight-2 case, equivalent to it given KRS, with Step 2
  of the reduction machine-checked in Lean against Mathlib, and certified evidence at the first open
  prime type (§24).

The initial obstruction is OB-1. [Campaign 21](campaign21/README.md) records the current direct approach to six exceptional classes. [Campaign 22](campaign22/README.md) tests a second route through formal trilogarithm identities.

## 1. Previously established mathematics (cited, not re-proved)

- Weights 0 and 1 for all regular schemes (Kahn p. 365; Levine p. 2051).
- Number fields, finite fields and global fields (Borel–Beilinson, Quillen, Harder; Déglise).
- K(t) with δ(K) ≤ 1 (Déglise §5.2.6).
- Reduction to finitely generated fields and to regular schemes of finite type over Z (Kahn Lemma 6),
  and to smooth projective varieties (Kahn Lemma 7).
- Bass ⇒ BS (Kahn Thm 39; only the sketch was read).
- BS ⇔ a t-structure on Tate motives (Levine 1993, via Déglise).
- Status: even the weak form is known in general only in weight 1 (Levine).

## 2. Independently reproduced results

- **P0:** BS(K(t),q) for all q, K algebraic over Q. This includes the **correction for Q(t)**: my
  first answer wrongly called it unresolved.
- **X1:** integral ⇔ rational for fields (Kahn Lemma 24, now unconditional).
- Kahn's Lemma 6 bookkeeping, through the coniveau support enumeration.

## 3. New computational evidence (encabulator and workspace adapters)

| Id | Tool | Result | Meaning |
|---|---|---|---|
| E1 | `exact_matrix` observe | forced, λ = (1,−1,1,1) | Theorem H step: the only obstruction is h¹ |
| E2 | `exact_matrix` observe | ambiguous, direction (0,1,0,1,1) | the escape route is exactly the h¹ coordinate |
| E3 | `exact_matrix` observe | ambiguous, direction (0,1,0,0) | Adams constraints cannot exclude forbidden weights |
| E4 | `exact_matrix` observe | forced, λ = (1,1,1) | Q(t) positive control |
| E5 | Lean 4.35.0 (full install) | 7 declarations; axioms only `propext`, `Quot.sound` | abstract skeletons of A and H, plus a consistency model and a countermodel |
| E6 | `devissage.py`, `coniveau.py` | frontier map; 80/80 coniveau cases pass | see below |
| E7 | Lean 4.35.0 + Mathlib v4.35.0 | `mixed_terms`, `wedgeObservation_of_tame`; axioms only `propext`, `Classical.choice`, `Quot.sound` | Step 2 of the reduction (§24.4) |
| E8 | Encabulator 2 Rust core (`roadmap/re2`) | exact certified ranks up to 515×165; modular ranks beyond, all replayed by FLINT | every rank in §24.3 |

All of these concern finite truncations or abstract models. The bridges to the real groups are the
proofs in `proofs/`. None of them is a proof about the real groups by itself.

The unconditional frontier from E6:

| Field class | Proved for weights |
|---|---|
| NF, PT1, FS1 | all |
| PT_m, FS_m (any m) | ≤ 2 |
| FG with δ ≥ 2 | ≤ 1; open from weight 2 |

## 4. Candidate original lemmas (novelty unverified)

- L1 in the form with a degree bound N (the weak/strong bookkeeping).
- H4: BS(K(t₁,t₂),3) needs only the *weak* weight-2 h¹ statement.

## 5. Proven results that may be original (subject to novelty review)

- **Theorem A / A3 / A4.** BS in weight 2 for every purely transcendental extension of a field
  satisfying BS in weight 2. Hence weight 2 holds for function fields of geometrically unirational
  varieties over number fields, in every dimension.
- **Theorem H.** In characteristic 0, BS ⇔ Hom(M₁(C),Q(q)[p]) = 0 (q ≥ 2, p ≤ 0) for all curves over
  all finitely generated fields. It refines level by level (H-d) and weight by weight (H-2), and it
  classifies minimal counterexamples (H5).
- **Exclusion principles X1–X5**, including the kernel-checked countermodel X4.

These are proved modulo standard inputs whose exact references were **not verified**: the Gysin
sequence, homotopy invariance, decomposition of curve motives, cancellation, and transfers. They are
listed per claim by `tests/audit_claims.py`.

## 6. Conditional reductions

- **H3:** if ★ holds for curves over number fields, then BS holds for every finitely generated field
  of δ ≤ 2, in all weights.
- **H4:** if weak weight-2 ★ holds for curves over number fields, then BS(K(t₁,t₂),3).

## 7. Remaining open obligations

| Id | Obligation |
|---|---|
| OB-1 | Hom(M₁(C),Q(2)[p]) = 0 for p ≤ 0, C of genus ≥ 1 over a number field. The smallest instance is K_4(E)_Q^{(2)} = 0 for E/Q elliptic. This is the first genuine obstruction |
| OB-2 | The same at every level δ(E) = d |
| OB-4 | The integral degree-0 piece of the Bass route |
| OB-5 | The characteristic-p version of Theorem H |
| OB-6 | Route C (cycle-level contractions), which is undeveloped |
| — | Verification of the exact references for I-GY, I-HI, I-DEC, I-CAN and I-TR |
| — | Expert novelty review of Theorems A and H |
| OB-9 | (G3) for all $n$: a uniform, well-founded rewriting of closed combinations into $V_0+\mathcal R$. Equivalent to weight-2 BS in characteristic 0 given KRS (§24.1); the smallest instance is (G3) at one genus-one prime, i.e. OB-1 |
| OB-10 | KRS Remark 10.10: the specialisation-at-zero map respects the 22-term relation. A finite case analysis; it would split $H^1\Gamma_3(F)\to H^1\Gamma_3(F(t))$. **Closed for residue characteristic 0 (§25.1), computer-aided and not refereed** |
| — | Purity for symbols over $S$-integers, used to treat split primes as calibration (§24.1) |
| — | Expert reading of KRS, an unrefereed preprint |

## 7b. Stacked engine campaign (Round 7, `proofs/P5`, `stack/`)

| Run | Engine verdict | Meaning |
|---|---|---|
| S0 | ambiguous, escape e_α | Known realizations and specializations leave α free |
| S1a | forced 0 | Borel injectivity plus regulator multiplicativity force every Borel pairing to 0. This is **Lemma R**: for smooth projective X over a number field, π_*(α∪γ) = 0 for every BS-range α and every γ. Consequence **X6**: no pairing to the base detects such classes |
| S1b | ambiguous, escape e_α | α is still free |
| S2a, S2b | forced | Only under injectivity links into groups known to vanish. By Proposition L these links are equivalent to the conclusion, so the verdicts are circular |

**Fixed point (OB-8).** The remaining known injective maps (generic point, finite base change)
only rename α. The stack cannot advance without a genuinely new injectivity or vanishing theorem.

## 8. Strongest defensible conclusion

Rational Beilinson–Soulé remains open. The work here gives three things:

1. Weight-2 vanishing for a class of fields of unbounded transcendence degree, beyond δ ≤ 1 and
   K(t): purely transcendental extensions of algebraic fields and their finite subfields.
2. An exact reformulation: the conjecture is equivalent to motivic-cohomology vanishing for h¹ of
   curves over finitely generated fields. The first open case is weight 2 for curves of positive
   genus over number fields.
3. Proofs that finite-coefficient methods, formal Adams/λ-arguments and divisibility weakenings of
   Bass cannot by themselves close that gap. Neither can the structural dévissage inputs, as shown by
   the Lean countermodel.

4. A second, linear route (§24): by KRS Cor. 10.13 the weight-2 case is equivalent to Goncharov's
   weight-3 homotopy-invariance conjecture, and here to the generation statement (G3). Step 2 of that
   reduction is machine-checked. At a genus-one prime the computations find no unspanned closed
   direction, but they prove nothing uniform.

The decisive missing mathematics is a vanishing theorem for
Hom_{DM(K,Q)}(h¹(C), Q(2)[p]), p ≤ 0, for curves over number fields. It would need genuinely
arithmetic input, of the kind Borel's theorem supplies for Tate motives over number fields.

## 9. Campaigns 1–3 compared

| | Campaign 1 (rounds 1–7) | Campaign 2 | Campaign 3 |
|---|---|---|---|
| Question | Can known structure (dévissage, Adams, finite coefficients, stacked engine) force α = 0? | Can operators, words, quotients or strategies make α visible? | Can countermodels generate the missing relation, and can explicit higher Chow boundaries be constructed? |
| Main method | Proof reduction plus exact engine runs | Typed operators, quotient families, word search, MCP replays | Countermodel-guided relation synthesis; exact cubical cycle engine (Singular); dual-witness boundary search |
| Proved | Theorems A and H, X1–X6, Lemma R | Prop SA, Prop K (modulo I-KUN), X7, X8 | Corrected SA-2, SA\* (Lean, axiom-free), outcome classes, dual witness and contraction lemmas (Lean); K₂ control certificates; generic Steinberg and bilinearity formulas (rediscovery) |
| Corrected | Q(t) assessment (P0) | — | **Campaign 2's SA-2 wording was false** ("only trivial control"). Transferred control exists (user's swap example) |
| Highest level on the target | reduction to OB-1 | OB-10 (missing relation) | Level 1: actual admissible cycles in z²(E,4) and z²(E,5) with exact ∂ and ∂∂ = 0 |
| Verdict | BS open | BS open | BS open |

## 10. Campaign 3 (details: `proofs/P8-campaign3-cycles.md`, `campaign3/`)

- **§2 SA correction.**
  - P6 §1 was rewritten. SA2-OLD is REFUTED; SA2-C and SA-STAR are FORMALLY_VERIFIED
    (`lean/BSLinear.lean`, `#print axioms`: no axioms).
  - Outcome classes, and the separation of involvement, observability, identifiability and
    forced vanishing.
  - Encabulator: discover_quotient on the swap observable returns forced (λ = [1], value 0) for word
    [0], accepted by check_quotient. Words [] and [0,0] return ambiguous
    (`campaign3/certificates/sa-encabulator.json`).
- **§3–5 relation synthesis (`campaign3/relations/`).**
  - The Frobenius and Q(t) controls identify α with all-justified minimal sets.
  - In OB-1 the loop reaches a fixed point (185 relations) with α unidentified.
  - Every minimal closing set in the round-0 library (3 sets, size 2) needs an injectivity relation
    for r_D, r_ℓ or sp_v that is CIRCULAR.
  - This is minimal *within the generated library*. It is not a statement about the minimal
    assumption needed in mathematics.
- **§7–13 positive control K₂(Q).**
  - The blind library solves 0/13 targets.
  - The λ-guided loop solves 7/8 frozen targets and 3/5 holdouts, each with a verified integral
    certificate ∂B = m·z.
  - (3,3), (6,7) and (2/3,5) remain unresolved (OB-12; they *are* rational boundaries).
  - Weight-one negative control: certified non-boundary.
  - Symbolic formulas over Q(c) and Q(a₁,a₂,b) rediscover Totaro / Nesterenko–Suslin.
  - Level 4, **on the control only**.
- **§7–13 target E/Q.**
  - E32 (CM): 30 admissible 3-dimensional cycles in E×□⁴ and 15 admissible 4-dimensional chains
    in E×□⁵, all faces checked.
  - E37 (non-CM, rank 1): 20 cycles in E×□⁴ and 10 chains in E×□⁵.
  - Both curves: ∂∂ = 0 on every actual chain, and Dataset A (planted boundaries) is recovered 5/5
    with verified certificates (m = 1).
  - **ker D₄ = 0** on both random libraries, so no closed target arises and Dataset B is empty.
  - Holdout (Dataset C): for each curve, the boundaries of 3 independently generated chains do not
    transfer to the library. Each gets a dual witness that kills the whole library. This is a
    library-relative obstruction only, since those targets are boundaries by construction.
  - A generator of closed cycles is the missing piece (OB-11).
  - §14–15 (uniform formulas, chain contraction) were not reached on the target. The Lean lemmas
    only record the formal implication.
- **§16 Prop K audit** (`campaign3/literature-audit.md`).
  - References were located and sign conventions cross-checked.
  - The inputs stay STANDARD_INPUT_UNVERIFIED.
  - The Mordell–Weil control again shows that α⊗α = 0 does not give α = 0; no such inference is made.
  - The odd-p case is still OB-9.
- **§18 novelty.**
  - The K₂ laboratory is a rediscovery.
  - The E-search experiment has no located precedent, but it proves nothing about BS.
- **Highest success level achieved: Level 1 on the target** (Level 4 on the K₂ control only). Beilinson–Soulé for H⁰(E, Q(2)) remains **open**.

## 11. Campaign 4

The [reproduction guide](campaign4/README.md) and [geometric argument](campaign4/Vanishing.md)
document a family of closed chains over the function fields of E32 and E37. Five independent
patterns in a selected span admit integral fillings. Lean checks the signed face and cone
identities. The argument linking these identities to the geometry is written separately.

The revised rational control solver clears denominators before passing expressions to
Singular and gives certificates for all 13 symbols, including the three in OB-12. Using
only face ideals as inputs, the graph solver reconstructs six previous holdouts and four
additional internal controls. All ten were boundaries by construction.

OB-11 now has explicit examples within a restricted family. The unresolved step is a
reduction preserving the class of an arbitrary closed chain. No vanishing for the full
elliptic group or for general fields is claimed.

## 12. Campaign 5

The [reduction note](campaign5/Reduction.md) proposes a surjection from a quotient
of finite projective configurations to the rational group CH²(F,4) in characteristic
zero. It further reduces representatives to closed triangle combinations that
vanish modulo affine transformations and are anti-invariant under inversion.
This argument is presented for review. The [replay guide](campaign5/README.md)
distinguishes the formal and computational checks from the comparison with motivic
cohomology.

Every closed vector on the two nine-point elliptic supports is a six-point boundary.
Their closed dimensions are 53 and 54. An example over seven rational labels has a
one-dimensional gap on that support, repaired by exactly seven possible single
rational additions. This excludes a general strategy restricted to the same labels.
The new open step is to prove that arbitrary discrepancies admit finite corrections,
or otherwise die under the comparison. The full conjecture remains open.

## 13. Campaign 6

The [comparison argument](campaign6/Comparison.md) uses Proposition 10.5(v)
of Kupers, Rudenko and Sierra (2026) to identify the projective obstruction with
rational K₄ in weight two. The conclusion is an equivalence at the level of
vanishing. It does not assert injectivity of the particular Campaign 5 map.

The [support theorem](campaign6/Support.md) covers algebraic labels and at most
one independent algebraic relation among reciprocal-pair representatives, with
no bound on the number of independent parameters. In particular it covers every
input on at most two reciprocal pairs. The [pruning argument](campaign6/Pruning.md)
reduces any minimal counterexample further. Each label transcendental over the
rationals must have degree at most two over the other reciprocal pairs.
The proof combines mathematical arguments
with exact computations independently replayed using a second polynomial library.
The cited comparisons and deductions remain open to mathematical review.

The [reproduction guide](campaign6/README.md) includes two authentic failures on
fixed rational supports and their repairs. On a genus-one support with three pairs
and two relations all three independent projected targets have verified corrections.
The unrestricted finite-correction theorem and the full conjecture remain open.

## 14. Campaign 7

The [three-pair argument](campaign7/ThreePairs.md) extends the computer-assisted
support result to the first case with two independent constraints. It retains
the field inputs of Campaign 6. The two enumerations agree on 8,440 comparison
factors and the analysis of 191 charts. The [replay](campaign7/README.md)
checks 778 explicit basis fillings and 675 distinct RE2 linear systems,
including the separate four-pair experiments.

In the [larger tests](campaign7/Examples.md), smaller supports sometimes fail
to span the triangle kernel but still span its projected image. The
[bound on a minimum](campaign7/Bounds.md) is four through eight reciprocal
pairs for two independent constraints. No such absolute upper bound is
established for arbitrary numbers of constraints. The result is offered for
mathematical review. Neither the general correction theorem nor the full
conjecture has been proved.

## 15. Campaign 8

The [two-constraint argument](campaign8/TwoConstraints.md) covers the entire
range of four through eight reciprocal pairs left by Campaign 7. It gives
a finite correction for every admissible triangle input in characteristic
zero whose reduced pair count exceeds the transcendence degree by at most
two. It uses the earlier field comparison and exact computations. The
argument is offered for mathematical review.

The [replay](campaign8/README.md) checks 667 nonempty charts, 414 distinct
RE2 systems and [22 explicit fillings](campaign8/witnesses.json). All the
remaining projected targets requiring explicit boundaries occurred at four
pairs. In four examples, the [separate rank test](campaign8/anchors.py)
rules out making the two types of faces vanish separately on the given
labels, although their sum cancels.

A smallest counterexample would require positive transcendence degree and
at least three independent constraints. Four pairs of transcendence degree
one are the first remaining case. The general correction property and the
Beilinson–Soulé conjecture remain open in this project.

## 16. Campaign 9

For three independent algebraic constraints in characteristic zero the
[support argument](campaign9/Bounds.md) reduces the range for a smallest
counterexample from 4–18 to **4–10 reciprocal pairs**. At ten pairs a
smallest active comparison factor must involve two or three pairs.

At four pairs of transcendence degree one, the [four-pair argument](campaign9/FourPairs.md)
gives a finite correction when two active binomial equations have exponent
rows whose two-by-two minors have gcd one. This includes representatives
`x, y, xy, x/y` on arbitrary curves with distinct labels. The third
constraint is unrestricted. Rank at least three among the binomial rows
also suffices by the earlier field result.

The [computation](campaign9/README.md) covers 135 charts and 3,448,448
chart and factor combinations. It uses 1,777 distinct RE2 systems and
checks 7,599 explicit directions. For 222 of the recorded targets in
218 cases, the original twelve labels cannot supply a filling and one
additional point suffices. A [genus-two example](campaign9/FourPairs.md#a-genus-two-example)
exhibits both the rank obstruction and the correction.

The argument is for review and relies on the earlier field comparison and
support results. The remaining four-pair cases include rank zero or one
among the active binomial rows and rank two without a qualifying pair.
The larger sizes through ten still need a classification. The general
finite-correction problem and Beilinson–Soulé vanishing remain open here.

## 17. Closure campaigns

[Campaigns 10–13](campaign13/README.md) converted all 512 nonzero pilot
tails to 9,786 pure principal-unit moves. Extending the verified directions
to bases gives finite descent on each of those lists, with 636 rules in
total. Independent tests cover 79 more directions. The [ten-pair argument](campaign12/Ten.md)
reduces a smallest height-three failure to 4–9 pairs under the prior results. The new
[triangle calculations](campaign12/README.md) include a full four-pair
example on a genus-three model outside the previous binomial criterion.

[The two-specialization argument](campaign13/Endpoints.md) gives a bounded
parameter degree result with no bound on support size, subject to the
field comparison and its naturality as detailed there. Every projective
cycle can be encoded using quadratics with distinct simple endpoint
values. The required correction for arbitrary combinations of these
quadratics remains unproved. No universal vanishing claim is made.

## 18. Campaign 14

[Campaign 14](campaign14/README.md) gives a computer-assisted argument
for review for up to four nonalgebraic five-classes and a
[gluing argument](campaign14/Descent.md) for arbitrarily many terms with
at most three lacking an algebraic face. These use the earlier result on
rational fields. The separate Galois argument needs the natural comparison
and transfer specified in Campaign 13. The count here is on projective
five-classes after collecting signs. It differs from the earlier count
of reciprocal pairs.

[The path construction](campaign14/Motion.md) turns any finite six-chain
filling into individually degenerating five-words with at most three
linear fractional movers. The exact replay checks 35,068 terms for the
62 basis directions on three rational supports. This controls the form
of a correction. Universal finite descent for larger cycles remains open.

## 19. Campaign 15

[Campaign 15](campaign15/README.md) gives an exhaustive argument for
review for [up to five nonalgebraic five-classes](campaign15/Five.md)
under the Campaign 14 inputs. A [second argument](campaign15/Grids.md)
covers arbitrary lengths with at most four classes lacking an algebraic
face. It uses integral fibre equations on a smooth curve of bidegree
$(2,2)$, rational families and specialization. It additionally requires
the natural field comparison and finite transfer from Campaign 13.

[Short exterior relations](campaign15/Cuts.md) give a strict splitting
step whenever both parts have at least two nonalgebraic classes and at
most three transcendental rows remain on their common boundary.
[Face identifications](campaign15/Transport.md) give independent
criteria for arbitrary lengths. Under the combined inputs a minimum
failure requires at least six nonalgebraic classes, at least five
without an algebraic face, and no such short cut. The existence of
finite corrections in general remains open.

## 20. Campaigns 16–19

[The reduced complex](campaign16/Reduction.md) removes every class with
an algebraic four-point face. [The new argument](campaign17/FiveExceptions.md)
covers five remaining classes, with no bound on total length, subject to
the earlier geometric work, field comparison and transfer. It is a
computer-assisted result for review. The classification uses 2,113 partial
matrices and 167 integral elliptic lattices.

[The compatibility test](campaign18/Gluing.md) succeeds on all tested
label sets. [Return checks and replay](campaign19/README.md) cover the
unreduced matrices, both triangle equations, endpoint controls and the
conditional Lean bridge. Arbitrary finite descent, the universal correction
problem and the full conjecture remain open.

## 21. Campaign 20

[The six-exception argument](campaign20/Six.md) restricts a possible
failure to a one-variable function field. [The matching calculation](campaign20/Matchings.md)
covers a closed exceptional part with five or six ordinary words. The
ordinary case includes unequal coefficients and rows of higher incidence.
When no active field contains an exception, any two active fields generate
the whole field of the six words. Seven active fields in this situation
force an elliptic curve with degree-two rows.

[The support bound](campaign20/Support.md) gives a separate reduction at
arbitrary length. If there are at most six words with two independent
coordinates, classes are generated over fields of transcendence degree
at most two after extending constants. This does not give vanishing over
those fields. These are computer-assisted arguments for review, subject
to the earlier classification and field inputs. The general six-exception
case, arbitrary descent and universal correction are open.

## 22. Campaign 21

The [repeated-face argument](campaign21/Short.md) completes the conditional
case of six exceptions whose own boundary vanishes. It works with
arbitrary remaining auxiliary words. Among the 80 final curve records,
74 are signed six-boundaries and six reduce to Campaign 20.

[Seven active fields](campaign21/Seven.md) are covered by a containment
argument and cancellation under translations of order seven. At
[six active fields](campaign21/SixFields.md) the argument covers all
degree-two rows using two elliptic parameters and normalized
specialization. Without containment, a failure at six fields would need
six tetrahedra, three cancelling pairs and some nonquadratic row.

[Translation descent](campaign21/Descent.md) gives an arbitrary-length
criterion on elliptic fields and isolates an additional condition for
two independent translations. These are computer-assisted arguments
for review under the earlier field inputs. The outstanding six-exception
cases have one through six active fields. There is still no universal
descent argument or proof of the correction problem.

## 23. Campaign 22 · Pilot and follow-up

The [plan for Campaigns 22–26](campaign22/PLAN.md) proposes testing formal
trilogarithm relations over rational function fields. The comparison and
the argument removing mixed tensor terms are explicit review items.

In the two-variable degree-four pilot, 61 columns have rank 48 in a
49-dimensional kernel. Closing the factors under sign changes introduces
$xy+1$. The extended 116 columns have rank 81, equal to the enlarged
kernel dimension. A [stored solution](campaign22/pilot/README.md)
recovers the initial target with all 54 extra symbol coordinates zero.

The [follow-up](campaign22/README.md) proves a minimum of four columns
to detect the missed direction inside that enlarged list. An independent
two-row parity check explains the factor of two in its integral pairing.
These finite results leave the general formal generation theorem and
universal correction open. The next symbolic test is the split quadratic
with two independent parameters.

## 24. Roadmap and Phase 2 · The first open prime (branch `claude/determined-bardeen-nrol2a`)

This work takes the Campaign 22 route forward. The [roadmap](roadmap/README.md) is the working map, the [Encabulator brief](roadmap/ENCABULATOR-GAPS.md) records the tooling assessment, and the [status paper](paper/weight-two.pdf) is the write-up.

### 24.1 The reduction, and what it is worth

Let $R=R_n=\mathbb Q(x_1,\dots,x_n)$ and $L=R(t)$. Let $V$ be the rational space on symbols $[f]$, $V_0$ the base symbols, and $\mathcal R$ the span of the KRS relations (39)–(41): inversion, three-term, and Goncharov's 22-term relation. With $J[f]=(D_tf\wedge D_t(1-f))\otimes D_tf$, the statement is

$$
\text{(G3)}\qquad \ker J=V_0+\mathcal R\quad\text{for all } n\ge 0 .
$$

- **Reduction, proved modulo KRS.** (G3) for all $n$ ⇔ $K_4^{(2)}(F)_{\mathbb Q}=0$ for every field of characteristic 0. The inputs are KRS Prop. 10.5, Thm 10.8 and Thm 10.9(i), Borel, the primitive element theorem, filtered colimits, and [Steps 1–3](campaign22/PLAN.md#proof-of-the-reduction-for-review), which I reviewed line by line without finding a gap. [KRS Cor. 10.13–10.14](https://arxiv.org/pdf/2606.23863#page=105) give the same equivalence with Goncharov's weight-3 homotopy-invariance conjecture. **So (G3) is the conjecture itself in linear form, not a weaker statement.**
- **Relations checked.** [`check_relations.py`](roadmap/check_relations.py) verifies that KRS (39)–(41) lie in $\ker\Theta$ for generic parameters.
- **Which primes matter.** Given purity for symbols over $S$-integers (an open dependency), split primes only calibrate. The first informative prime type has a residue field that is the function field of a curve of genus ≥ 1. For $p=x^2-f(y)$ that is $K_4^{(2)}(\mathbb Q(E))_{\mathbb Q}\cong K_4^{(2)}(E)_{\mathbb Q}$, i.e. OB-1.

### 24.2 Encabulator 2: what it can and cannot do

- The MCP tools cap linear algebra at 24×24 (lattice tools at 12). The **Rust core does not**. `elimination::rank_with_certificate` returns certified exact ranks of every pilot matrix, up to 515×165, in under 0.1 s, matching FLINT. The integer-lattice `SolutionModule` gives modular ranks up to 4,096 columns. The core's solve, kernel and obstruction checkers work at full size.
- [`roadmap/re2`](roadmap/re2) links the core directly (`re2-rank`, `re2-gap`, `re2-smith`). [`re2_ranks.py`](roadmap/re2_ranks.py) drives it. The older route, Campaign 6's Schur reduction to a 24×24 block, densifies the matrix and overflows, and should not be used.
- What is missing is recorded as a feature request, G1–G15 with an acceptance suite, in [`ENCABULATOR-GAPS.md`](roadmap/ENCABULATOR-GAPS.md), filed as [Riemann-Encabulator-2#48](https://github.com/HMarcusWH/Riemann-Encabulator-2/issues/48).

### 24.3 Computations at a genus-one prime

Every rank comes from the Encabulator core: exact and certified where it accepts, modular modulo $2^{61}-1$ where it refuses for capacity. Every rank is replayed by FLINT. $JS=0$ is checked exactly, so a modular rank can only overstate a gap, and a reported gap of 0 is exact.

**Degree-bounded lists** ([`nonsplit.py`](roadmap/nonsplit.py), [`backward.py`](roadmap/backward.py)):
- At the elliptic primes $x^2-(y^3-y)$ and $x^2-(y^3+17)$, every closed direction needing $p$ is a single three-term orbit.
- The gap of 1 at degrees 4–5 is inherited from the $p$-free sublist. `re2-gap` certifies the 6 unspanned kernel vectors with checked obstructions.
- A backward search with no degree cap on $b,c$ finds about twice the forward instances, but none touching a genus-one prime. The genus-0 control has 28 and gap 0.

**Mordell–Weil alphabet** ([`mordell_weil.py`](roadmap/mordell_weil.py)): secant lines through rational points of $x^2=y^3+17$, with $a=\ell\ell'/(D^2p)$.
- **Obstruction.** All 1,440 near-instances (6 points) fail for one reason: $1+abc$ has a single new prime of degree 2 in $x$ ([`check_one_plus_abc.py`](roadmap/check_one_plus_abc.py)). Its genus is 0 in 48 cases, 1 in 544, 2 in 752 and 3 in 96. With 8 points there are 4,032 near-instances, of which 124 have genus 0.
- **Genus-0 completion.** For a conic $Q$, $K_4^{(2)}(\mathbb Q(Q))_{\mathbb Q}=0$ (Quillen on Severi–Brauer curves, Borel, localisation), so conics are admissible letters. Adding them completes **18 instances (6 points) and 46 (8 points), all 22-term relations touching $p$**. These are the first such relations at a genus-one prime in this project.

| List | Symbols | Directions needing $p$ | Spanned by three-term | Spanned by all | Gap |
|---|---:|---:|---:|---:|---:|
| 6 points + instances | 405 | 57 | 45 | 57 | 0 |
| 8 points + instances | 963 | 137 | 105 | 137 | 0 |
| 6 points + instances + independent symbols ($k=4$) | 474 | 82 | 68 | 82 | 0 |

**Tests not built from the instances:**
- **Independent symbols** ([`closure_test.py`](roadmap/closure_test.py)). Pairs of letter products that agree modulo $p$ are found by bucketing normal forms in $\mathbb Q[E]$, without reference to any relation. On their own their closed directions are only three-term orbits (62 of 62). In the union (last row above), 25 new directions appear and all are spanned, 2 of them only through 4 further 22-term instances.
- **Prescribed $1+abc$** ([`prescribed.py`](roadmap/prescribed.py)). Setting $c=-t/(ab)$ for a symbol $t$ makes $1+abc$ factor by construction. Without conics, the only solutions are degenerate ($c=1-1/a$, so $W=0$): 720 of 720 with 6 points. With 8 points, 4 solutions are not degenerate, but $W$ then needs a genus 1 or 2 prime. Within these pools the conic letters cannot be dropped.
- **Not completed:** the union with 3,852 generic degree-1 symbols did not finish within its time limit. The FLINT kernel at about 4,000 symbols was the bottleneck. No result is claimed.

### 24.4 Machine-checked: Step 2 in Lean with Mathlib

[`lean/BeilinsonSoule/MixedTerms.lean`](lean/BeilinsonSoule/MixedTerms.lean) contains three theorems.
- **`mixed_terms`.** Write $T\in\Lambda^2M\otimes M$ as an array over $C\sqcup U$ with values in any abelian group. Suppose: the slices of $T$ lie in $W$; the wedge observation holds for $W$; $T_{iik}=0$; $T_{ijk}+T_{jki}+T_{kij}=0$ on distinct indices; and the $UUU$ block vanishes ($Jv=0$). Then $T\in\Lambda^2C\otimes C$.
- **`wedgeObservation_of_tame`.** Derives the wedge observation from two named tame-symbol facts: Steinberg elements have trivial tame symbol, and $R^\times_{\mathbb Q}$ injects into the residue units.
- **`mixed_terms_of_tame`.** The combination of the two.

`lake build` passes against Mathlib `v4.35.0`. `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound`, and the workspace test now scans this library for `sorry` and `axiom`. **Not formalised:** the tame-symbol facts, Step 1, Step 3 and every KRS input. Mathlib has no higher algebraic K-theory.

### 24.5 Literature check (December 2026)

No claimed proof of weight-2 Beilinson–Soulé was found. KRS treat it as a conjecture and prove its equivalence with Goncharov's weight-3 homotopy invariance and with the weight-3 Goncharov conjecture (Cor. 10.13–10.14). Their Prop. 10.15 restates it through products in K-theory. That the 22-term relation generates all trilogarithm functional equations is still only expected, not proved.

### 24.6 What a proof still needs

- **OB-9.** A uniform rewriting rule, well-founded in a degree order, that puts every closed combination at every prime into $V_0+\mathcal R$, allowing temporary new primes. This is a Milnor-type theorem for the formal weight-3 complex. It is equivalent to the conjecture, and no finite computation replaces it. The computations suggest what it must do at a genus-one prime: produce three-term orbits and 22-term relations whose $1+abc$ factor is harmless. Genus-≥1 factors of $1+abc$ are the obstacle seen so far.
- **OB-10.** KRS Remark 10.10, the specialisation-at-zero map. It is a finite case analysis that KRS call possibly computer-aided. It is the most tractable next target, and it would split $H^1\Gamma_3(F)\to H^1\Gamma_3(F(t))$.

### 24.7 Reproduce

From the repository root:

~~~sh
cargo build --release --offline --manifest-path roadmap/re2/Cargo.toml
.venv/bin/python -B roadmap/check_relations.py
.venv/bin/python -B roadmap/mordell_weil.py 3
.venv/bin/python -B roadmap/check_one_plus_abc.py 3
.venv/bin/python -B roadmap/closure_test.py 3 4
.venv/bin/python -B roadmap/prescribed.py 3 3
~~~

Lean and the paper:

~~~sh
cd lean && lake exe cache get && lake build && cd ..
cd paper && pdflatex weight-two.tex && cd ..
~~~

The full command list is in [roadmap §7](roadmap/README.md#7-reproduce).

## 25. The December 2026 plan: Tracks S, C and rungs W2 and W3

The [plan](roadmap/PLAN.md) of 25 December 2026 orders the work into a ladder of statements, from known ones to open ones. The [plan for the full conjecture](roadmap/VANISHING.md) explains the role of this ladder beyond weight two. None of the results here is refereed.

**Quartic generation and moving, 29 December 2026.** In the odd translation quotient, [generation on the cyclic pencil](roadmap/CYCLIC-QUARTICS.md) includes nontorsion points of arbitrary rank. Linear-ideal regularity and a product argument cover degrees at least 21. The low degrees reduce to [834 nonzero weight pairs](roadmap/CYCLIC-QUARTICS.md#4-finite-verification). Interpolation through degree 19 on a finite-index sublattice and Krull intersection return finite quartic sums. [Finite module presentations](roadmap/CYCLIC-QUARTICS.md#6-a-uniform-bound-by-input-length) bound their number by a computable function of input length. On any elliptic curve [switch paths with a common auxiliary point](roadmap/PENCIL-MOVING.md) move the mixed problem to any nonempty open set of normalized pencil centres. This removes all cyclic terms from mixed representatives modulo quartics at [linear cost](roadmap/PENCIL-MOVING.md#4-a-linear-cost-for-moving). General vanishing remains open.

**Cubic circuits, 28 December 2026.** In [the projective calculation](roadmap/CUBIC-CIRCUITS.md) the two-face graph has 501 independent loops and the triangles have rank 501. The four-face comparison uses variation. For [the cyclic quotient pencil](roadmap/CYCLIC-FRAMES.md), localization of the transfer relations leaves finitely many Taylor coefficients. Variation and independent phases eliminate them, including for points of infinite order. This concerns the value on one pencil under the stated assumptions. [Multiplication on a noncyclic pencil](roadmap/CYCLIC-FRAMES.md#7-multiplication-on-cyclic-and-other-pencils) fails even if the output pencil can change. General elliptic and all-weight vanishing remain open.

**BS107–114, 28 December 2026.** [Cross-ratio degree descent](roadmap/DEGREE-DESCENT.md) uses balanced lattices and six-list relations to reduce all elliptic five-point cycles to degree at most three. It gives a cost depending on input degree. Under the family and projective comparisons, [the remaining map](roadmap/CUBIC-ROWS.md) uses only cubic rows. In [one explicit pool](roadmap/CUBIC-ROWS.md#5-a-rational-family-and-a-complete-finite-calculation) the rank rises from 135 to 199 by projectivities, to 207 by auxiliary six-lists and to 208 by rational variation. [A partial multiplication search](roadmap/SHORT-SUPPORT.md) gives an explicit $23m$ bound on the number of five-words filling a degree-four cycle with $m\le5$ in any group. The two calculations concern different complexes. The cubic map, general weight-selected bound and full conjecture remain open.

**BS99–106, 28 December 2026.** The [quadratic twist](roadmap/TWISTED-LISTS.md) retains the negative eigenspace while allowing arbitrary nonisotropic vertices. The [adjoint trace test](roadmap/TWISTED-LISTS.md#6-a-finite-trace-test-for-the-remaining-elliptic-inputs) leaves dense group inputs with full elliptic trace field. The [signed prism and binary computation](roadmap/SPLIT-FILLINGS.md) fill every lifted component whose transports virtually preserve a proper nondegenerate subspace. [The null-line argument](roadmap/SPLIT-FILLINGS.md#5-removing-the-null-line-case) extends this to all proper joint closures on twisted lifts. The exact test [repairs a one-dimensional deficit](roadmap/SPLIT-FILLINGS.md#3-exact-exterior-row-test) including the exterior rows. The [linear replacement theorem](roadmap/LINEAR-LAYERS.md) allows simultaneous changes on arbitrary antichains at all ranks. On two sides [different rational fields](roadmap/TWO-FIELDS.md) suffice by a rectangle identity and orbit descent. The [support criterion](roadmap/LINEAR-LAYERS.md#5-a-support-bound-equivalent-to-the-full-target) separates fixed matrix size from unbounded word count. Generation in general, elliptic vanishing and the full conjecture are open.

### 25.1 Track S: OB-10 in residue characteristic 0

Specialization at a discrete valuation with residue field of characteristic 0 respects KRS relations (39)–(41), so it induces $B_3(K)_{\mathbb Q}\to B_3(F)_{\mathbb Q}$ (Theorem S). The proof reduces the 22-term relation to tropical data on a six-dimensional variety. It then checks every initial degeneration, with 98 Encabulator certificates. See [roadmap/specialization](roadmap/specialization/README.md). KRS say they intend to treat this remark themselves.

### 25.2 Rung W2: formal weight 2 at t-degree ≤ 2

The weight-2 analogue of (G3) is $\ker J_2=V_0+\mathcal R_2$, with $J_2[f]=D_tf\wedge D_t(1-f)$. It is true by Suslin's theorem (Rudenko, Cor. 4.2), and it tests whether a formal method can work.

**Theorem W2₂.** Over any field of characteristic other than 2, the weight-2 statement holds for symbols of t-degree at most 2. Four parametric families of five-term relations prove it, with every argument of t-degree at most 2.

- **Pencil picture.** A symbol of t-degree 2 is a triangle on a line in the plane of quadratic polynomials, and $J_2$ is a boundary map.
- **Proof outline.** Coning each line from its point of degree ≤ 1 leaves three kinds of term. Pairs of irreducible quadratics drop out. Mixed terms satisfy Rudenko's cocycle relation, which one mixed five-term relation supplies; $\mathrm{Ext}^1(A,\mathbb Q)=0$ then finishes them. Split terms reduce to degree 1.
- **Relation to the literature.** Rudenko remarks that he could not derive these generators from the five-term relation without K-theory. This proof does so at t-degree ≤ 2.
- **Checks.** Exact identities and Bloch–Wigner numerics in characteristic 0. Exhaustive gap 0 over $\mathbb F_3$, $\mathbb F_5$ and $\mathbb F_7$. Registry certificates `w2-deg2-F3` and `w2-deg2-F5`.

See [roadmap/W2.md](roadmap/W2.md#degree-two-a-proof-by-five-term-relations). Gate G-W2 passes, so Track A's uniform work continues.

### 25.3 Track C: the rank deduction

For $A=k[E\smallsetminus O]$ over a number field $k$, a nonzero class in $K_4^{(2)}(k(E))_{\mathbb Q}$ comes from $H_4(\mathrm{GL}_m(A),\mathbb Q)$ with $m\ge3$. This uses localization, Borel's theorem and Knudson's Thm 1.1.

**Caveat.** The same argument in degree 2 gives rank-3 classes in $K_2(A)_{\mathbb Q}$, and these exist. So rank alone cannot force vanishing. Two lemmas reduce the rank-3 case to an explicit non-product piece of Wendt's $\mathrm{GL}_3$ spectral sequence: cell stabilizers contribute nothing, and central products vanish. See [roadmap/trackC.md](roadmap/trackC.md).

### 25.4 Weight 3 at t-degree ≤ 2

One family of 22-term relations, $E(a,u,w)$, closes the formal weight-3 kernel on all symbols of t-degree ≤ 2 over $\mathbb F_3$ and $\mathbb F_5$; certificates `w3-deg2-F3` and `w3-deg2-F5`.

Over any field, the problem reduces to two pieces:
- a split part;
- at each irreducible quadratic $P$, a local problem that depends only on the torus $k_P^\times/k^\times$ as an abstract group.

The local argument must treat every irreducible point that occurs. The corresponding groups need not all have the same torsion ([W3.md §6.1](roadmap/W3.md#61-the-torus-model-with-the-whole-of-j)). The unrestricted split reduction below works over the field without choosing an irreducible centre.

**The local problem for $\mathbb Z$ is now proved** ([W3.md §7](roadmap/W3.md#7-the-local-problem-in-closed-form-and-a-proof-of-l-for-mathbb-z)).
- **Reformulation.** Modulo three-term relations, the local kernel is the space of functions $f(u,v,c)$ on $A^3$ that are invariant under $u\mapsto c-u$ and $v\mapsto c-v$ and have vanishing $u$- and $c$-marginals.
- **Rank one.** For $A=\mathbb Z$ this space is free of rank one over the invariant ring, generated by $\tilde\Delta=yz^2(x-1)^2(z-1)(xz-1)(yz-1)(xyz-1)$.
- **The induction.** Each basis element has a single edge of top type. Three explicit families of instances of $E$ have single top edges of every type but one. The last type is covered by the identity $2\tilde\Delta=-[\varepsilon(-1,1,0,1)+\varepsilon(-1,2,0,0)+\varepsilon(0,3,2,-1)]$.
- **Checks.** [`roadmap/w3z.py`](roadmap/w3z.py) checks every lemma, and reduces a kernel basis computed independently on a window to instances of $E$.

**Local closure (L) for $\mathbb Z\times\mathbb Z/2$ is proved** (26 December 2026). The [proof](roadmap/L-Z-C2.md) works directly with edges. For any finitely supported rational $f$ in $\ker\partial$, it constructs a finite expression
$$
f=\sum_q c_q\,\varepsilon(q)
$$
using only valid $q$.

- **Leading edges.** The width of a point is the distance between its two integer coordinates. The span of an edge is the larger of its point widths. At maximum span $n$, the boundary at separation $n$ first forces equal coefficients on the two opposite edges between points of width $n$ on the same line.
- **The remaining constraint.** After clearing every edge with source width $n$, consider edges with widths $(n-2,n)$. For $n\ge3$, the boundary at separation $n-1$ makes each of two sums of their coefficients constant from one interval to the next. Finite support makes both sums zero. Explicit instances span the differences within each sum. Other instances clear the narrower sources.
- **Termination.** The formulas eliminate leading edges in a fixed order. Separate identities handle spans at most two. All eight labels of each instance stay in the input's integer interval if it has width at least two. A shorter interval may be enlarged to width two. Integral inputs give coefficients in $\tfrac12\mathbb Z$.
- **Finite checks.** The [reducer](roadmap/w3_z_c2.py) compares the formulas with the original edge model through width 60. On $[0,10]\times\mathbb Z/2$ it reduces all 1,241 basis vectors obtained by independent elimination on the boundary. Run from the repository root with the [repository environment](HANDOVER.md#5-set-up-and-check-everything).

~~~sh
.venv/bin/python -B roadmap/w3_z_c2.py check 60 --repo .
.venv/bin/python -B roadmap/w3_z_c2.py window 10 --repo .
~~~

**Local closure in arbitrary free rank** (26 December 2026, [research proof for review](roadmap/LOCAL.md)). If (L) holds over a finite abelian group $T$, it holds over $\mathbb Z^r\oplus T$ for each finite $r$. This includes $T=0,C_2,C_4,C_6$ and supersedes the earlier window evidence for $\mathbb Z^2$. The hypothesis on $T$ matters. The unrestricted statement for all abelian groups fails for $\mathbb Z/3$, which has no valid instance.

- **Induction.** Pass from $B$ to $\mathbb Z\oplus B$. [Large-span reduction](roadmap/RANK.md) and [the span-two calculation](roadmap/SKEW.md) leave only individual slices and adjacent intervals.
- **Adjacent intervals.** After clearing the total displacement, the remaining kernel $C$ on each interval is a finite module over $\mathbb Q[B\oplus B]$ killed by a power of its augmentation ideal $J$. The proof identifies $C/JC$ with $\bigwedge^3(B\otimes\mathbb Q)$. A [finite witness](roadmap/WEDGE.md) isolates one basis wedge on one interval. Translations and shears lift this spanning statement across all intervals by the nilpotence of $J$ on $C$. The individual slices then reduce by induction.
- **Termination.** Finite rational witnesses imply termination of exact elimination on growing boxes of tuples when all exterior coordinates are retained. The width control of the rank-one algorithm above is stronger.

**The general local theorem, 26 December 2026.** The [finite group proof](roadmap/FINITE.md) and [exceptional slice calculation](roadmap/DEGREE-TWO.md) extend (L) to **every abelian group except $C_3$**.

- **Finite groups.** First use the free-rank argument with trivial torsion. The finite group proof lifts a cycle to a free group and pushes its expression down as a sum of possibly invalid columns. A Fourier argument and exact checks in small orders leave only $C_3$ as an exception. On $C_3$ the kernel is one-dimensional and the rank of the valid columns is zero.
- **Torsion $C_3$ with positive free rank.** For $\mathbb Z\oplus C_3$, the induction reduces to individual $C_3$ slices. A five-column lift using the free direction accounts for the missing cycle. The usual induction then handles higher ranks.
- **Arbitrary groups.** A finite input lies in a finitely generated subgroup. If this subgroup has order three, adjoin one element outside it. The resulting subgroup satisfies the finitely generated theorem, and its valid instances remain valid in the original group.

Check the finite cases, [unit identities](roadmap/UNIT.md) and alternating witness with

~~~sh
.venv/bin/python -B roadmap/w3_finite.py
.venv/bin/python -B roadmap/w3_unit.py
.venv/bin/python -B roadmap/w3_wedge.py
~~~

**Single-centre split reduction (S$_T$) is false** (26 December 2026). This proposal asks to reduce every split triangle to degree one using three-term relations and instances of $E$ at one fixed centre. The [obstruction](roadmap/SPLIT-OBSTRUCTION.md) applies to $\mathbb Z$ and to $\mathbb Z^r\times\mathbb Z/2$ for all $r\ge1$.

- **Functional.** On $\mathbb Z/4$, an integer functional kills the three-term relations, degree-one symbols and the expansions of all 256 quadruples. The last check includes invalid quadruples because a valid instance can become invalid under projection.
- **Pullback.** Send $(i_1,\ldots,i_r,b)$ to $i_1+2b\bmod4$. For the first free generator $x$ and the involution $\theta$, take $X=\{0,0\}$, $Y=\{\theta,\theta\}$ and $Z=\{-x,x\}$. The functional takes value $8$ on $\langle\{X,Y\};Z\rangle$. For $\mathbb Z$ reduce modulo four and use $x=1$ and $Y=\{-2,2\}$. This obstruction survives arbitrarily large relation windows.
- **Window correction.** The original split calculation dropped terms whose line sums lay outside the relation window. Keeping all such coordinates and using exact rational elimination changes the gap for $\mathbb Z/2\times\mathbb Z$ at input radius one and relation radius three from zero to five.
- **Scope.** Local closure cancels the local projection. Lifting that cancellation to whole relations leaves split terms. The counterexample concerns relations at a fixed centre. The local theorem (L) is unaffected.

~~~sh
.venv/bin/python -B roadmap/w3_obstruction.py
.venv/bin/python -B roadmap/w3torus.py split 2,0 1 3
~~~

**The unrestricted split reduction (S) is proved over any field** (26 December 2026). It covers [Campaign 23's quadratic family](campaign22/PLAN.md#23--derive-a-formal-split-fibre-rule), including repeated fibres. See the [proof and expansion](roadmap/SPLIT.md).

Choose one point of each of the zero, pole and one fibres of a split quadratic $f$. They are distinct, even if a fibre is double. Take the coordinate $x$ sending them to $0,\infty,1$, respectively. Then
$$
f=\frac{ex(1-d+dx)}{1+(e-1)x},
\qquad de\ne0,\qquad 1+e(d-1)\ne0.
$$
The final inequality excludes cancellation of a common factor. For KRS (41) with parameters $(x,d,e)$ the three auxiliary expressions are $1+(e-1)x$, $1-d+dx$ and $1+e(d-1)$. The only quadratic term is $-[1/f]$. Every other argument has degree at most one. Even inversion replaces $[1/f]$ by $[f]$. Apply the identity to each split quadratic, then use the [degree-one calculation](campaign22/PLAN.md#a-solved-base-case-and-a-canonical-target-for-split-maps) on the closed remainder.

~~~sh
.venv/bin/python -B roadmap/w3_split.py
~~~

This proves (S) with unrestricted KRS relations. Conjecture W3₂ in characteristic other than two restricts the 22-term instances to translates of $E$. That stronger generation claim remains open.

**Unrestricted (G3) through t-degree two over every field** (26 December 2026, [research proof for review](roadmap/DEGREE-TWO.md)). Let $k$ be a field. If each rational map in a finite closed input over $k(t)$ has degree at most two, the input reduces to constants with every intermediate argument of degree at most two. A bound on the degrees of the primes in the fibres alone does not give this hypothesis.

- **Local lift.** After [Step A](roadmap/W3.md#3-reduction-to-a-local-problem-at-each-irreducible-quadratic), fix an irreducible quadratic $P$. The group $k_P^\times/k^\times$ is in bijection with $\mathbb P^1(k)$, hence has order three precisely for $k=\mathbb F_2$. In all other cases apply (L) and lift the local expression to whole relations centred at $P$. The other terms split or have lower degree. Repeat at every such $P$, then apply (S) and the degree-one lemma to the closed remainder.
- **Exceptional field.** Over $\mathbb F_2$ a [direct certificate](roadmap/evidence/w3-deg2-F2/gap.json) gives a kernel of dimension eight on fifteen inversion classes. Nine relation columns span it. Reproduce the calculation without rewriting the certificate with

~~~sh
.venv/bin/python -B roadmap/w3deg2.py field 2
~~~

**Split cubics over any field** (26 December 2026, [research proof for review](roadmap/CUBIC.md)). If the zero, pole and one fibres split, at most three unrestricted 22-term relations and even inversion reduce the symbol to constants and split maps of degree at most two. The argument includes repeated points. In the case requiring three moves, the three relations express the pairwise sums of $[f],[g_z],[g_a]$ in lower degrees. Adding the first two equations and subtracting the third gives $2[f]$. The coefficients are rational even in characteristic two. The quadratic step then applies. This also handles split compositions with quadratic outer maps and innermost degree at most three.

~~~sh
.venv/bin/python -B roadmap/w3_cubic.py
~~~

**Mixed cubics** (26 December 2026). For a closed input of degree at most three whose fibre factors all have degree at most two, the [three-pair](roadmap/MIXED.md) and [two-pair](roadmap/TWO-PAIRS.md) reductions leave at most one irreducible pair per cubic. The [six-term identity](roadmap/SIX.md) solves the [one-pair problem](roadmap/ONE-PAIR.md) over all finite fields and number fields. The [correction theorem](roadmap/CORRECTION.md) identifies exactly which classes the construction reaches. General one-pair descent and irreducible cubic fibres remain open.

A choice of rational one-point identifies the orientation classes for a fixed triple of quadratic factors. The sign of the second distinguished argument in the free-parameter substitution is positive. The tensor with three distinct quadratic coordinates removes the triple on closed inputs. For two pairs, the residual identity gives a symmetric two-cocycle. Its contributions cancel by comparing finite merge trees. For the last pair, an odd function of differences of torus labels gives a necessary test. [Translation and reflection](roadmap/TRANSLATION.md) prove individual descent for a purely inseparable quadratic pair. The tested presentation has zero gap in each row of the [one-pair table](roadmap/ONE-PAIR.md).

    .venv/bin/python -B roadmap/w3_quartic.py
    .venv/bin/python -B roadmap/w3_pairs.py
    .venv/bin/python -B roadmap/w3_one.py --full

**Other finite evidence.** Over $\mathbb F_3$, the test at t-degree 3 closes within degree 3 when only primes of degree ≤ 2 occur. With irreducible cubics, the run allowing degree-4 relations gives a modular gap of zero ([W3.md §6](roadmap/W3.md#6-first-tests-of-the-split-part-and-of-t-degree-3)). For full complexes with $JS=0$, a modular gap of zero proves rational closure. A difference of modular ranks after introducing auxiliary coordinates needs a separate exact check.

**From configurations to closed cubic classes, 26 December 2026.** A [six-term identity](roadmap/SIX.md) gives a map $D(k_B)^-\to U$ at a separable quadratic point $B$, for $U$ the symbol space modulo relations and degree at most two. The [annihilator computation](roadmap/CORRECTION.md) proves that a sum of oriented cubics at $B$ admits lower terms making it closed exactly when all its odd moments vanish. It gives a terminating search on positive inputs. The map has image precisely the resulting closed classes. Averaging supplies explicit primitives over finite fields.

    python3 -IB roadmap/w3_six.py

**Support in degree three, 26 December 2026.** The [relative calculation](roadmap/RELATIVE.md) identifies the formal quotient with $A(k(t))/A(k)$ using weight-two specialization and transfer. It does not need injectivity of $d_2$. With KRS, this gives unrestricted (G3) in every degree over the bases listed in §4 of that note. These consequences have no bound on auxiliary degrees.

In characteristic zero the [translation argument](roadmap/PURITY3.md) confines the relative residue of the corrected one-pair class to $B$. For degree at most three and no cubic prime, the resulting [endomorphisms](roadmap/CORRECTION.md#5-the-endomorphism-at-a-quadratic-point) vanish exactly when all such closed inputs reduce. Their surjectivity onto the full residue groups is also open. [Descent over fixed fields of involutions](roadmap/CUBICPRIME.md) proves support in the input fibres for any number of non-Galois cubic points when no cyclic cubic occurs. In the general cubic case any residue outside the fibres comes from the intersection with the compositum of the cyclic cubic residue fields. This is a support bound conditional on the cited comparisons. General purity and moving remain open.

**Quadratic residue maps, 26 December 2026.** The [Encabulator certificate](roadmap/CUBE.md) expresses an additive defect on eight labels by twelve quadratic columns. It gives a bound of 216 quadratic occurrences per oriented cubic followed by linear corrections. The [source presentation](roadmap/CIRCLE.md) replaces literal closure by zero odd moment after quotienting out degenerate tuples. The [matched quartic rule](roadmap/EXTENDED.md) leaves no quartic terms under its matching hypothesis. The [inverse transfer](roadmap/TRANSGRESSION.md) reaches all prescribed minus residues, with a proposed matrix procedure for unrestricted representatives. The bounded cubic expansion needed for surjectivity remains open.

    .venv/bin/python -B roadmap/w3_cube.py
    .venv/bin/python -B roadmap/w3_extended.py
    .venv/bin/python -B roadmap/w3_elliptic.py --full

The full elliptic run checks 28 known boundaries over $\mathbb Q(y,\sqrt{y^3+17})$ and detects 156 omissions of a face with nonzero moment. This checks the formula on these inputs only.

**Arithmetic argument for review.** [Orbit homology](roadmap/ORBIT.md) together with stability forces any nonzero degree-zero weight-two class over an elliptic function field over a number field to enter in rank five on the punctured curve. It would yield a rank-six orbit cycle whose [minimal filling size](roadmap/FINITE-ORBIT.md) goes to infinity under good reduction. The [finite determinant calculation](roadmap/orbit_cuts.py) checks one combinatorial step only.

    .venv/bin/python -B roadmap/orbit_cuts.py --engine

**Full field reduction.** By [independent copies](roadmap/SWAP.md) one separable quadratic extension per characteristic suffices in every weight. The joint zero and surjectivity test at $t^2+1$ over $\mathbb R$ would suffice for weight two in degree zero over all characteristic-zero fields. Neither test is proved here.

**Rank-six filling sizes, 26 December 2026.** The [slope argument](roadmap/HN.md) bounds all Harder–Narasimhan slopes in any finite filling of a fixed cycle. [Propagation through panels](roadmap/SPLIT-LOCUS.md) bounds the remaining support in terms of just the simple flagged chambers. On the finite residue field of size $q$ we get [an upper bound](roadmap/FILLINGS.md) of $O_z(q^{14})$. If the cycle does not bound in characteristic zero then its minimal filling sizes over the algebraic closures grow at least as $\log\log p$, where $p$ is the residue characteristic. A stronger estimate holds outside a sparse set of primes. The [Encabulator certificate](roadmap/evidence/rank-six/gap.json) checks the relative apartment matrix in an example with minimum 719. The proof of the minimum also uses flag retraction.

    .venv/bin/python -B roadmap/rank_six.py --engine

**The distinction between products and primitives matters.** A [nonzero period](roadmap/SQUARE.md) detects an unramified $K_2$ symbol on the example curve over algebraic constants. Its Pontryagin square gives a stabilized orbit cycle whose minimal filling sizes tend to infinity. This class has zero primitive projection. The [frame calculation](roadmap/FRAMES.md) and [symplectic argument](roadmap/SYMPLECTIC.md) reduce the remaining elliptic question over $\overline{\mathbb Q}$ to the map from the odd part of the image of $\tau_8$. The square lies in an even split summand. All these arguments require review.

**Elliptic input classes, 26 December 2026.** Using the KRS rank-two comparison, the [tree calculation](roadmap/TREES.md) identifies the target over a curve over algebraic numbers with fourth homology of a relative cubical complex on simple flagged rank-two bundles. This kills rank-two classes supported on at most three punctures. On an elliptic curve one stable bundle suffices. Over finite residue fields the [fixed-mark argument](roadmap/TREE-BOUNDS.md) gives $O_z(q_v^4)$ simple five-cubes for a fixed input. This is a separate size estimate from the rank-six one above.

For inputs of [defect at most two](roadmap/DEFECT.md) the [eight-sum theorem](roadmap/SUMS.md) supplies a terminating filling whenever the sums have pairwise nontorsion differences and there are at most eight. Nine integer sums give a relation outside the span of these fillings. The odd test on integer labels $[-5,5]$ has 87 columns, boundary rank 28 and filling rank 58. The [one remaining direction](roadmap/evidence/odd-sums/gap.json) has a pencil filling below.

    .venv/bin/python -B roadmap/elliptic_sums.py --engine

**Replay correction, 26 December 2026.** Python optimization skipped the odd run in PR #9. The [repaired checker](roadmap/elliptic_sums.py) requires assertions and replays the generated certificate. All three archived files reproduce unchanged. The [exact slot counts](roadmap/SUMS.md#5-from-the-certificate-to-the-full-cycle) are 20 odd and 35 full for the minimum nonzero class support in the stated bases. The leading 140-term expansion has 280 lower faces left. An explicit 184-term correction closes this chain. The following construction fills the corrected chain.

**Pencil fillings, 26 December 2026.** Five of 38 degree-three pencils and explicit corrections give [557 five-cube terms](roadmap/evidence/pencil-solve/full/chain.json). The [second solve](roadmap/PENCILS.md#3-two-exact-solves-and-a-lift) and independent signed replay verify all 1,796 rows with exactly 324 nonzero target coefficients. On integer labels $[-8,8]$ all 120 independent exterior relations with unrestricted sums lie in the image. This is a finite constructive result for defect-at-most-two inputs in the cubical model.

    .venv/bin/python -B roadmap/elliptic_fill.py --windows
    python3 -IB roadmap/replay_pencils.py
    .venv/bin/python -B roadmap/elliptic_triangle.py

**Frame residues, 28 December 2026.** [The rank-six transgression](roadmap/FRAME-RESIDUES.md#4-the-comparison-and-both-directions-of-the-test) has exactly the evaluation and total-deletion quotient as its target, in rank $n+2$ generally. [A single pencil](roadmap/FIBRE-RESIDUES.md) suffices for the unrestricted equation, with at most one mixed column per row. In the elliptic pole-five test one can use four complete horizontal fibres. A common multiplier gives triangular transfers on every separated terminal basis. It cancels all faces of each terminal deletion, including special inputs. Adapting the bases bounds the outputs per incoming generator by $m(m+3)/2$ for every elliptic size $m\ge5$ in any characteristic. At size five this reduces thirty to twenty, possibly using more generators. [Signed paths](roadmap/RESIDUE-RETURNS.md) give simultaneous finite fillings for a family with shared exterior terms. Evaluations with only two entries above order $m-1$ cannot by themselves fill nonzero full-rank order-$m$ sums on an elliptic curve. **Open.** Generation for arbitrary primitive sources, elliptic vanishing and the full conjecture.

**Auxiliary flags on all faces, 28 December 2026.** [The simultaneous cone construction](roadmap/FLAG-OVERLAPS.md#2-one-choice-on-every-transported-intersection) cancels every interior face. With constant first columns all missing projections are units. On a cycle [each proper support](roadmap/FLAG-OVERLAPS.md#4-which-terminal-sums-vanish) of the terminal prefixes fills separately. Full support retains coefficient one. [Compatible covectors](roadmap/FLAG-OVERLAPS.md#6-a-sufficient-condition-with-varying-covectors) give a sufficient condition for that last term. **Open.** Produce a filling for every prescribed primitive. The elliptic case and full vanishing remain open.

**Exterior corrections and changes of tree, 28 December 2026.** [Repeated lifts](roadmap/EXTERIOR-EXCHANGE.md#1-what-repeated-lifts-can-recover) recover every difference at the common determinant. The [stable determinant map](roadmap/EXTERIOR-EXCHANGE.md#2-a-stable-determinant-map) and the [three column changes](roadmap/EXTERIOR-EXCHANGE.md#4-a-tree-exchange-in-three-column-changes) separate the full flag calculation from one local cut. The [short apex identity](roadmap/EXTERIOR-EXCHANGE.md#6-prescribing-one-output-and-keeping-every-side-face) expresses the remaining class by differences on shared faces. **Open.** Recover a combination with nonzero coefficient sum for each primitive by an identity on the actual chains.

**A single determinant for a whole source, 28 December 2026.** [Simultaneous interpolation](roadmap/COMMON-SOURCE.md#2-simultaneous-construction-and-pole-bound) moves every finite source to one fresh determinant in the unrestricted function model. The [recovery lemma](roadmap/COMMON-SOURCE.md#3-recovering-the-part-at-the-common-determinant) determines the chain at that determinant from the exterior kernel and forces its last deletion to vanish. Proving that the projected recovered tails cover every prescribed primitive remains open.

**Source factorization, 28 December 2026.** [The local generator theorem](roadmap/SOURCE-FACTORIZATION.md#2-local-generators-and-an-exterior-quotient) identifies the quotient by lift changes and augmented-list relations with an exterior power. [Matching cofactor data](roadmap/SOURCE-FACTORIZATION.md#4-a-source-formula-with-matching-cofactors) give $R=CA+HB$ on the whole indicated source. The [two stable boundary tests](roadmap/SOURCE-FACTORIZATION.md#5-encoding-the-actual-primitive-restriction) impose the primitive and weight conditions. **Open.** Factorization on arbitrary prescribed inputs, equivalently the [dual inclusion (9)](roadmap/SOURCE-FACTORIZATION.md#6-which-separating-functionals-can-survive).

**Representative transfers, 28 December 2026.** [The two panel equations](roadmap/FLAG-TRANSFERS.md#4-the-two-equations-and-their-separate-solutions) characterize simultaneous flag lifting after the intermediate deletions have been eliminated. [Translated gluing](roadmap/TRANSLATED-GLUING.md) proves generation for families with private exterior determinants and separated central rows, including loops with incompatible representatives. [RE2](roadmap/TRANSLATED-GLUING.md#5-a-four-cube-with-incompatible-representatives) fills 600 exterior rows and cancels all 60 shared rows. Existence for every prescribed primitive remains open.

The proof uses flags of actual function spaces before projecting to residue orbits. Paired lifts span the projection kernel subject to the internal panel equations. Balanced flags give a finite evaluation certificate after a deficient correction. The [scope in all weights](roadmap/FLAG-TRANSFERS.md#5-scope-and-necessity) uses the existing first-failure comparison. [Both partial solutions](roadmap/FLAG-TRANSFERS.md#7-both-partial-solutions-inside-the-elliptic-window) are available through order six. The residual can avoid every finite pencil test on one side at a time. Neither that comparison nor the finite replays establish universal solvability.

**Terminal flags, 28 December 2026.** [The flag equations](roadmap/TERMINAL-FLAGS.md) detect the full five-column quotient on general inputs and test any finite candidate family simultaneously. [RE2](roadmap/TERMINAL-FLAGS.md#4-a-filling-across-three-different-determinants) recovers a constructed 9,000-flag filling across three determinants with 600 exterior flags cancelled. **Open.** Existence of a sufficient family for every prescribed sum, elliptic vanishing and the full conjecture.

**Grid and array comparison, 28 December 2026.** [The contribution of the order-six kernel](roadmap/TERMINAL-GRIDS.md) to the five-column quotient is generated by the twenty-grid basis sums alone. They induce the thirty-term differential with a minus sign. [RE2 compares all 900 rows](roadmap/TERMINAL-GRIDS.md#6-exact-comparison) in one example. **Open.** Membership for every prescribed sum in the simultaneous image of $D_6$, the elliptic case and full vanishing.

**Elliptic grid equations, 28 December 2026.** [The order-six kernel](roadmap/GRID-BLOCKS.md) has explicit generators on general grids, including ties. [Order-five moves](roadmap/TWO-TOPS.md) leave at most two highest minors per quadruple. The [one-label test](roadmap/FIVE-SYMBOLS.md) reduces the remaining obstruction to a signed sum of five-column bases and their duals. [RE2](roadmap/GRID-BLOCKS.md#6-exact-checks) verifies 27 independent cancellations on 280 overlapping columns. **Open.** Simultaneous generation of the required order-five sums, elliptic vanishing and the full conjecture.

**Elliptic orders five and six, 27 December 2026.** [Strict descent](roadmap/STRICT-GRIDS.md) and [the iteration argument](roadmap/ITERATED-GRIDS.md) bring prescribed characteristic-zero elliptic targets down to order $n+1$. In signed degree four [the residual test](roadmap/FIVE-SIX-GRIDS.md) can use height-five targets and height-six moves, retaining all exterior rows of both orders. [RE2 reconstructs](roadmap/FIVE-SIX-GRIDS.md#3-twenty-grids-with-simultaneous-exterior-cancellation) a 20-grid filling of 1,680 full-field rows, cancelling all 360 order-six rows. **Open.** Generation for arbitrary prepared targets, elliptic vanishing and the full conjecture.

**Determinant generation, 27 December 2026.** [The rectangular construction](roadmap/DETERMINANT-LINKS.md) fills every prescribed simultaneous cycle on all rows incident to any preassigned finite set of determinants. It includes exterior rows there. The exact [RE2 replay](roadmap/DETERMINANT-LINKS.md#5-exact-example-at-the-first-remaining-order) cancels 636 extra rows on two selected determinants but leaves 2,688 elsewhere. Independently, [height descent](roadmap/ELLIPTIC-HEIGHT.md) and [complementary cones](roadmap/DUAL-CONES.md) reduce the global elliptic test to full-field rows of height at least five with no constant vector on either side. **Open.** One finite filling satisfying all surviving rows, the elliptic case and full field vanishing.

**Two terminating repairs, 27 December 2026.** [The cone construction](roadmap/PAIRED-STARS.md#1-a-cone-specific-to-each-tuple) works with different two-dimensional spaces of minor functions on different rows. [Polynomial descent](roadmap/PAIRED-STARS.md#4-sufficiency-over-a-polynomial-subring) works for arbitrary degrees in one parameter, even if only the collected target uses it. Both work across weights. In characteristic zero [joint repair](roadmap/PAIRED-STARS.md#7-a-simultaneous-projection-on-the-entire-equation) allows different polynomial parameters on different rows and mixtures of the two families. RE2 checks a nonzero odd cycle crossing two product pencils, with 32 target rows and 128 exterior rows. The unrestricted repair remains open.

**Stable flag duality, 27 December 2026.** [The tensor flag comparison](roadmap/STAR-DUALITY.md) reduces all weights to one mixed boundary equation, removing the separate vector homology test. On odd elliptic pure inputs [the Gale-even component always fills](roadmap/STAR-DUALITY.md#6-the-elliptic-sign-and-a-terminating-partial-filling). The remaining equation uses only rank-three six-tuples with specified signs. Matching one opposite pair of minors eliminates a row. RE2 checks 1,800 target and 360 exterior rows. The remaining sign and the general conjecture are open.

**Star kernel and elliptic repair, 27 December 2026.** [Complementary minors](roadmap/STAR-KERNEL.md) identify the rank-two star kernel modulo projections with relative group homology. [Odd elliptic vector cycles fill](roadmap/STAR-KERNEL.md#3-odd-elliptic-vector-cycles-always-fill) in degree four. This leaves [one simultaneous equation on quadruples](roadmap/STAR-KERNEL.md#4-which-relative-generators-can-enter-the-repair). [Finite descent](roadmap/STAR-KERNEL.md#5-a-terminating-descent-with-determinant-labels) solves it for compatible determinant labels across changing bases. RE2 checks a 450-row repair with 90 exterior rows and a [448-row example with incompatible frames](roadmap/STAR-KERNEL.md#8-overlapping-lists-and-the-obstruction-before-forgetting-labels). Arbitrary elliptic inputs and full vanishing remain open.

**A rank-two test in every genus, 27 December 2026.** [Two markings](roadmap/RANK-TWO.md) reduce universal primitive detection to signed lists of functions and two-by-two minors. [Shared rank-two configurations](roadmap/RANK-TWO.md#5-shared-rank-two-configurations-in-any-genus) admit an explicit solution. [Six moves are optimal](roadmap/RANK-TWO.md#7-a-sharp-minimum-outside-the-shared-family) on a 150-row elliptic target outside that family. The two checked fillings cancel 15 and 1,590 exterior rows. The general equation remains open.

**Shared elliptic faces, 27 December 2026.** [The torus comparison](roadmap/TORUS-CYCLES.md) removes the wedge test for primitive detection in all genera. [Simultaneous generation](roadmap/SHARED-FACES.md) holds when the collected deletion uses the shared faces of a general list of functions. The original columns need no common representatives. Seven determinants give a six-dimensional joint kernel on 105 faces. Unrestricted existence remains open.

**A common elliptic determinant, 27 December 2026.** [The simplex construction](roadmap/COLUMN-POOL.md) fills all terminal cycles on arbitrarily many jointly general columns at one high determinant. It allows complete overlap. The seven-column calculation has 105 middle coordinates and a six-dimensional kernel. Unrestricted primitive generation is open.

**Elliptic terminal complex, 27 December 2026.** [The outgoing differential](roadmap/TERMINAL-DIFFERENTIAL.md) kills all generally prepared group inputs. [Exactness on one general incoming support](roadmap/TERMINAL-DIFFERENTIAL.md#6-exactness-on-every-general-incoming-support) extends to certain overlapping unions. Two checked rank-five supports give a 55-column test of rank 53. Generation for arbitrary primitive cycles remains open.

**A small pole window, 27 December 2026.** [The group-boundary argument](roadmap/POLE-WINDOW.md) reduces the universal test in positive genus to degree-$mg$ targets and residual moves through $(m+1)g$. Preparatory poles can be larger. At elliptic rank five only five-point deletions and the thirty-row relations are needed in the residual test. Generating every prescribed sum remains open.

**Comparing pole reductions, 27 December 2026.** [The signed comparison](roadmap/COMPARING-LIFTS.md) removes poles above $(m+1)g$ from fillings of low targets by general balanced moves. In genus one the residual families are degree-$m$ deletions and [order-$m+1$ relations](roadmap/COMPARING-LIFTS.md#4-genus-one-and-the-last-order). Existence of such fillings is open.

**Single-degree targets, 27 December 2026.** [Simultaneous descent](roadmap/SIMULTANEOUS-DESCENT.md) reduces every coloured group target to determinants with exactly $mg$ zeros for positive genus $g$ and rank $m$. In genus one at rank five a [thirty-row family](roadmap/SIMULTANEOUS-DESCENT.md#6-sharp-fillings-one-order-higher) requires and admits pole order six. Filling arbitrary resulting group sums is open.

**Projective determinant descent, 27 December 2026.** [The line comparison](roadmap/PROJECTIVE-SYMBOLS.md) permits independent column scalings in the all-weight test. [A terminating reduction](roadmap/PROJECTIVE-SYMBOLS.md#4-every-deficient-array-is-a-sum-of-evaluations) removes every rank-deficient row. Full-rank arrays in a common pencil also admit descent. The unrestricted full-rank equations remain open.

**Determinant symbols, 27 December 2026.** [Two moves on functions](roadmap/DETERMINANT-SYMBOLS.md) detect the rank obstruction in every weight. [Bounded equivariant chains](roadmap/BOUNDED-BAR.md) bound the pole orders of targets and certificates by genus and rank. Deletion reduces to cycles and exterior powers at each determinant. The simultaneous evaluation step remains open.

**Trace-fibre fillings, 27 December 2026.** [The signed box proof](roadmap/TRACE-FIBRES.md) fills one- and two-value trace boxes at every pole order, including repeated zeros and mixtures under the shared-edge condition. This settles the unipotent family with distinct residual roots. Every exterior row cancels. A bounded example requires multiple hyperbolic labels in one pair. Arbitrary bounded targets and all-weight vanishing remain open.

**Bounded rank-two relations, 27 December 2026.** [The two-sided pole test](roadmap/BOUNDED-RELATIONS.md) covers every pointed positive-genus curve over $\overline{\mathbb Q}$. Vanishing of a given primitive is equivalent to a certificate with commutator orders at most $32g+18$, including the diagonal allowance. At genus one the cube bound is 50. Existence for all inputs remains open.

**Independent line twists, 27 December 2026.** [The universal two-row test](roadmap/PICARD-FLAGS.md) remains equivalent after identifying lower flags up to degree-zero twists, chosen separately at each match. Upper rows can also be identified. This allows arbitrary auxiliary lines. A five-centre calculation still leaves exterior equations. Universal solvability is open.

**Uniform elliptic generation, 27 December 2026.** [The short frame construction](roadmap/UNIFORM-GENERATION.md) represents every class of $H_1(\mathcal K)$ using commutator pole orders at most 42. Single trace orders are at most 16 and at most 11 on the collected square target. Filling these representatives above order four remains open.

**Large single traces, 27 December 2026.** [The pair reflection formula](roadmap/HIGH-TRACES.md) gives square fillings whenever every matched single trace has pole order at least the sum of the two commutator orders minus three. For unrestricted inputs with maximum commutator order $d$, the remaining single labels have order at most $2d-4$. This leaves a cube equation, with no known general solution.

**Mixed quartics, 27 December 2026.** [The shared-edge proof](roadmap/MIXED-QUARTICS.md) fills the odd projection of every elliptic edge cycle with commutator pole orders at most four, including arbitrary mixtures and unbounded single trace degrees. This kills its primitive image under the rank-two comparison. Generation by such representatives and universal filling remain open.

**Flag incidences, 27 December 2026.** [Counting the two evaluations](roadmap/FLAG-INCIDENCE.md) gives exactly $(n+1)(2g-1)$ marked incidences per lower row of the free upper test for $g\ge1$. There is one per step on elliptic curves. At a split elliptic vertex a link construction leaves only type-zero equations. The Encabulator checks the full exterior residual. Cancellation at other vertices remains open.

**Quartic lattices, 27 December 2026.** [The signed nerve calculation](roadmap/QUARTIC-LATTICES.md) supplies square fillings for the single-parameter quartic case. Together with [two elliptic fibres](roadmap/QUARTIC-FIBRES.md) this kills the primitive image for mixtures of the two semisimple reductions at commutator pole order exactly four. Arbitrary mixtures with other pairs and the universal filling theorem remain open.

**Two elliptic fibres, 27 December 2026.** The [edge homotopy](roadmap/QUARTIC-FIBRES.md) handles commutator pole order four when all three traces descend to the elliptic $x$-line, including the case with two nonconstant diagonal entries. It fills the odd part using at most 80 squares per retained edge. Other trace fields and the universal filling problem remain open.

**Low commutators, 27 December 2026.** [The edge equation](roadmap/LOW-COMMUTATORS.md) holds for arbitrary pairs with commutator pole order at most three on positive-genus curves over $\overline{\mathbb Q}$. The proof permits shared labels and unbounded individual trace poles. A reduction to these pairs is open.

**One flag at two places, 27 December 2026.** The [flag construction](roadmap/FLAG-CUT.md) gives an equivalent all-weight test with one horizontal type set. Degree four admits a rank-nine triangle target or rank-seven graph cycles in a prescribed range. The existence of simultaneous fillings remains open.

**Four directions, 26 December 2026.** In the [elliptic unipotent family](roadmap/FOUR-PATTERNS.md) with pole order at most four the primitive image vanishes, including for repeated marks and multiple branch zeros. The proof uses the actual centralizer and elliptic inversion. General pairs and all-weight coverage remain open.

**Translated boxes, 26 December 2026.** The [unipotent reduction](roadmap/TRANSLATED-BOXES.md) now allows arbitrarily many directions under a condition on box intersections. It covers generic elliptic data in that family. An abstract four-direction pattern misses two dimensions. Its translation subgroup is excluded for elliptic data with simple branch zeros. General vanishing remains open.

**Matrix loops, 26 December 2026.** For curve fields over $\overline{\mathbb Q}$ the weight-two obstruction in degree zero has an [edge presentation](roadmap/MATRIX-LOOPS.md) using noncommuting pairs modulo diagonal classes. [One elliptic family](roadmap/MATRIX-BOX.md) admits a terminating square reduction on its entire fixed set. Generation by such families remains open.

**Additive flags, 26 December 2026.** The [universal test](roadmap/ADDITIVE-FLAGS.md) needs only indecomposable chamber columns and two sets of rows in consecutive ranks. On the elliptic input [graph cycles](roadmap/ACTIVE-CUBES.md) give an additive rank-six bound of $O_z(q_v^4)$ for a fixed representative. The ordinary rank-six cost and the [required upper estimates](roadmap/EXECUTION.md) remain open.

**Puncture transfer, 26 December 2026.** A [bounded chain map](roadmap/PUNCTURE-TRANSFER.md) takes a product of buildings to one building. For each projected elliptic input a finite comparison fixes $m$ punctures. Its stabilized orbit in rank $4m+1$ bounds over geometric reductions at cost $O_z(q_v^4)$. This uses [absolute tree cycles](roadmap/PUNCTURE-TRANSFER.md#4-an-absolute-bound-on-the-trees) and the rank-two comparison. The bound is still polynomial. A uniform bound, or $o(\log\log p)$ along a subsequence, remains open.

**Two fixed types, 26 December 2026.** The [rank-48 test](roadmap/ANCHOR-PAIRS.md) needs just 100 pairs of type patterns. Two separate primitives match seven of the sixteen face positions. After further repetition the remaining equation uses only rectangles and is independent of those choices. The [simulation](roadmap/anchor_pairs.py) checks simultaneous orbits in a finite model. The geometric rectangle equation is open.

**Double boundaries, 26 December 2026.** [Forgetting flags](roadmap/DOUBLE-BOUNDARIES.md) preserves the required second homology after eightfold repetition. The elliptic test becomes membership in a matrix of at most sixteen terms per column in rank 48. In higher degrees one can restrict both filling indices to at least three. The [finite replay](roadmap/double_boundaries.py) checks the chains. Membership for general geometric inputs remains open.

**Two punctures, 26 December 2026.** The [product calculation](roadmap/TWO-PUNCTURES.md) puts the elliptic test on triangle pairs. One equation uses tetrahedra times triangle cycles. In every weight the middle component of a comparison gives an equivalent filling test with both degrees at least two. The [finite example](roadmap/two_punctures.py) shows why the two separate boundary identities alone do not supply a filling. The geometric equations remain open.

**Moving the line, 26 December 2026.** A [single twist](roadmap/GENERIC-LINE.md) removes every stabilized flag through the stable elliptic source vertex. In rank six a general suspension leaves exactly five distinct simple panels per flag in the bundle quotient. Varying the general insertion direction alone cannot eliminate them. The [replay](roadmap/panel_orbits.py) tests two apartments with split bottom bundles. Filling the residual cycle remains open.

**Exterior powers, 26 December 2026.** The [projectors](roadmap/EXTERIOR-MAPS.md) test every group cycle without a primitive witness. The [lattice intervals](roadmap/LATTICE-INTERVALS.md) give explicit chain maps and bounded-width replacement below top dimension. On a pointed double cover over $\overline{\mathbb Q}$ ramified at the puncture, the degree-four test uses just the two signs. In the elliptic case [one stable vertex](roadmap/OPPOSITE-PANELS.md) cancels the prescribed part of the stabilized chain at sharp local cost. The other panels remain.

**Fixed boundaries.** The [projective-line relation](roadmap/FOUR-MARKS.md) removes both the four-mark and three-mark obstructions. For each fixed finite set $T$, restricting every cube to at most two marks in $T$ induces an isomorphism on fourth homology. The proof transports one torus relation and varies a single parameter to recover the constant units. The [four-column replay](roadmap/four_marks.py) checks the finite example. There is no assertion of vanishing of the restricted homology.

**Moving marks, 26 December 2026.** The [semilocal calculation](roadmap/MOVE-MARKS.md) reduces a four-cycle to at most one mark per cube in any prescribed finite set. With the rank-two comparison the [Jacobian construction](roadmap/MOVE-MARKS.md#6-moving-all-marks-at-once-through-the-jacobian) avoids the whole set at a cost bounded independently of it. The comparison chain has the difference of two cycles as boundary. Vanishing would require a filling of one cycle. The [chamber graph](roadmap/DISCRIMINANT.md) tests the other elliptic approach. A forest contributes zero, and a nonzero edge requires infinite-dimensional orbit span under each indicated additive subgroup.

**Generation in weight two.** The [interpolation identity](roadmap/GENERATION.md#5-the-interpolation-identity-with-the-curve-term-retained) keeps the curve correction and yields generation over arbitrary fields by transfers of classes from curves and simply connected varieties with ample canonical bundle. The higher-weight extension assumes the stated lower-weight vanishings. The source groups remain to be treated.

**Exact matrix size, 26 December 2026.** A first failure of weight $q$ in $K$-degree $n\ge 2q$ must have [a nonzero top cycle in size $n+1$](roadmap/FIRST-ORBIT.md). Derived base change along rank removes constants and excludes all smaller sizes. Its stabilization in size $n+2$ would have [large fillings](roadmap/COFINAL-FILLINGS.md) on every specialization of an explicit sequence. Finding $o(\log M)$ support along a subsequence for each primitive input is equivalent to full vanishing. This upper estimate is open.

**Geometric restrictions.** In dimension at least two a first failure in transcendence degree can be carried to [a simply connected model with ample canonical bundle](roadmap/DIAGONAL.md#7-synchronizing-the-fibres-in-characteristic-zero) in the same dimension. The proof compares several Albanese fibres, matching their contributions by convolution in characteristic zero. In positive characteristic a [single Frobenius correspondence](roadmap/DIAGONAL.md#4-an-explicit-correspondence-when-the-weight-is-at-least-the-dimension) suffices to test each surface in every weight. Weight two through motivic degree one holds on [all powers of one genus-two curve](roadmap/ABELIAN-TYPE.md) over $\overline{\mathbb F}_p$. The wider abelian-type assertion depends on the preprint input specified there.

**Elliptic restrictions.** The odd prism map factors through [simultaneous top cycles](roadmap/FIRST-ORBIT.md#5-what-the-elliptic-prisms-must-carry), killing contributions from virtually isotropic-subspace-preserving groups. [Private points and shared faces](roadmap/PRIVATE-POINTS.md) give further sufficient cases of the simple-list test. The general odd primitive image and mixed-sign cancellations remain open.

**New reductions, 26 December 2026.** The [one-point calculation](roadmap/ONE-POINT.md) descends the entire Gram matrix and leaves a relation among degree-three classes with two different lattice completions. The primitive image of the associated conjugation prisms is open. In the cubical approach [cyclic pencils](roadmap/CYCLIC-EXTENSION.md) can be removed modulo full boundaries under the comparison assumptions. The [derivative period](roadmap/DERIVATIVE-LIFTS.md) vanishes on actual switch errors, allowing a terminating reduction to lists of distinct points. This leaves generation by the reduced rectangles and simultaneous filling.

In characteristic $p$, [partial Frobenius](roadmap/FROBENIUS-PRODUCTS.md) gives all weights on products of two curves over $\overline{\mathbb F}_p$ and weight two for arbitrarily many factors with Jacobians split into elliptic curves up to isogeny. It does not cover arbitrary finite extensions. In each characteristic the [dilation criterion](roadmap/PRIMITIVE-LAWS.md) gives an injective operator $\sigma-2$ with cokernel of dimension zero or countably infinite. The universal finite dimension bound is unproved.

**Cyclic cubic pencil, 26 December 2026.** For triples on the orbit pencil of a fixed automorphism of order three, [the Fourier proof](roadmap/HESSIAN.md) gives quartic generation for torsion of every order. A quotient by diagonal translations makes the divisions well-defined. The bound is $\lfloor N^8/24\rfloor$ for $N$ divisible by three and killing every input point. For nontorsion entries an explicit finite difference of the chain bounds by the same matrix identities. Injectivity of that operator on finite chains does not imply cancellation in the quotient.

    .venv/bin/python -B roadmap/elliptic_hessian.py

**Finite lifts and the all-weight bound, 26 December 2026.** [The comparison loop](roadmap/FINITE-LIFT.md) realizes every mixed tensor by symmetric rectangle corrections. Its residual rank is 17 on 18 columns. Varying two evaluation points gives arbitrary algebraic multiplicative classes. The corrected input always bounds with unrestricted labels, and its remaining terms reduce to differences at a double point in a common cubic system. Replacement by degree-two fillings modulo rectangles and the separate closed-lift problem remain. The [five-torsion classification](roadmap/TORSION-REDUCTION.md) gives quartic generation for that support, with 12 independent lifts for the nine-row case.

The [single-prime reduction](roadmap/TRANSLATE-BOUND.md) shows that failure of rational vanishing forces a nonzero additive square-zero law on a simple abelian variety. Each list of $n$ jointly generic inputs then has relative rank $n$. Nilpotence controls products only. [A tensor test](roadmap/TRANSLATE-BOUND.md#7-a-tensor-bound-with-identical-witnesses-on-both-sides) exhibits the difference. Under the product comparison, $n^2$ evaluations of one ambient filling would be independent modulo closed chains and the one-cut subcomplex for a nonzero law. [Alternating cubical chains](roadmap/TRANSLATE-CHAINS.md) reduce a first failure to geometrically unsplit supports under the comparison there. The computed rank increases vanish on the product families in weights three and four. Neither argument establishes the universal upper bound.

    .venv/bin/python -B roadmap/elliptic_lift.py --engine
    .venv/bin/python -B roadmap/elliptic_torsion.py --classify --engine
    .venv/bin/python -B roadmap/translate_chains.py --engine

**Descent on complete triples, 26 December 2026.** The [new proof](roadmap/FIBRE-ENERGY.md) reduces a finite input in the intersection of the two kernels directly modulo quartics. In one integral grading the remaining energy is below $2\cdot10^{11}$. The 594 boxes in the arithmetic proof describe unbounded sets of grades. All 586 nonempty regular graphs have spanning trees. The extreme-pair step uses 240 switches of rank 39, a finite incidence identity and cones that cancel both new ends. The [residual prescription](roadmap/RESIDUAL-GRADES.md) includes noncyclic pencils with triple fibres. Every torsion input still meets the terminal bound.

For [closed lifts](roadmap/LOW-SWITCHES.md) a separate finite reduction moves every term to rank three over any prescribed finite span. It introduces new labels. [Degree-two interpolation](roadmap/FINITE-COMPANIONS.md) describes the finite first test and exhibits a nonzero rectangle tensor. The [cap triangles](roadmap/CAP-RELATIONS.md) leave at most seven local generators. Neither elliptic generation nor the [all-weight test](roadmap/CLOSURE.md) follows.

    .venv/bin/python -B roadmap/elliptic_energy.py --engine
    .venv/bin/python -B roadmap/elliptic_rank.py
    python3 -IB roadmap/elliptic_caps.py

**Companions and high switches, 26 December 2026.** The [moving theorem](roadmap/COMPANIONS.md) solves the marked errors on any finite list, protecting previously cleared classes. Its iteration gives all quartic coefficients with finite contributions at each pair class. A finite total sum is still required. For finite closed lifts [all sufficiently high exceptions](roadmap/HIGH-SWITCHES.md) reduce by whole quartics and changes of lift, using [large-axis fillings](roadmap/PRISM-DESCENT.md), [simultaneous grade choices](roadmap/SPLIT-GRADES.md) and [four directions](roadmap/FOUR-DIRECTIONS.md). The [solve](roadmap/evidence/peak-switch/solve.json) prescribes a single leading switch with 134 coefficients, with ranks 496 and 511 before and after the 15 leading rows. The low part can still have infinitely many geometric labels available. Beyond quartics the [defect-four presentation](roadmap/EXTRA-BOUNDARIES.md) leaves at most three cap differences per four-cell orbit. Both vanishing questions remain open.

    .venv/bin/python -B roadmap/elliptic_peak.py
    .venv/bin/python -B roadmap/elliptic_cones.py
    .venv/bin/python -B roadmap/elliptic_prism.py

**Nonuniform markings, 26 December 2026.** The [formal switch kernel](roadmap/MARKED-PAIRS.md#3-the-span-of-all-changes-of-lift) has 501 independent one-row triangles in 540 coordinates, with incidence rank 39. The [certificate](roadmap/evidence/marked-pairs/gap.json) covers the rank calculation. For actual inputs one must still express a particular sum of stars by companion differences. [A simultaneous filling of every fixed lift is false](roadmap/PAIR-COMPLEX.md#5-a-nonzero-obstruction-for-a-fixed-choice-of-switch-lift). The volume can be cancelled without changing the output. For a lift closed on marked pairs the [height reduction](roadmap/BALANCED.md) uses at most three quartics per regular top term after averaging and [six prisms](roadmap/FRESH-LABELS.md) per isolated exceptional term under the separation hypothesis. The other exceptional terms and the contribution of [higher boundaries](roadmap/FIFTH-DEFECT.md) are unresolved.

    .venv/bin/python -B roadmap/elliptic_marked.py --engine
    .venv/bin/python -B roadmap/elliptic_balance.py --engine

**Uniform markings, 26 December 2026.** [An integer identity](roadmap/QUARTIC-SWITCH.md#7-why-uniform-markings-cannot-work) reconstructs the $+3$ and $-3$ switch components from centred one- and two-row sums. Imposing uniformity at each triple kills every nonzero input. Require cancellation across triples instead.

    .venv/bin/python -B roadmap/elliptic_moments.py --engine

**Quartic generation, 26 December 2026.** For every elliptic curve over the algebraic numbers the [five-term construction](roadmap/QUARTIC-FOUR.md) suffices when each complete triple is contained in a translate of $E[3]$ or $E[4]$. The three-torsion kernel is zero. On four-torsion only $j=0,237276/625,1728$ have supported quartets. The kernel dimensions are respectively 2, 2 and 0. [Four geometric lifts](roadmap/evidence/quartic-four/lifts.json) cancel every auxiliary row. The [certificate](roadmap/evidence/quartic-four/gap.json) gives combined ranks 162 and 4 in dimension 166.

    .venv/bin/python -B roadmap/elliptic_three.py --engine
    .venv/bin/python -B roadmap/elliptic_quartic.py --engine

[Five singularities of a plane quintic](roadmap/QUINTIC.md) give the five pencils. Generation is equivalent to a simultaneous marked cancellation. [Link fillings](roadmap/PAIR-LINK.md) allow any finite list of pair classes to be excluded from a lift satisfying the marked-pair equations. Existence of such a lift and global compatibility are open in general. The [lower image proof](roadmap/LOW-IMAGE.md) identifies the quotient by **all** higher boundaries with the absolute group subject to the geometric comparisons.

**Across pencils, 26 December 2026.** The [formal switch graph](roadmap/SWITCHES.md) has 1,080 odd incidences modulo translation. The [certificate](roadmap/evidence/pencil-switch/gap.json) gives ranks 174 and 906, leaving zero gap when both vertex conditions hold. The even calculation leaves 36. A specialization argument covers repeated points in fibres. Every relative cycle [lifts in this quotient](roadmap/LOWER-LIFT.md) by vanishing of the odd third homology at defect at most two. The [volume argument](roadmap/VOLUME.md) for absolute classes depends on [detection](roadmap/COINVARIANTS.md) and [family specialization](roadmap/FAMILY-QUOTIENT.md). The [quartic boundary](roadmap/QUARTIC-SWITCH.md) gives a five-term relation on four distinct fibres. Its unrestricted span has yet to be determined.

    .venv/bin/python -B roadmap/elliptic_switch.py --both --engine

**Beyond these solves.** The [triangle argument](roadmap/CYCLIC.md) treats arbitrary infinite cyclic support via translations. The [variation argument](roadmap/VARIATION.md) treats all defect-at-most-two inputs, including torsion, by specialization, alternating multilinearity and an augmentation-ideal calculation. These are draft arguments subject to the geometric comparisons. [Descent](roadmap/DESCENT.md) removes defect four one term at a time. A [common reflection](roadmap/SINGLETON.md) treats lifts of three-plus-one sums under the stated hypotheses. General defect-three cycles and the [all-weight bound](roadmap/CLOSURE.md#3-a-rank-test-that-reaches-every-weight) remain open.

    .venv/bin/python -B tests/test_plan.py

**Symplectic periods.** The [join construction](roadmap/JOINS.md) kills unipotent periods. The remaining [graph calculation](roadmap/PERIODS.md) can be carried out at levels invariant under elliptic inversion. On the example curve [two faithful characters](roadmap/PARITY.md) suffice, and the graph source and the kernel of its period map are both infinite dimensional at the indicated levels. The map from the transgression image to primitive weight two remains open. These arguments require review.

### 25.5 What remains

The [revised proof plan](roadmap/CLOSURE.md) reduces the relative defect-three search to evaluation lists and two fibre shapes. Independently, disjoint translates of genuine motivic classes give a rank test over every prime field. The plan proves the lower bound on rank growth modulo base classes. Constructing the upper bound needed for vanishing remains open.

For the weight-two target, OB-9 is (G3) in all degrees. The [plan's ladder](roadmap/PLAN.md#5-the-ladder) still requires work on these problems.

- **Review.** Check the finite group argument, the induction in arbitrary rank, the exceptional slice lift and the passage from (L) to field relations.
- **Degree descent.** Treat the remaining nonsplit cubics. For general split quartics the [partial move](roadmap/CUBIC.md#6-a-quartic-relation-and-its-remaining-terms) can leave two further quartics and one new irreducible quadratic factor.
- **Higher t-degree.** Test reduction from 3 to 2, then prove Gen₂ for arbitrary representatives with the specified residue support. Treat all prime degrees for (G3).
- **Track C.** Audit the rank exclusion and prove the simple-chamber estimate for the specified primitive cycles or kill the odd transgression after weight-two projection.

Beyond weight two, [VANISHING.md](roadmap/VANISHING.md) lays out the reduction of negative degrees to degree zero at higher weights. The proposed translation identity on higher Chow cycles and those higher-weight cases remain open.

### 25.6 A criterion for all weights

The [higher Chow reduction](roadmap/HORNER.md) of 26 December 2026 is a separate research proof subject to review. It gives an equivalent bound for rational Beilinson–Soulé vanishing over all fields. The bound is open.

Let $k=\mathbb Q$ or $\mathbb F_p$ and let $P$ be an irreducible nonunit Laurent polynomial in $d\ge1$ variables. Write $T_j=\mathbb G_m^j$ and $D=V(P)\subset T_d$. Choose $n\ge1$ by the construction in the proof. Then
$$
U_n(P)=\{(x,z)\in T_d\times T_n:\ z_1+\cdots+z_n=P(x)\}
$$
has a presentation as an affine space with hypersurfaces of degree at most two removed. The number of equations and dimensions are unbounded.

For $q>0$ the alternating part under permutations of the $z_i$ of the ambient torus group injects into the corresponding group on $U_n(P)$. Successive localization boundaries identify its cokernel with $CH^q(D,2q)_{\mathbb Q}$. Thus the remaining assertion is
$$
\dim_{\mathbb Q}CH^{q+n}(U_n(P),2q+n)_{\mathbb Q}^{\mathrm{sgn}}
\ \le\
\begin{cases}
1 & k=\mathbb Q\text{ and }q\text{ even},\\
0 & \text{otherwise}.
\end{cases}
$$
The ambient classes already give the reverse inequality. The challenge is to prove the upper bound independently of vanishing on $D$. The following check verifies the changes of variables and the binomial identity only.

~~~sh
.venv/bin/python -B roadmap/horner.py
~~~
