# P8 — Campaign 3: corrected SA-2, relation synthesis, and constructive higher Chow boundaries

Target, unchanged: H⁰(E, Q(2)) = CH²(E, 4)_Q = K₄(E)_Q^{(2)} for an elliptic curve E/Q (OB-1).
Campaign 3 **does not prove or disprove** this vanishing. The highest success level reached on the
target is **Level 1**: actual admissible cycles with exact boundaries. Levels 3–4 were reached only on
the K₂(Q) positive control (§3).

## 1. Conventions (fixed for all of campaign 3)

- □ = P¹ ∖ {1}. We use the affine coordinate τ = t/(t − 1), so □ ≅ A¹ with t = 0 ↦ τ = 0 and
  t = ∞ ↦ τ = 1. No component at infinity of a cube factor is lost.
- ∂ = Σ_{i=1}^{n} (−1)^{i−1}(∂_i^0 − ∂_i^∞). Faces are computed on all 3ⁿ faces. Codimension-one
  faces get multiplicities from primary decomposition: mult = deg(primary)/deg(prime).
- We work modulo degenerate cycles, i.e. cycles pulled back along a coordinate projection. The
  normalized cubical complex computes CH^q(X, n)_Q. This is input **I-CUBE** (Totaro 1992; Levine,
  *Mixed Motives*), STANDARD_INPUT_UNVERIFIED.
- **Localization (LOC-E).** Write U = E ∖ O. The localization sequence
  CH¹(O, n) → CH²(E, n) → CH²(U, n) → CH¹(O, n − 1) (I-LOC) and CH¹(pt, m) = 0 for m ≥ 2 give
  CH²(E, n)_Q ≅ CH²(U, n)_Q for n ≥ 3. All E-computations therefore take place on the affine model U.
- Backends are exact: Singular 4.3.2 (Gröbner bases, primdecGTZ, eliminate, sat) over Q, or over
  Q(params) for symbolic work; python-flint fmpq_mat for the linear algebra. **No numerical sampling
  is used anywhere.**

## 2. Corrected SA-2 and SA\*

See P6 §1, which was rewritten in campaign 3:
- **SA2-OLD** is REFUTED by the swap counterexample.
- The corrected statements are **SA2-C** and **SA-STAR**, together with the outcome classes.
- Lean proofs are in `lean/BSLinear.lean`. Every theorem there reports "does not depend on any
  axioms".
- Encabulator records are in `campaign3/certificates/sa-encabulator.json`:
  - word [] → ambiguous;
  - word [0] → forced, λ = [1], value 0, checked by check_quotient;
  - word [0,0] → ambiguous.

**Relation synthesis (RG-E, `campaign3/relations/`).**
- *Frobenius control:* α is identified in round 1. The minimal sufficient set
  {frob α = 25α, P(frob)α = 0, frob(frob α) = 25 frob α} is all justified and has a verified
  certificate.
- *Q(t) control:* α is identified. The minimal set {descend injective (PROVED),
  borel(descend α) = 0, borel injective} is all justified.
- *Open case OB-1:*
  - The loop reaches a fixed point with 185 generated relations, and α is still unidentified.
  - The minimal closing sets in the round-0 library are 3, each of cardinality 2. Each one is
    {r(α) = 0, r injective} for r ∈ {r_D, r_ℓ, sp_v}, and the injectivity half is **CIRCULAR**
    (Prop L). So the three questions have three different answers:
    - the target closes algebraically: yes;
    - it closes from existing mathematics: no;
    - an independent proof is available: no.
  - Minimality holds inside the generated library only.

## 3. Positive control: K₂(Q) in cubical form (Level 3–4 on the control)

The complex is z²(Q, 3) → z²(Q, 2). Points (a, b) represent Steinberg symbols, and K₂(Q)⊗Q = 0, so
every closed target is rationally a boundary.

**Datasets.**
- **A:** 5 planted boundaries, solved 5/5 with m = 1.
- **B:** 8 frozen targets.
- **C:** 5 holdout targets, frozen before any search.

**Results.**
- **Blind library** (45 random curves): solved 0/8 of B and 0/5 of C.
- **Dual-witness-guided loop** (λ-guided Steinberg and bilinearity curves, height window H = 10).
  Seven of the eight B targets were solved. Each has an integral certificate ∂B = m·z, re-verified
  from geometry with the cache cleared:

  | Target | m | Chains |
  |---|---|---|
  | (2,3) | 4 | 13 |
  | (3,2) | 2 | 3 |
  | (2,2) | 2 | 8 |
  | (5,−1) | 2 | 1 |
  | (−1,3) | 4 | 11 |
  | (2,5) | 4 | 7 |
  | (−2,−2) | 2 | 3 |

  (3,3) is unresolved (OB-12).
- **Holdout C:**
  - Transfer from the B library solved 0/5.
  - The separate adaptive phase solved (4,9) (m = 1), (−3,1/2) (m = 2) and (10,3) (m = 4).
  - (6,7) and (2/3,5) remain unresolved.
  - An unresolved target only means the library failed. Each of these targets *is* a rational
    boundary.
- **Symbolic generalisation (K2-SYM).** Over Q(c) and Q(a₁,a₂,b), the boundaries are
  ∂(s, 1−s, 1−c/s) = (c, 1−c) and ∂(s, b, (s−a₁)(s−a₂)/((s−a₁a₂)(s−1))) = (a₁,b) + (a₂,b) − (a₁a₂,b).
  These hold at the generic point. They are a **rediscovery** of Totaro / Nesterenko–Suslin.
- **Negative control (W1-CTRL).** In weight one, the prime-exponent invariant μ kills every
  boundary, and the solver returns a dual witness for a non-boundary target.

## 4. The target complex z²(E,5) → z²(E,4) → z²(E,3) (Level 1)

**Generators (`adapters/e_cycles.py`).** Each generator is the closure of a graph
(P, s, u[, v]) ↦ (c₁, …, c_n), where P ∈ U and:
- c₁ = (s−a)/(s−b) and c₂ = (u−c)/(u−d), and in □⁵ also c₃ = (v−e)/(v−f). These are fractional
  linear, so every "parameter → ∞" direction lands on cᵢ = 1, outside □.
- The remaining coordinates are taken from a pool of rational functions in x, y, s, u, v.
- Each parameter must occur in at least two coordinates. Otherwise the cycle is degenerate; this
  happened in the first runs and was caught by the degeneracy test.

**Mandatory checks.** All of these pass on every library element:
- dimension 3 in E×□⁴ and dimension 4 in E×□⁵;
- the face dimension bound on all 3ⁿ faces;
- primality of the graph closure.

The earlier family (x, s, u, …) with bare parameters was **inadmissible**: the face s = u = ∞ has
dimension 2, against a bound of 1. It is kept as a regression test.

**Results.** The JSON files `campaign3/experiments/e-cycles-E32.json` and `e-cycles-E37.json` are
authoritative; for the numbers, see final-report §10:
- E32: 30 cycles, 15 chains and 3 holdouts;
- E37: 20 cycles, 10 chains and 3 holdouts.
- ∂∂ = 0 holds on every actual 5-chain, and ∂₃∂₄ = 0 on every 4-cycle.
- Dataset A (planted boundaries) is recovered 5/5 with verified integral certificates.
- **ker D₄ = 0** on the libraries of random admissible graph 4-cycles. The random generator
  therefore produces *no* closed cycle, and Dataset B on E is empty.
- Holdout boundaries do not transfer to the library: the solver returns dual witnesses.

Base pullbacks p^*Z with Z ∈ z²(Q, 4) closed would give closed cycles. Their classes come from
H⁰(Q, Q(2)) = 0 (Borel), so they are positive controls, not discoveries. They were not constructed.

**Frontier (OB-11).** The project lacks a generator of closed cycles in z²(E,4) that are not
obviously boundaries. Without one there is nothing to classify (base pullback, degenerate,
decomposable) and no boundary to search for. Sections 14–15 of the mission were not reached on the
target:
- no uniform formula;
- no chain contraction ∂h + h∂ = m·id or m·π¹.

`BSLinear.contraction_kills` and `projected_contraction_kills` prove the formal implication that such
a contraction would give. They prove nothing about E.

## 5. Levels (§20)

| Level | Meaning | Reached on |
|---|---|---|
| 0 | infrastructure | — |
| 1 | actual admissible cycles with exact boundaries, ∂∂ = 0 | **E/Q (target)** and the control |
| 2 | closed targets with known answer recovered | control (Dataset A, B) |
| 3 | adaptive discovery of explicit boundaries for frozen targets / holdout | **control only** |
| 4 | uniform symbolic family | **control only** (rediscovery) |
| 5–7 | uniform contraction / vanishing on the target / proof | not reached |
