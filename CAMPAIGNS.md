# Campaign index

[Overview](README.md) · [Main research document](final-report.md) · [Campaigns 22–26](campaign22/PLAN.md) · [Plan for the full conjecture](roadmap/VANISHING.md) · [Run instructions](ENCABULATOR.md)

The project began with the [general conjecture](target.md). The current finite-correction question concerns rational weight two, degree zero in characteristic zero. The [report](final-report.md) records each stage in order. The table below points to the underlying arguments.

## Research history

| Campaign | Question and result | Where to check |
|---|---|---|
| 1 | Which field reductions and countermodels survive the first tests? Theorem A concerns weight two under purely transcendental extension. Theorem H reduces the characteristic-zero problem to a question about curves. Novelty is unverified. | [A](proofs/P1-theorem-A-weight-two.md) · [H](proofs/P2-theorem-H-curve-reduction.md) · [Exclusions](proofs/P3-exclusion-principles.md) · [Regulators](proofs/P5-stack-regulator-annihilation.md) |
| 2 | Can operator words or realizations detect the missing class? The search identifies a formal obstruction and a nilpotence statement. Read the Campaign 3 correction alongside it. | [Operator arguments](proofs/P6-campaign2-obstructions.md) · [Controls](proofs/P7-campaigns-A-F.md) · [Evidence](campaign2/) |
| 3 | Corrects the scope of SA-2 and builds exact cubical cycle tests. The elliptic search did not produce the required general class. | [Cycles](proofs/P8-campaign3-cycles.md) · [Lean](lean/BSLinear.lean) · [Source audit](campaign3/literature-audit.md) |
| [4](campaign4/README.md) | Integral fillings for a signed family over two elliptic function fields, with 13 rational controls. | [Geometric argument](campaign4/Vanishing.md) · [Lean identities](campaign4/Cone.lean) |
| [5](campaign5/README.md) | Reduces the question to closed triangle combinations. An example already requires new labels. | [Reduction](campaign5/Reduction.md) · [Lift](campaign5/Lift.lean) |
| [6](campaign6/README.md) | Identifies the projective obstruction. Treats two reciprocal pairs, one independent relation and a pruning rule. | [Comparison](campaign6/Comparison.md) · [Support](campaign6/Support.md) · [Pruning](campaign6/Pruning.md) |
| [7](campaign7/README.md) | Treats supports with up to three reciprocal pairs. | [Argument](campaign7/ThreePairs.md) · [Examples](campaign7/Examples.md) · [Bounds](campaign7/Bounds.md) |
| [8](campaign8/README.md) | Extends the argument to at most two independent algebraic constraints for arbitrary pair counts. | [Argument](campaign8/TwoConstraints.md) · [22 fillings](campaign8/witnesses.json) |
| [9](campaign9/README.md) | Treats two active binomial comparisons in part of the three-constraint case. An extra point repairs the genus-two example. | [Four pairs](campaign9/FourPairs.md) · [Bounds](campaign9/Bounds.md) |
| [10](campaign10/README.md) | Rewrites lifted boundaries using principal units. Records 9,786 moves across the pilot. | [Original strategy](campaign10/Plan.md) · [Pilot](campaign10/pilot/README.md) |
| [11](campaign11/README.md) | Gives 636 elimination rules spanning the kernels on 512 finite lists. | [Descent check](campaign11/descent.py) |
| [12](campaign12/README.md) | Narrows the smallest possible three-constraint failure to four through nine pairs under previous results. | [Bound](campaign12/Ten.md) · [Direct check](campaign12/direct_tri.py) |
| [13](campaign13/README.md) | Identifies the outstanding simultaneous endpoint question and covers a family without a support bound. | [Endpoints and field inputs](campaign13/Endpoints.md) |
| [14](campaign14/README.md) | Treats four nonalgebraic projective five-classes and gives a construction from an existing filling. | [Four words](campaign14/Four.md) · [Gluing](campaign14/Descent.md) · [Motion](campaign14/Motion.md) |
| [15](campaign15/README.md) | Treats five nonalgebraic classes and develops cuts and transport tests for longer chains. | [Five words](campaign15/Five.md) · [Cuts](campaign15/Cuts.md) · [Transport](campaign15/Transport.md) · [Grids](campaign15/Grids.md) |
| [16](campaign16/README.md) | Removes auxiliary classes with an algebraic face and defines the reduced boundary. | [Exact reduction](campaign16/Reduction.md) |
| [17](campaign17/README.md) | Treats up to five exceptional classes at arbitrary total length, subject to the field inputs. | [Five exceptions](campaign17/FiveExceptions.md) |
| [18](campaign18/Gluing.md) | Expresses compatibility conditions for gluing. Simultaneous consistency remains open. | [Atlas](campaign18/atlas.py) · [External checks](campaign18/external.py) |
| [19](campaign19/README.md) | Returns selected examples to their full signed boundaries and checks the abstract chain arithmetic. | [Full return](campaign19/return_check.py) · [Lean bridge](campaign19/Bridge.lean) |
| [20](campaign20/README.md) | Constrains six-exception failures to curves and treats closed parts with at most one short word. | [Six](campaign20/Six.md) · [Support bound](campaign20/Support.md) |
| [21](campaign21/README.md) | Treats closed exceptional parts of size six, seven active fields and six active fields with quadratic rows. General six-class configurations remain open. | [Short words](campaign21/Short.md) · [Seven](campaign21/Seven.md) · [Six](campaign21/SixFields.md) · [Translations](campaign21/Descent.md) |
| [22 · in progress](campaign22/README.md) | Proposes a weight-three criterion and checks a bounded enlargement, a minimum support and a parity witness. | [Pilot](campaign22/pilot/README.md) · [Follow-up](campaign22/search.py) · [Plan for 22–26](campaign22/PLAN.md) |
| [Roadmap · Phase 2](roadmap/README.md) | Maps the linear route, assesses Encabulator 2, finds the first 22-term relations at a genus-one prime, and machine-checks Step 2 in Lean. | [Main research document §24](final-report.md) · [Paper](paper/weight-two.pdf) · [Lean](lean/BeilinsonSoule/MixedTerms.lean) |
| [Plan · December 2026](roadmap/PLAN.md) | Proves KRS Remark 10.10 in residue characteristic 0, proves formal weight-2 homotopy invariance at t-degree ≤ 2, checks the Track C rank deduction, and closes weight 3 at t-degree ≤ 2 over F₃ and F₅. It separates the local and split steps and proposes a torus model for the latter. It proves local closure (L) for $\mathbb Z$. | [Specialization](roadmap/specialization/README.md) · [W2](roadmap/W2.md) · [Track C](roadmap/trackC.md) · [W3](roadmap/W3.md) · [§25](final-report.md#25-the-december-2026-plan-tracks-s-c-and-rungs-w2-and-w3) |
| 26 December 2026 | **Proved (L) for $\mathbb Z\times\mathbb Z/2$.** Induction on edge span expresses every finite rational cycle as a linear combination of local parts of valid instances of $E$. The all-rank extension below uses this as a base case. | [Proof](roadmap/L-Z-C2.md) · [Reducer](roadmap/w3_z_c2.py) · [Full plan](roadmap/VANISHING.md) |
| 26 December 2026 | **Disproved (S$_T$)** for $\mathbb Z$ and $\mathbb Z^r\times\mathbb Z/2$ with $r\ge1$. An integer functional pulled back from $\mathbb Z/4$ rules out generation by $E$ at one fixed centre. The earlier window test dropped exterior terms. | [Obstruction and correction](roadmap/SPLIT-OBSTRUCTION.md) · [Checker](roadmap/w3_obstruction.py) · [Campaign 23](campaign22/PLAN.md#23--derive-a-formal-split-fibre-rule) |
| 26 December 2026 | **Proved (S) for split quadratics over any field.** One unrestricted 22-term relation and even inversion reduce each symbol to degree at most one, including repeated fibres. W3₂ in characteristic other than two, restricted to translates of $E$, remains open. | [Split proof](roadmap/SPLIT.md) · [Checker](roadmap/w3_split.py) · [Campaign 23](campaign22/PLAN.md#23--derive-a-formal-split-fibre-rule) |
| 26 December 2026 | **Local closure for every abelian group except $C_3$.** The proof treats finite groups, inducts on free rank and removes the exceptional $C_3$ cycle in an infinite group. | [Finite case](roadmap/FINITE.md) · [Free rank](roadmap/LOCAL.md) · [Alternating witness](roadmap/WEDGE.md) · [Slice lift](roadmap/DEGREE-TWO.md) |
| 26 December 2026 | **Unrestricted (G3) through t-degree two over all fields.** Use Step A, local closure and (S), with a direct calculation over $\mathbb F_2$. The bound is on individual maps. Gen₂ remains open. | [Field proof](roadmap/DEGREE-TWO.md) · [Step A](roadmap/W3.md#3-reduction-to-a-local-problem-at-each-irreducible-quadratic) · [Certificate](roadmap/evidence/w3-deg2-F2/gap.json) |
| 26 December 2026 | **Split cubics over any field.** At most three unrestricted 22-term relations and even inversion reduce a split cubic to constants and split maps of degree at most two. General cubic and quartic descent remain open. | [Proof](roadmap/CUBIC.md) · [Checker](roadmap/w3_cubic.py) |
| 26 December 2026 | **Mixed cubics.** Closed degree-three inputs at prime level two reduce to lower terms and cubics with at most one pair. The last case has finite tests. [Reflection](roadmap/TRANSLATION.md) settles purely inseparable pairs. | [Two pairs](roadmap/TWO-PAIRS.md) · [One pair](roadmap/ONE-PAIR.md) |
| 26 December 2026 | **Four-fibre relations.** Prove quartic generation on translates of three- and four-torsion. Describe compatible markings, fill one distinguished link at a time and account for the translation terms subject to comparisons. | [Proof](roadmap/QUARTIC-FOUR.md) · [Certificate](roadmap/evidence/quartic-four/gap.json) · [Quintics](roadmap/QUINTIC.md) · [Links](roadmap/PAIR-LINK.md) · [Lower image](roadmap/LOW-IMAGE.md) |
| 26 December 2026 | **Across cubic pencils.** Certify the odd three-fibre switch calculation, fill the lower faces modulo translation and derive a five-term relation on four distinct fibres. General generation remains open. | [Switches](roadmap/SWITCHES.md) · [Certificate](roadmap/evidence/pencil-switch/gap.json) · [Lower lift](roadmap/LOWER-LIFT.md) · [Quartic relation](roadmap/QUARTIC-SWITCH.md) |
| 26 December 2026 | **Pencil fillings.** Fill the corrected cycle and all defect-two normal inputs on a 17-point progression. Give conditional extensions and reduce defect four to three. | [Five-chain](roadmap/PENCILS.md) · [Cyclic](roadmap/CYCLIC.md) · [Variation](roadmap/VARIATION.md) · [Descent](roadmap/DESCENT.md) · [Common reflection](roadmap/SINGLETON.md) |
| 26 December 2026 | **Odd replay audit.** Verify the complete cycle, restrict the defect-three search and give an all-weight rank test. Both universal problems remain open. | [Replay](roadmap/SUMS.md#5-from-the-certificate-to-the-full-cycle) · [Proof plan](roadmap/CLOSURE.md) |
| 26 December 2026 | **Elliptic four-cycles.** Derive a rank-two presentation and fill defect-two inputs with up to eight sums with pairwise nontorsion differences. The odd nine-sum test leaves a direction modulo these fillings. | [Trees](roadmap/TREES.md) · [Bounds](roadmap/TREE-BOUNDS.md) · [Defect](roadmap/DEFECT.md) · [Sums](roadmap/SUMS.md) · [Checker](roadmap/elliptic_sums.py) |
| 26 December 2026 | **Odd periods.** Reduce size-eight frame coinvariants to loops. Construct independent loops in the kernel on the test curve. The primitive image is unknown. | [Joins](roadmap/JOINS.md) · [Periods](roadmap/PERIODS.md) · [Symmetry](roadmap/PARITY.md) |
| 26 December 2026 | **Rank-six fillings.** Bound slopes, reduce support to simple chambers, give quantitative upper and lower bounds and check an apartment example. The uniform bound for primitive weight two remains open. | [Slopes](roadmap/HN.md) · [Simple chambers](roadmap/SPLIT-LOCUS.md) · [Bounds](roadmap/FILLINGS.md) · [Checker](roadmap/rank_six.py) |
| 26 December 2026 | **Limits of stabilization.** A Pontryagin square forces unbounded support. The symplectic frame complex isolates the remaining sign of a degree-four transgression. | [Square](roadmap/SQUARE.md) · [Frames](roadmap/FRAMES.md) · [Symplectic groups](roadmap/SYMPLECTIC.md) |
| 26 December 2026 | **Quadratic residue map.** Bounded correction, a presentation by moments and six points, matched quartics and the inverse by transfer. The two endomorphism tests remain open. | [Formula](roadmap/CUBE.md) · [Source](roadmap/CIRCLE.md) · [Quartics](roadmap/EXTENDED.md) · [Transfer](roadmap/TRANSGRESSION.md) |
| 26 December 2026 | **Rank and fields.** The elliptic argument isolates rank five with a rank-six filling problem. One quadratic extension per characteristic suffices in every weight. Both reductions leave a vanishing problem. | [Orbit](roadmap/ORBIT.md) · [Good reduction](roadmap/FINITE-ORBIT.md) · [Independent copies](roadmap/SWAP.md) |
| 26 December 2026 | **One-pair correction.** A six-term identity and exact correction criterion give a map from the minus part of configuration homology onto closed classes at one pair. This solves the one-pair step over every finite field. | [Cocycle](roadmap/SIX.md) · [Correction](roadmap/CORRECTION.md) · [Signs](roadmap/w3_six.py) |
| 26 December 2026 | **Relative comparison and support.** In characteristic zero with function degree at most three, the residue support is confined to the input fibres in the absence of cyclic cubic primes. A separate bound treats cyclic cubics. Subject to the cited comparisons. | [Comparison](roadmap/RELATIVE.md) · [Quadratics](roadmap/PURITY3.md) · [Cubics](roadmap/CUBICPRIME.md) |
| 26 December 2026 | **Full conjecture.** A reduction to a bound on alternating higher Chow classes on smooth rational affine opens over prime fields. The bound remains open. | [Criterion](roadmap/HORNER.md) · [Symbolic checks](roadmap/horner.py) |

The new proofs are research drafts subject to review.

## Reading the evidence

- **Pair counts and class counts differ.** Reciprocal pairs count labels in the triangle picture. An exceptional class is a signed five-point class with no algebraic four-face, counted after collection. An active field carries a nonzero collected triangle chain from those exceptional terms. Closure of the whole chain can still involve auxiliary terms.
- **The field inputs matter.** The relevant comparison, transfer and specialization assumptions are tracked in [Campaign 13](campaign13/Endpoints.md#4-field-input-and-audit-boundary). Several later arguments depend on them.
- **Historical corrections matter.** The initial statement about $\mathbb Q(t)$ was corrected in [P0](proofs/P0-Qt-positive-control.md). For SA-2, use the [Campaign 3 correction](proofs/P8-campaign3-cycles.md). Campaign 4 records the [rational control encoding correction](campaign4/README.md).
- **Formal verification has a scope.** The [abstract Lean models](lean/), [cone](campaign4/Cone.lean), [triangle](campaign6/Triangle.lean) and [bridge](campaign19/Bridge.lean) each prove specific implications or identities. Imported geometric hypotheses still require proof or citation. Exact finite models and individual geometric chains do not determine the full motivic group.
- **The early registry is historical.** [Claims](claims.json), [obstructions](obstruction-registry.json), [dependencies](dependency-graph.md), [known results](known-results.md), [sources](literature.md) and [research log](research-log.md) document the initial work. Later findings live in campaign notes and the cumulative report.

## Reproduction

Run from the root with assertions enabled. Use each campaign's instructions for its Python, Lean, C++ or Singular dependencies. The links preserve the original versions and evidence conventions.

| Scope | Entry point |
|---|---|
| Current checks | [Read-only verifier and setup](ENCABULATOR.md#run-now) |
| 1–3 | `python3 -IB tests/audit_claims.py`, `python3 -IB tests/test_workspace.py`, `python3 -IB tests/test_campaign2.py`, `python3 -IB tests/test_campaign3.py`. The [original generator](run_all.sh) rewrites outputs and has optional longer searches. |
| 4 | [Reproduction and Singular controls](campaign4/README.md#reproduction) |
| 5–9 | Run `sh campaignN/check.sh` separately for each number from 5 through 9. |
| 10–13 | `sh campaign13/check.sh` includes the principal-unit pilot and Lean descent checks. |
| 14–15 | `sh campaign14/check.sh` and `sh campaign15/check.sh` |
| 16–19 | `sh campaign19/check.sh` with [additional options](campaign19/README.md#reproduction) |
| 20–21 | `sh campaign20/check.sh` and `sh campaign21/check.sh`. For a shorter Campaign 21 check, run `python3 -B campaign21/recheck21.py`. |
| 22 | `python3 -B verify.py --enumerate` for full pilot replay. [Native regeneration](ENCABULATOR.md#regenerate-the-pilot) rewrites the JSON evidence. |
| Local closure for $\mathbb Z\times\mathbb Z/2$ | [Setup](HANDOVER.md#5-set-up-and-check-everything) · `.venv/bin/python -B roadmap/w3_z_c2.py check 60 --repo .` and `.venv/bin/python -B roadmap/w3_z_c2.py window 10 --repo .` |
| Single-centre split obstruction | `.venv/bin/python -B roadmap/w3_obstruction.py` |
| Unrestricted split quadratic reduction | `.venv/bin/python -B roadmap/w3_split.py` |
| Finite groups and the exceptional field $\mathbb F_2$ | `.venv/bin/python -B roadmap/w3_finite.py` and `.venv/bin/python -B roadmap/w3deg2.py field 2` |
| Unit intervals and the three-direction witness | `.venv/bin/python -B roadmap/w3_unit.py` and `.venv/bin/python -B roadmap/w3_wedge.py` |
| Split cubics | `.venv/bin/python -B roadmap/w3_cubic.py` |
| Higher Chow criterion, substitutions and binomial identity only | `.venv/bin/python -B roadmap/horner.py` |

The original project notes record RE2 revision `c2c7ebc` for the early experiments. The new pilot uses [a451445](https://github.com/HMarcusWH/Riemann-Encabulator-2/tree/a451445f641d75728bd57e2e3af860cc90af2eb2). The [early call records](experiments/engine-calls.json) preserve the original inputs.
