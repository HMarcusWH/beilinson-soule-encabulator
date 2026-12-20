# Beilinson–Soulé vanishing: research workspace

**Target:** rational Beilinson–Soulé vanishing for fields: H^p(F,Q(q)) = 0 for p ≤ 0, q > 0.

**Outcome:** the conjecture is **not** proved. Start with [`final-report.md`](final-report.md).

## Latest work

[Campaign 21](campaign21/README.md) gives conditional arguments for all
[closed exceptional parts of size six](campaign21/Short.md), [seven
active fields](campaign21/Seven.md) and the [degree-two case at six
active fields](campaign21/SixFields.md). It also gives an
[arbitrary-support test using translations](campaign21/Descent.md).
The general six-exception case and universal correction remain open.

[Campaign 20](campaign20/README.md) reduces a possible six-exception
failure to a curve. Its conditional argument covers a closed exceptional
part with at least five ordinary words. It also gives an
[arbitrary-length bound](campaign20/Support.md) on the transcendence
degree needed for generators. Universal correction remains open.

[Campaigns 16–19](campaign19/README.md) give an [exact reduced
presentation](campaign16/Reduction.md) and a computer-assisted argument
for review for [up to five classes without an algebraic face](campaign17/FiveExceptions.md)
at arbitrary total length, under the stated field inputs. [The arbitrary
support problem](campaign18/Gluing.md) remains open, starting with
general six-class circuits in the reduced presentation.

[Campaign 15](campaign15/README.md) gives computer-assisted arguments
for review for [up to five nonalgebraic projective five-classes](campaign15/Five.md)
and, with additional field inputs, [arbitrary lengths with at most four
classes lacking an algebraic face](campaign15/Grids.md). A [cut with at
most three residual rows](campaign15/Cuts.md) gives a strict reduction
when each side has at least two nonalgebraic classes.
[Matching projectivities](campaign15/Transport.md) give further sufficient
conditions without a size bound. Universal finite correction remains open.

[Campaign 14](campaign14/README.md) addresses split quadratics with distinct
simple endpoint values. The [four-word argument](campaign14/Four.md)
covers cycles with at most **four nonalgebraic projected five-classes**
under the rational-field result. [Gluing](campaign14/Descent.md) covers
longer sums, including those with at most three words lacking an algebraic
face. [The direct construction](campaign14/Motion.md) turns any six-chain
filling into correction words with at most three moving points each.
The universal existence of those fillings remains open.

[Campaigns 10–13](campaign13/README.md) give 636 verified descent rules on
512 complete finite support kernels. The [new support bound](campaign12/Ten.md)
narrows a smallest height-three failure to **4–9 pairs** under the earlier
results. The [two-endpoint argument](campaign13/Endpoints.md)
handles a family of arbitrary support size under the field comparison.
[New four- and five-pair calculations](campaign12/README.md) include a
genus-three model with no active binomial from the tested atlas. The
unresolved case is finite descent for combinations of split quadratics
with distinct simple endpoint values. The universal statement remains open.

[Campaign 9](campaign9/README.md) studies **three independent algebraic constraints**.
The [support bound](campaign9/Bounds.md) narrows a smallest counterexample
at this height to **4–10 reciprocal pairs**. For four pairs of transcendence
degree one the [argument](campaign9/FourPairs.md) covers two active binomial
equations whose exponent rows span a saturated rank-two lattice, with an
arbitrary third constraint. The [worked example](campaign9/FourPairs.md#a-genus-two-example)
shows why a correction can require a new point. The full case remains open.

[Campaign 8](campaign8/README.md) gives a [computer-assisted argument](campaign8/TwoConstraints.md)
for finite corrections with **at most two independent algebraic constraints**
in characteristic zero, for any number of reciprocal pairs. It covers the
four-to-eight-pair range left by Campaign 7. The [22 explicit fillings](campaign8/witnesses.json)
can be [checked directly](campaign8/verify.py). The smallest remaining case
has four pairs and transcendence degree one. The argument relies on the
earlier field comparison and remains open to mathematical review.

[Campaign 7](campaign7/README.md) gives a [computer-assisted argument](campaign7/ThreePairs.md)
for finite corrections on **every support of up to three reciprocal pairs** in
characteristic zero. The [examples](campaign7/Examples.md) include four
larger supports, with a separate check of two
explicit corrections. The [bounds](campaign7/Bounds.md) reduce the two-constraint
problem to the range addressed by Campaign 8.
The universal assertion remains open.

[Campaign 6](campaign6/README.md) studies the missing finite-correction theorem.
The [support argument](campaign6/Support.md) covers every triangle input with
at most two reciprocal pairs, and larger supports with at most one independent
algebraic relation. The [pruning lemma](campaign6/Pruning.md) removes further
pairs of high relative degree. A ten-label genus-one test also passes. The
[comparison](campaign6/Comparison.md) explains why the unrestricted assertion
would settle rational weight-two, degree-zero vanishing.

[Campaign 5](campaign5/README.md) proposes a reduction of arbitrary rational
weight-two, degree-zero classes over characteristic-zero fields to finite projective
matching problems. The [argument for review](campaign5/Reduction.md) reduces the
remaining inputs to certain closed combinations of triangles. The full spaces
on two nine-point elliptic configurations admit fillings. A separate seven-point
example requires additional labels. No general repair theorem has been proved.

[Campaign 4](campaign4/README.md) constructs integral fillings for a signed family over
both elliptic function fields. It solves the 13 rational-symbol controls and reconstructs
six earlier and four fresh graph boundaries. [The proof note](campaign4/Vanishing.md)
distinguishes the formal identities from the geometric arguments. The reduction of
arbitrary closed classes to these families remains open.

## Headline results

- **Theorem A.** Weight-2 vanishing passes to every purely transcendental extension, and descends to
  finite subfields. Example: all geometrically unirational function fields over number fields satisfy
  weight-2 BS. See `proofs/P1-theorem-A-weight-two.md`.
- **Theorem H.** In characteristic 0, BS ⇔ Hom(M₁(C),Q(q)[p]) = 0 for all curves C over all finitely
  generated fields (q ≥ 2, p ≤ 0). The first open case is weight 2 for curves of genus ≥ 1 over number
  fields, e.g. K_4(E)_Q^{(2)} for E/Q. See `proofs/P2-theorem-H-curve-reduction.md`.
- **Exclusion principles X1–X5.** Finite coefficients, the formal Adams/λ-structure, divisibility
  weakenings of Bass, and the structural dévissage inputs each provably cannot close the gap. See
  `proofs/P3-exclusion-principles.md`.
- **Campaign 2** (`campaign2/`, `proofs/P6`, `proofs/P7`, `rounds/round-8-*`):
  - baseline replay with identical hashes;
  - typed operator library;
  - quotient families, word search, strategy grid and word-sum identities;
  - Campaign A–F controls and the adaptive exclusion loop.

  New: Prop SA (no word can detect α), Prop K (α⊗α = 0 for even p, which is nilpotence only),
  weight separation (X7), localization closure (X8), and OB-10. The conjecture is still not proved.
- **Campaign 3** (`campaign3/`, `proofs/P8`, `campaign3/literature-audit.md`):
  - **correction:** Campaign 2's SA-2 wording ("operators only give trivial control") was false.
    The corrected SA-2 and SA\* are proved in Lean (`lean/BSLinear.lean`, no axioms).
  - countermodel-guided relation synthesis: the controls close, and OB-1 closes only through
    circular injectivity relations;
  - an exact cubical higher Chow engine (Singular): the K₂(Q) control reaches explicit verified
    boundaries for frozen and holdout targets, plus symbolic Totaro formulas (rediscovery);
  - on E/Q, actual admissible cycles in z²(E,4) and z²(E,5) with ∂∂ = 0, but no closed target was
    found (OB-11).

  Highest level on the target: 1. BS is still open.
- **Stacked engine campaign** (`stack/`, `proofs/P5`): Lemma R (regulator annihilation) and X6. The stack reaches a fixed point: α is never forced except under circular links.
- **Correction.** Q(t) *does* satisfy BS. The earlier assessment in this session was wrong. See
  `proofs/P0-Qt-positive-control.md`.

The novelty of A and H is **unverified**. Several standard inputs are cited without verified theorem
numbers; `tests/audit_claims.py` lists them for each claim.

## Layout

| Path | Contents |
|---|---|
| `target.md`, `literature.md`, `known-results.md`, `dependency-graph.md` | Normalization, sources with quotations, known cases, dependency graph |
| `claims.json` | 77 claims, each with status, hypotheses, dependencies, artifact, scope and limitations |
| `obstruction-registry.json` | OB-1 … OB-12 |
| [campaign6/](campaign6/README.md) | Triangle reduction, symbolic support theorem, independent checks and genus-one corrections |
| [campaign5/](campaign5/README.md) | Semilocal reduction, projective orbit tests, finite extension search and Lean correction criterion |
| [campaign4/](campaign4/README.md) | Integral fillings, face reconstruction, Lean proofs and Encabulator replays |
| `campaign3/` | Campaign 3: SA controls and Encabulator records, relation synthesis, K₂ and E cycle labs, certificates, literature audit |
| `rounds/` | Six research rounds |
| `research-log.md` | Chronological log, including errors found and fixed |
| `proofs/` | P0–P7 |
| `campaign2/` | every campaign-2 problem, certificate, replay and the round table (generated) |
| `lean/` | `BSSkeleton.lean` (Theorems A and H, abstract), `BSCountermodel.lean` (consistency model and countermodel) |
| `adapters/` | `devissage.py` (rule fixpoint and frontier), `coniveau.py` (E₁ support calculus), `campaign2.py` (campaign-2 orchestrator and exclusion loop), `qlin.py` (exact linear diagnostics), `typed_ops.py` (typed operator registry) |
| `experiments/` | Adapter outputs; `engine-calls.json` (every encabulator call with inputs and outputs) |
| `certificates/` | Lean axiom report |
| `counterexamples/` | Countermodels to proposed deductions |
| `manuscript/` | Draft write-up of the standalone theorems |
| `tests/` | Regression tests and claim audit |

## Reproduce

This research was done with the [Riemann Encabulator 2](https://github.com/HMarcusWH/Riemann-Encabulator-2)
MCP server (commit `c2c7ebc`). Its full installer provides a Lean 4.35.0 binary:

```bash
git clone https://github.com/HMarcusWH/Riemann-Encabulator-2 ../Riemann-Encabulator-2
```

```bash
(cd ../Riemann-Encabulator-2 && python3 -I companions/mcp/install.py --full)
```

Then, from this repository's root:

```bash
./run_all.sh
```

```bash
python3 -I tests/audit_claims.py
```

`run_all.sh` uses `$LEAN` if set, then `lean` on `PATH`, then the sibling checkout's binary. The
first two campaigns use Python 3.11+. See [Campaign 4 reproduction](campaign4/README.md#reproduction) for its separate checks and dependencies. The `exact_matrix` calls
E1–E4 can be replayed with any encabulator MCP client, using the inputs stored in
`experiments/engine-calls.json`.

## Representation taxonomy (README section 5 of the mission)

| Type | Artifacts here |
|---|---|
| 1. Exact representation | none: motivic cohomology itself is not computed |
| 2. Faithful finite subcomplex | none |
| 3. Finite truncation | E1, E2, E4 dimension models; the dévissage engine's degree and weight window |
| 4. Abstract model | Lean `CurveSetting` / `LineSetting`; dévissage rules; coniveau support calculus; the square-zero λ-ring |
| 5. Heuristic | none used as evidence |

The early finite models use types 3 and 4. Later campaigns also check individual geometric
chains. No finite computation here identifies the entire motivic group.
