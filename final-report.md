# Beilinson–Soulé · Main research document

[Overview](README.md) · [Campaign index](CAMPAIGNS.md) · [Latest experiment](campaign22/README.md) · [Plan for Campaigns 22–26](campaign22/PLAN.md) · [Roadmap](roadmap/README.md) · [Status paper](paper/weight-two.pdf)

This is the project's main research document. It records everything established so far, what each result depends on, and what remains open. §27 has the newest work: curve-specific lists, where the first genus-dependent behaviour appears. Next steps are in [roadmap Phase 2, item 4](roadmap/README.md#phase-2--the-first-open-prime-milestone-m1). §26 covers growing the anti-invariant lists, and why lists generic in $f$ cannot see the curve. §25 has the rank-free test and σ-descent, which correct the reading of Phase 2. §24 covers the roadmap, the Encabulator assessment, Phase 2 at a genus-one prime, and the Lean proof of Step 2.

### Status at a glance

| Kind | Result | Where |
|---|---|---|
| Open | Rational Beilinson–Soulé, including weight 2, degree 0, characteristic 0 | §7, §24.7 |
| Machine-checked (Lean + Mathlib) | Step 2 of the Campaign 22 reduction: mixed terms cannot hide a condition | §24.4 |
| Machine-checked (Lean + Mathlib) | σ-descent: closedness of symbols in $R(x^2)$ is the same over $R(x^2)$ and $R(x)$ | §25.2 |
| Machine-checked (core Lean) | Skeletons of Theorems A and H, a consistency model and the countermodel X4 | §3 (E5) |
| Proved, pending novelty review | Theorem A (weight 2 for purely transcendental extensions), Theorem H (reduction to h¹ of curves), exclusion principles X1–X6 | §5 |
| Proved modulo [KRS](https://arxiv.org/abs/2606.23863) | Weight-2 BS in characteristic 0 ⇔ the linear generation statement (G3) for all $n$ | §24.1 |
| Certified computation | Campaign 22 pilot; Phase 2 lists (σ-fixed, so they test a split prime of $R(x^2)$, §25.2); anti-invariant lists up to 13,653 symbols, where 22-term relations become essential (44 odd directions at $p$). A certified gap of 2 is an artefact: it appears identically at genus-0 controls, and near-instance completion fills it. Curve-specific lists on $y^3-y$ (up to 18,879 symbols): certified gaps survive four completion steps ($2\to5$), while a matched genus-0 control keeps gap 0. Certificates in [`roadmap/evidence/`](roadmap/evidence/) | §23–§27 |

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
  prime type (§24);
- σ-descent (§25), with its linear-algebra core in Lean. It shows that the Phase 2 lists never reached
  the genus-one residue field: every symbol in them is a function of $x^2$, and over $\mathbb Q(y)(x^2)$
  the prime is split. The first lists that can reach that field are the anti-invariant ones in §25.3.
  Their gap is 0 as well, using three-term relations only.
- Larger anti-invariant lists (§26), with every rank from the Encabulator core through a sparse streaming
  front end. In them 22-term relations are essential, and after near-instance completion the gap is
  exactly 0. These lists are generic in $f$, so they cannot see the curve either (§26.3). A test that can
  needs curve-specific seeds; the first ones add no gap.
- Curve-specific lists (§27). At round 2 on $y^3-y$, certified gaps survive iterated near-instance
  completion and grow ($2\to5$), while a matched genus-0 control keeps gap 0 under the same procedure.
  This is the first genus-dependent behaviour in the project. It is a statement about a bounded
  completion procedure, not an obstruction (§27.4).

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
| OB-10 | KRS Remark 10.10: the specialisation-at-zero map respects the 22-term relation. A finite case analysis; it would split $H^1\Gamma_3(F)\to H^1\Gamma_3(F(t))$ |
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

> **Correction (§25).** Every symbol in these lists, and in the independent and prescribed lists below, is a function of $x^2$. Over $\mathbb Q(y)(x^2)$, $p=x^2-f$ is a degree-one prime with residue field $\mathbb Q(y)$, and by σ-descent the closed directions are the same over both fields. So these computations test a split prime, not the genus-one residue field. They are correct as computations, but they are not evidence about OB-1.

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

- **OB-9.** A uniform rewriting rule, well-founded in a degree order, that puts every closed combination at every prime into $V_0+\mathcal R$, allowing temporary new primes. This is a Milnor-type theorem for the formal weight-3 complex. It is equivalent to the conjecture, and no finite computation replaces it. The computations suggest what it must do at a genus-one prime: produce three-term orbits and 22-term relations whose $1+abc$ factor is harmless. The genus-≥1 factors of $1+abc$ in §24.3 are not an obstacle: they have the form $x^2-g(y)$, a split prime of $\mathbb Q(y)(x^2)$ (§25.1). The obstacle, if there is one, lies in the anti-invariant part (§25.3).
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

## 25. The rank-free test and σ-descent

Throughout, $R=\mathbb Q(y)$, $L=R(x)$, $p=x^2-f(y)$ with $f$ not a square, $\sigma:x\mapsto -x$, and $X=x^2$, so $L^\sigma=R(X)$.

### 25.1 The rank-free test

For any $u\in\mathbb Q[y]$,

$$
t_u=\frac{p}{(x-u)(x+u)},\qquad 1-t_u=\frac{f-u^2}{(x-u)(x+u)} ,
$$

and $f-u^2$ is free of $x$, a constant of $R$. So $t_u$ is a symbol touching $p$ for **every** $u$. No rational point of $E:x^2=f(y)$ is used. [`rank_free.py`](roadmap/rank_free.py) runs the Phase 2 search from these seeds, admitting only factors that are free of $x$, linear in $x$, or $p$. It uses three curves: $y^3+7$ (no affine rational points), $y^3-y$ (rank 0) and $y^3+17$ (rank 2).

- **No instances.** With 6 values $u=my+k$ there are 30 seeds and 210 candidates. Each curve gives 0 instances and 720 near-instances.
- **One kind of blocker.** Every near-instance is blocked by a new prime of degree 2 in $x$, of genus 1, 2 or 3. On $y^3-y$, all 720 blockers are σ-stable, of the form $x^2-g(y)$.
- **Generic check.** With $f,u_1,u_2,u_3$ indeterminates, each of the 216 orbit choices of three seeds produces 3 or 4 new primes. None produces split primes only.

### 25.2 σ-descent

**Lemma (σ-descent).** For $q$ monic irreducible in $R[X]$, write $q(x^2)=\prod Q^{e_Q}$ in $R[x]$. Distinct $q$ have disjoint sets of factors, and every $e_Q\ge1$. For $g\in L^\sigma$ this gives $D_xg=\iota(D_Xg)$ with $\iota(e_q)=\sum_{Q\mid q}e_Q\,e_Q$, and hence $J_x=(\iota\wedge\iota\otimes\iota)\,J_X$ on symbols from $L^\sigma$. Because $\iota$ has disjoint supports and nonzero weights, its tensor cube is injective. So **a combination of symbols from $L^\sigma$ is closed over $L$ if and only if it is closed over $L^\sigma$.**

The linear-algebra core is machine-checked: [`lean/BeilinsonSoule/EvenReduction.lean`](lean/BeilinsonSoule/EvenReduction.lean), `closed_iff_closed_below`. The factorisation of $q(x^2)$ enters only as named hypotheses. `lake build` passes; the axioms are `propext`, `Classical.choice` and `Quot.sound`.

**Consequences.**
- Over $L^\sigma$, $p=X-f$ has degree one, and its summand $K_4^{(2)}(R)/K_4^{(2)}(R)$ in KRS Thm 10.9(i) is zero. So does every σ-stable prime $x^2-g(y)$.
- [`anti_invariant.py`](roadmap/anti_invariant.py) finds that **every key of every Phase 2 list is σ-fixed**: 405/405 (instances), 186/186 (independent), 474/474 (union). The reason is structural: the seeds $\ell\ell'/(D^2p)$ pair each secant with its mirror, and the 22-term arguments are rational in $a,b,c$.
- **Conclusion.** Phase 2 measured (G3) at split primes of $\mathbb Q(y)(X)$. Its gap-0 results are correct, but they are evidence about the split case only. The genus-≥1 blockers of §24.3 and §25.1 are split primes there.

**What the genus-one field can contribute.** By transfer for the degree-2 extension $\mathbb Q(E)/\mathbb Q(y)$, the σ-invariant part of $K_4^{(2)}(\mathbb Q(E))_{\mathbb Q}$ is $K_4^{(2)}(\mathbb Q(y))_{\mathbb Q}=0$ (Thm 10.8 and Borel). Only the anti-invariant part can obstruct, and it is the contribution of $h^1(E)$, as in Theorem H (§5). $\sigma$ commutes with $J$, fixes $V_0$ and maps relations to relations. So $\ker J$ and $V_0+\mathcal R$ both split into $\pm$ parts. The informative test is on the $-$ part, spanned by $[g]-[\sigma g]$ for symbols $g$ **not** fixed by σ.

### 25.3 The anti-invariant test

**Odd seeds.** For $u,v\in\mathbb Q[y]$ with $u+v\ne0$,

$$
s_{u,v}=\frac{p}{(x-u)(x-v)},\qquad 1-s_{u,v}=\frac{f+uv-(u+v)x}{(x-u)(x-v)} .
$$

Here $\sigma s_{u,v}=s_{-u,-v}$ is a different symbol, and again no rational point is used.

**Method.** [`odd_test.py`](roadmap/odd_test.py) builds the σ-stable lists "seeds" and "seeds + round-1 solved symbols $b=(U-1)/(a-1)$". Admissible factors are those free of $x$, linear in $x$, or $p$. The script measures:
- the anti-invariant closed space $\ker J^-$, on columns $e_g-e_{\sigma g}$;
- the anti-symmetrised relations;
- the directions needing $p$ and their span by three-term relations and by all relations;
- the full gap.

All ranks come from the Encabulator core (`re2-rank`).

| Curve | $u$ values | Keys | Swapped pairs | Odd closed | Odd relations | Needing $p$ | Three-term | All | Odd gap | Full gap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $y^3+7$, seeds | 5 | 60 | 30 | 10 | 10 | 10 | 10 | 10 | 0 | — |
| $y^3+7$, + round 1 | 4 | 393 | 189 | 59 | 59 | 25 | 25 | 25 | 0 | — |
| $y^3-y$, + round 1 | 4 | 393 | 189 | 59 | 59 | 25 | 25 | 25 | 0 | 0 |

**Findings.**
- Every anti-invariant closed direction is a combination of relations, and three-term relations already suffice.
- No 22-term instance with odd arguments was found. Generically ($f$ and the $u$'s indeterminate), none of the 216 orbit choices of three odd seeds gives an instance whose new primes are all split. The concrete backward search was not run beyond $u=3$ because of its cost.
- **This is the first test in the project that can see $K_4^{(2)}(\mathbb Q(E))^-$, and it is small.** At this size the odd closed directions are three-term orbits. The next step is richer odd lists: higher-degree $u$, and products of odd seeds with σ-fixed symbols. Those should reach a regime where three-term relations no longer suffice, and should find 22-term instances with odd arguments.

### 25.4 Reproduce

~~~sh
.venv/bin/python -B roadmap/rank_free.py torsion
.venv/bin/python -B roadmap/anti_invariant.py 3 4
.venv/bin/python -B roadmap/odd_test.py torsion --u 4 --cand
.venv/bin/python -B roadmap/odd_test.py seven --u 5
cd lean && lake build && cd ..
~~~

## 26. Growing the anti-invariant lists

### 26.1 Tooling: everything at full size through the Encabulator core

- **`re2-srank`** ([`roadmap/re2/src/bin/re2-srank.rs`](roadmap/re2/src/bin/re2-srank.rs)) streams sparse rows into Encabulator 2's integer-lattice `SolutionModule`. The swapped pairs are the columns, at most 4,096, so memory is $O(\text{pairs}^2)$ however many rows there are. Every run also checks the module's soundness witness on every row. Ranks are taken modulo $2^{61}-1$ and $10^9+7$, and the larger one is kept. Each is a lower bound on the rational rank, so **a reported gap is an upper bound and a reported gap of 0 is exact**. Every relation is also checked exactly to lie in $\ker J$.
- **Relation enumeration** ([`odd_grow.py`](roadmap/odd_grow.py)). The 22-term graph $\{(a,b):1+(a-1)b\in E\}$ is found with a random linear hash of divisors, using $D(1-U)=D(1-a)+D(b)$. Every argument of a candidate triple is a monomial in $a,b,c,U,W$, so it is pre-tested by hash. Every hit is confirmed exactly. On a 1,140-symbol list the output is **identical** to `pilot.relations` (190 three-term, 2 twenty-two), and the run takes 1.4 s instead of 55 s.
- **Exact certificates** ([`odd_certify.py`](roadmap/odd_certify.py)). The script takes kernels of $J^-$ and $S^-$ modulo $2^{61}-1$ and lifts them by rational reconstruction. It then verifies over $\mathbb Q$ that $J^-v_i=0$, that each $w_j$ kills every relation row, and that $\det(w_j\cdot v_i)\ne0$. This gives gap ≥ $g$. With the modular upper bound, the gap is exactly $g$.
- **Enlargement** ([`odd_enlarge.py`](roadmap/odd_enlarge.py)) uses near-instance completion. It takes the 22-term triples through the support of the certified vectors whose $U,V,W$ are already in the list. If at most 2 arguments are missing and they are admissible symbols, it adds them. It then tests whether each certified vector lies in the span of the enlarged relations.

### 26.2 Results

Odd seeds are $s_{u,v}=p/((x-u)(x-v))$, $u,v$ from $\{0,\pm1,\pm2,\pm y\}$, followed by rounds of solving $b=(w-1)/(a-1)$. All lists are σ-stable. Admissible factors are those free of $x$, linear in $x$, or $p$.

| List ($x^2=y^3-y$) | Symbols | Pairs | Odd closed | Relations | Gap | Needing $p$ | Three-term | All | 22-term (at $p$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $u$ from 5 values, round 1 | 1,140 | 276 | 87 | 87 | 0 | 36 | 36 | 36 | 2 (0) |
| 7 values, round 1 | 4,608 | 1,134 | 367 | 367 | 0 | 144 | 144 | 144 | 2 (0) |
| 5 values, round 2 | 4,614 | 1,140 | 392 | 390 | **2 (certified)** | 142 | 127 | 140 | 56 (50) |
| … + near-instance completion | 5,244 | 1,297 | 485 | 485 | **0** | 179 | 135 | **179** | 174 (146) |
| curve-adapted seeds, round 2 | 13,653 | 3,365 | 1,178 | 1,176 | 2 (certified) | — | — | — | — |

- **Three-term relations stop being enough at round 2.** After completion, 44 of the 179 odd directions needing $p$ are spanned only through 22-term relations, and all 179 are spanned. This is the first list in the project where the 22-term relation is essential in the anti-invariant part, and its gap is exactly 0.
- **The certified gap of 2 is a finite-list artefact.** It appears identically for $f=y$, a rational residue field, and $f=-y^2-1$, a pointless conic. In both, $K_4^{(2)}$ of the residue field is known to vanish. Near-instance completion fills it, identically on the curve and on the control. Both certified vectors lie in the span of the enlarged relations. This is exact: they remain closed, and the enlarged gap is exactly 0.

### 26.3 Why these lists cannot yet see the curve (f-genericity)

For seeds with constant or linear $u,v$, **every** measurement is identical for $f=y^3-y$, $y^3+7$, $y^3+17$ and $y$: the same list size, ranks, gap and certificate support. The reason:
- $J$ uses divisors in $x$ over $R=\mathbb Q(y)$, so factorisations of $x$-free polynomials are invisible to it.
- The $x$-dependent factors, such as $x-\frac{f+uv}{u+v}$, coincide only in ways that hold for an indeterminate $f$.
- Such a list is therefore a specialisation of one over $\mathbb Q(y,f)$. There the residue field of $x^2-f$ is $\mathbb Q(y,\sqrt f)$, which is rational, so the list cannot detect $K_4^{(2)}(\mathbb Q(E))$.

**To see $E$, a list must contain $f$-specific coincidences.** The first such construction is [`odd_grow.adapted_pairs`](roadmap/odd_grow.py). It uses $(u-w)(v-w)=w^2-f$ with $g=u-w$ a divisor of $w^2-f$ in $\mathbb Q[y]$. Then $1-s_{u,v}=(u+v)(w-x)/((x-u)(x-v))$, and every such seed shares the letter $x-w$. Which divisors exist depends on the curve: for $w=0$ on $y^3-y$ they come from the 2-torsion points.

On the curve-adapted list (last row of the table), the gap is again 2, with the same support sizes (29 and 20 pairs) as on the genus-0 controls. The curve-specific seeds add about 2,000 pairs and no gap. The enlargement test was not run on this list: it is near the 4,096-column cap.

### 26.4 Reproduce

~~~sh
cargo build --release --offline --manifest-path roadmap/re2/Cargo.toml
.venv/bin/python -B roadmap/odd_grow.py torsion --u 4 --rounds 2
.venv/bin/python -B roadmap/odd_certify.py torsion --u 4 --rounds 2 --out cert.json
.venv/bin/python -u -B roadmap/odd_enlarge.py cert.json --u 4 --rounds 2 --near 2
.venv/bin/python -B roadmap/odd_certify.py line --u 4 --rounds 2
.venv/bin/python -B roadmap/odd_certify.py torsion --u 2 --w 3 --rounds 2
~~~

## 27. Curve-specific anti-invariant lists

§26.3 showed that lists built from constant or linear $u,v$ are generic in $f$, so they cannot see $E$. This section builds lists that are specific to the curve, and compares them with genus-0 controls built the same way.

### 27.1 Construction and controls

**Seeds from rational points** ([`odd_grow.point_pairs`](roadmap/odd_grow.py)). For a rational point $P$ and a slope $m$, put $w=m(y-y_P)+x_P$. For every factorisation $w^2-f=g\,h$ in $\mathbb Q[y]$ with **both** $g$ and $h$ non-constant, put $u=w+g$ and $v=w+h$. Then $1-s_{u,v}=(u+v)(w-x)/((x-u)(x-v))$, so the seed shares the letter $x-w$. Such factorisations exist because $P$ lies on the curve, and they fail for an indeterminate $f$. The lists are these seeds, closed under σ and the anharmonic orbit, followed by rounds of solving.

**Controls.**
- **Genus-0 cubics.** The nodal cubic $x^2=y^2(y+1)$ and the cuspidal cubic $x^2=y^3$ have the same degree as $E$ and many rational points. Their residue fields are rational, so $K_4^{(2)}$ of the residue field is 0. A *matched* control uses the same number of distinct seeds: 3 points and 2 slopes on the nodal cubic give 12, as on $y^3-y$.
- **Generic twin** (`--twin`). The same $(u,v)$, computed from the curve, but with the prime $x^2-z$ for an indeterminate $z$. This breaks every coincidence that depends on $f$.

**Certificates at full size** ([`odd_certify.py`](roadmap/odd_certify.py)). Above about 2,000 swapped pairs, `SolutionModule` (O(cols²) per row) is too slow, and above 4,096 it refuses. So kernels and ranks come from FLINT `nmod_mat`, filled sparsely; every certificate is still verified exactly over $\mathbb Q$. The certifier also reports the counts localised at $p$. On a 4,614-symbol list they agree exactly with the core-based ones (142 / 127 / 140).

### 27.2 Round 1: gap 0 everywhere

| Curve | Genus | Symbols | Pairs | Odd closed | Relations | Gap | Needing $p$ | Three-term | All | 22-term |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $y^3+17$ (rank 2) | 1 | 9,732 | 2,374 | 780 | 780 | 0 | 272 | 272 | 272 | 0 |
| $y^3-y$ (rank 0) | 1 | 3,495 | 837 | 273 | 273 | 0 | 96 | 96 | 96 | 9 |
| nodal | 0 | 9,384 | 2,304 | 756 | 756 | 0 | — | — | — | — |
| cuspidal | 0 | 11,826 | 2,905 | 956 | 956 | 0 | — | — | — | — |
| twin of $y^3+17$ / nodal | — | 9,120 | 2,256 | 736 | 736 | 0 | — | — | — | — |
| twin of $y^3-y$ | — | 2,862 | 702 | 225 | 225 | 0 | — | — | — | — |

The curve-specific closed directions are real: the curve adds 44 (for $y^3+17$) and 48 (for $y^3-y$) beyond the twin, against 20 for the nodal control. The relations span all of them. At this size three-term relations suffice.

### 27.3 Round 2 and iterated completion

| List | Symbols | Pairs | Odd closed | Relations | Gap | Needing $p$ | Three-term | All | 22-term |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $y^3-y$, round 2 | 17,847 | 4,413 | 1,523 | 1,521 | **2** | — | — | — | — |
| its twin, round 2 | 4,698 | 1,161 | 378 | 378 | 0 | — | — | — | — |
| matched nodal control, round 2 | 12,402 | 3,060 | 1,032 | 1,032 | 0 | — | — | — | — |
| $y^3-y$, completion 1 | 18,213 | 4,491 | 1,573 | 1,572 | 1 | 594 | 522 | 593 | 258 |
| completion 2 | 18,429 | 4,542 | 1,614 | 1,611 | 3 | 618 | 529 | 616 | 380 |
| completion 3 | 18,663 | 4,591 | 1,648 | 1,645 | 3 | 627 | 531 | 625 | 442 |
| completion 4 | 18,879 | 4,640 | 1,682 | 1,677 | 5 | 637 | 533 | 633 | 528 |
| nodal control, completions 1–4 | 12,570 → 12,822 | 3,098 → 3,151 | 1,056 → 1,090 | equal | 0, 0, 0, 0 | 332 → 339 | 305 → 306 | 332 → 339 | 84 → 152 |

Every gap in the table is certified exactly: the closed vectors are verified in $\ker J^-$ over $\mathbb Q$, and the functionals are verified to kill every relation, with a nonzero pairing determinant. The upper bound comes from the modular ranks.
- **Completion on $y^3-y$** ([`odd_enlarge.py`](roadmap/odd_enlarge.py) `--iterate`, at most 2 missing arguments, hash-prefiltered):
  - Completion 1 spans both round-2 vectors, and completion 2 spans the vector from completion 1 (both checked modulo $2^{61}-1$).
  - From completion 3 on it **fails**: none of the three vectors from completion 2 is spanned after completion 3. Two of them, with supports 44 and 49 pairs, survive completion 4 unchanged.
  - The gap goes $2\to1\to3\to3\to5$. The 22-term relation is essential throughout: three-term relations span 533 of the 637 directions at $p$, and 22-term relations bring that to 633.
- **Nodal control under the same procedure.** Its round-2 list has no gap, so each step completes around 27 random pairs from its 22-term region at $p$ (`--random-support 27 --keep-going`). Its gap stays 0 for four iterations, and each completion adds fewer symbols (168, 168, 60, 24): the genus-0 list saturates.
- **$y^3-y$ under the same symmetric procedure** (random support whenever the gap is 0). Its first random step leaves the round-2 gap alone: gap 2 on 17,901 symbols, the same two vectors. From then on it reproduces the targeted run one step later: gap 1 (18,225 symbols, 595 of 596 at $p$), then gap 3 (18,441 symbols, 618 of 620 at $p$), with the same certified supports (67, 72 and 78 pairs) as completion 2 of the targeted run. Iteration 4 was cut off by a worker restart, so no result is reported for it. Its list (18,441 symbols) and the iteration-3 certificate were saved, but are not part of the stored evidence; the targeted run covers the same ground.

### 27.4 Reading

**What is established.**
- On a genus-one prime there are certified anti-invariant gaps on lists of about 18,000 symbols built from the curve's rational points.
- A bounded completion procedure does not fill them: at most 2 missing arguments, through triples whose $U,V,W$ are already in the list, iterated four times. The gap grows.
- On a genus-0 cubic with the same number of seeds, the same procedure keeps the gap at 0 and saturates.
- Lists that are generic in $f$ never showed this: every gap they had also appeared at genus 0 and filled in one step (§26).

**What is not established.**
- **Not an obstruction.** Beilinson–Soulé predicts that some larger enlargement spans these vectors. The procedure is narrow, and it is unknown how many missing arguments, or which 22-term instances with $a,b,c$ outside the list, a spanning relation needs.
- **The lists are not perfectly matched.** The $y^3-y$ lists have about 1.5 times as many symbols and 3 to 4 times as many 22-term relations as the nodal control. The gap growth may track the density of near-instances rather than the genus.

**Next.**
1. Complete the persistent vectors with 3 or more missing arguments.
2. Run a backward 22-term search through their support, with $b$ and $c$ solved and not required to be in the list.
3. Scale the nodal control (more points) until its 22-term density matches.
4. Compute the residue at $p$ of a persistent vector, to see whether its anti-invariant part is nonzero.

### 27.5 Reproduce

~~~sh
.venv/bin/python -u -B roadmap/odd_certify.py torsion --u 0 --points 4 --slopes 2 --rounds 1
.venv/bin/python -u -B roadmap/odd_certify.py torsion --u 0 --points 4 --slopes 2 --rounds 1 --twin
.venv/bin/python -u -B roadmap/odd_certify.py torsion --u 0 --points 4 --slopes 2 --rounds 2 --out cs_torsion_r2.json
.venv/bin/python -u -B roadmap/odd_certify.py nodal --u 0 --points 3 --slopes 2 --rounds 2
.venv/bin/python -u -B roadmap/odd_enlarge.py cs_torsion_r2.json --u 0 --points 4 --slopes 2 --rounds 2 --near 2 --iterate 4
.venv/bin/python -u -B roadmap/odd_enlarge.py nodal --u 0 --points 3 --slopes 2 --rounds 2 --near 2 --iterate 4 --random-support 27 --keep-going
~~~

The round-2 runs on $y^3-y$ take about 15 minutes per certificate and about 8 GB of memory.

**Stored certificates.** The certificates of §26–27 are in [`roadmap/evidence/`](roadmap/evidence/), one file per list, with every stage. The completion of $y^3-y$ is in `torsion_points_r2_completion.json.gz`, and the nodal control in `nodal_points_r2_control.json.gz`. `sh roadmap/check.sh` re-verifies them over $\mathbb Q$ without recomputing any kernel, and `--full` also recomputes the modular upper bounds. To continue the completion, pass the file to `odd_enlarge.py` ([roadmap §8](roadmap/README.md#8-files-evidence-and-checks)).
