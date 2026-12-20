# P6 — Campaign 2: the invariant-subspace obstruction, the tensor square, and the Frobenius control

Artifacts: `campaign2/` (written by `adapters/campaign2.py`). Linear algebra: `adapters/qlin.py`.
Typed operators: `adapters/typed_ops.py` and `campaign2/operators/operator-registry.json`.

Throughout, α ∈ Hom_{DM(K,Q)}(M₁(E), Q(q)[p]). This is the h¹-atom of Theorem H (P2), with E a
smooth projective curve of genus ≥ 1 over K, q ≥ 2 and p ≤ 0. OB-1 is the case q = 2, p = 0, K = Q
and E elliptic: K₄(E)_Q^{(2)}.

## 1. Proposition SA (invariant-subspace obstruction) — PROVED

**Setting.** This is the Encabulator observable problem. The data are:
- V = Q^n;
- operators A_1, …, A_m ∈ End(V);
- constraint rows R (a matrix with n columns), with an rhs consistent with R;
- a target row t;
- a word W = A_{i_1} ⋯ A_{i_k}.

The value t W x is *forced* on the affine fibre {x : R x = rhs} if and only if t W ∈ rowspan(R).

**Proposition SA.** Let U ⊆ ker R be a subspace with A_i U ⊆ U and A_i|_U invertible for every i, and
with t|_U ≠ 0. Then no word W, including the empty word, has t W forced.

*Proof.* W|_U is a composite of invertible maps U → U, so it is invertible. Since t|_U ≠ 0 and
W(U) = U, the functional t W does not vanish on U. Every element of rowspan(R) vanishes on
ker R ⊇ U. Hence t W ∉ rowspan(R). ∎

**Corollary SA-1 (scalar action).** If every operator has e_α as an eigenvector with nonzero
eigenvalue, R e_α = 0, and t(e_α) ≠ 0, then nothing is ever forced. Take U = Q e_α.

**Corollary SA-2 (corrected in Campaign 3; the Campaign 2 wording was FALSE).** Call a word
*detecting* if t W is forced and (t W)(e_α) ≠ 0. If e_α ∈ ker R, no word is detecting, whatever the
operators are: a forced functional lies in rowspan(R) and therefore vanishes on ker R ∋ e_α. This
part is PROVED (Lean: `BSLinear.no_detection`).

The Campaign 2 text went on to say that "the only change of verdict that operators alone can produce
is trivial control (t W = 0)". **That is false.** Counterexample (supplied by the user):
R = (0, 1), t = (1, 0), A = [[0,1],[1,0]], e_α = e₁. Then t is not forced, but t A = (0, 1) = R is
forced and *nonzero*; its value is the constrained coordinate (0), not α. Operators can therefore
produce **transferred control**: a nonzero forced functional that reads some other coordinate.
Campaign 2's own family Q5a was already an instance (966 forced words, all reading sp_v(α), none
trivial), so the table below was right and the sentence was wrong. Regression:
`tests/test_campaign3.py::test_swap_transferred`, `campaign3/controls/sa-controls.json`, Lean
`BSLinear.swap_transferred`, Encabulator `discover_quotient` / `check_quotient` / `search_strategy` /
`replay_strategy` records in `campaign3/certificates/sa-encabulator.json`.

**Outcome classes of a word** (`qlin.classify_word`). For a word W with functional f = t W:
- `UNFORCED`: f ∉ rowspan(R);
- `TRIVIALLY_FORCED`: f = 0 (the zero functional; forced with no information);
- `TRANSFERRED_CONTROL`: f ≠ 0, f ∈ rowspan(R), f(e_α) = 0 (a *nonzero functional whose value is 0*
  and which does not see α);
- `DETECTING_CONTROL`: f ∈ rowspan(R), f(e_α) ≠ 0 (impossible when e_α ∈ ker R);
- `ORIGINAL_TARGET_FORCED`: the empty word, f = t, forced.
A zero functional and a nonzero functional with value 0 are different outcomes: the second carries
the information "this coordinate vanishes".

**Proposition SA\* (word closure; PROVED, Lean `BSLinear.sa_star`).** Let U ⊆ ker R be a subspace
with A_i U ⊆ U for all i (no invertibility needed) and t|_U ≠ 0. Let 𝓡 be the *word closure*
of R: the span of all r W, r a row of R, W any word. Then t ∉ 𝓡, hence t is not forced by any
set of universal relations obtained from R by applying operators. *Proof.* Each r W vanishes on U,
because W U ⊆ U ⊆ ker R; so every element of 𝓡 vanishes on U, while t does not. ∎
SA\* is the correct form of the "operators cannot help" statement: operators help *only* through
relations that are not closed under them. Proposition SA above is the special case for single words
with invertibility (there invertibility is what forbids t W from vanishing on U).

**Operator classification** (`typed_ops.py`, `campaign3/controls/sa-controls.json`): on the α-group,
an operator is *invertible* (ψ^k, [n]^*, End(E)⊗Q ∖ 0), *scalar* (ψ^k = k^q, [n] = n, π¹ = 1),
*annihilating* (π⁰, π² = 0 on h¹), *non-invertible non-zero* (none in the registry on the α-group;
Q5a's hypothetical transport), *moving between typed objects* (realizations, sp_v, res_L, pullbacks
and pushforwards: these are not endomorphisms and appear only as rows or new coordinates), or
*unknown*. Annihilating operators produce only `TRIVIALLY_FORCED`; invertible ones preserve U and
produce nothing (SA); type-moving maps produce `TRANSFERRED_CONTROL` at best unless an injectivity
relation is added.

**Involvement, observability, identifiability, forced vanishing.** These are four different things:
- *involvement*: the coordinate α appears in some row (R e_α ≠ 0);
- *observability* of t on the fibre: t ∈ rowspan(R) ⟺ ker R ⊆ ker t (PROVED, `qlin.identifiability`,
  Lean `BSLinear.dual_witness` for the dual form);
- *identifiability* of α: e_α* ∈ rowspan(R) ⟺ ker R ⊆ ker e_α*;
- *forced vanishing*: identifiable and the forced value is 0.
Involvement is necessary and not sufficient: the row α − β = 0 involves α, gives no identifiability
(the fibre contains (1,1)), and is consistent (`test_alpha_minus_beta`).

So α can become visible only through a *row with nonzero α-coefficient that, together with the other
rows, separates α from ker R*: an injectivity statement for some map out of the α-group. No operator,
endomorphism, projector or isogeny can create one (SA\*). The finite statements are PROVED; their
reading for BS is a heuristic classification of candidate inputs.

**Motivic instance.** On the α-group, every operator in the typed registry acts in one of the
following ways:
- Adams ψ^k by k^q;
- [n]^* and [n]_* by n;
- π¹ by 1, and π⁰, π² by 0;
- End(M₁(E)) = End(E)⊗Q by precomposition (input I-END). This is Q, or an imaginary quadratic F
  in the CM case.

Each row coming from a realization (r_D, r_ℓ), a specialization sp_v, a pullback x^* or a
pushforward π_* says that a coordinate *other than* α vanishes. These rows are universal and
equivariant, so ker R is stable under the operators. The subspace U generated by α under the
operators then satisfies the hypotheses of SA:
- in the non-CM case U = Q·α;
- in the CM case U = F·α, with θ² = −d invertible.

The engine confirms this on every family; the exhaustive word search counts are in
`campaign2/words/word-search.json`:

| Family | Operators | Quotient dim (engine) | SA hypotheses | Words searched | Forced | of which trivial (tW = 0) | Detecting |
|---|---|---|---|---|---|---|---|
| Q0 | ψ², [2]^* | 1 | yes | 127 (length ≤ 6) | 0 | 0 | 0 |
| Q1 | + π¹, π⁰ | 1 | no (π⁰ = 0 is not invertible) | 341 (≤ 4) | 220 | 220 (TRIVIALLY_FORCED) | 0 |
| Q2 | CM, θ² = −1 | 2 | yes | 1093 (≤ 6) | 0 | 0 | 0 |
| Q2′ | CM, θ² = −3 | 2 | yes | 1093 (≤ 6) | 0 | 0 | 0 |
| Q3 | ψ², σ (quadratic L/K, with transfer row) | 2 | yes | 127 (≤ 6) | 0 | 0 | 0 |
| Q4 | ψ², [2]^* on (α, α⊗α, b, r α) | 1 | yes | 127 (≤ 6) | 0 | 0 | 0 |
| Q5a | + hypothetical transport endomorphism x₀ ← sp | 2 | no | 1093 (≤ 6) | 966 | 0 (all 966 TRANSFERRED_CONTROL) | 0 |
| Q5b | + hypothetical link relation sp_v(α) = α | 1 | no | 127 (≤ 6) | 127 | 0 | 127 |
| F-Frob | Frobenius (companion of T² − 2T + 5) | 2 | no | 7 (≤ 6) | 7 | 0 | 6 (the 7th reads α∘π) |
| Q(t) | ψ² with the exactness relation | 1 | no | 7 (≤ 6) | 7 | 0 | 7 |
| MW control | ψ² (target β⊗β, β = 1 observed) | 1 | no | 7 (≤ 6) | 7 | 0 | 0 (target is β⊗β, not β) |

In Q5a, 966 words are forced, but every forced value is a value of sp_v(α), which is 0. None is the
value of α.

The *first operator that changes visibility* is never an operator. In Q5a, a transport endomorphism
makes words with the letter "transport" forced, but those words read sp_v(α) = 0, not α. Only the
relation in Q5b changes visibility, and that relation is the OPEN link hypothesis (OB-8).

The counts come from the full run (`campaign2/campaign2-report.json`, field `section4`). For each
family, the engine checked the empty word, the single letters, both orders and the π¹-sandwiches,
with reused quotient evidence, and it agreed with the exact enumeration on every word.

## 2. Proposition K (the tensor square of α) — PROVED modulo the STANDARD_INPUT_UNVERIFIED I-KUN

**Input I-KUN (Künnemann; Kimura; Deninger–Murre).**
- M(E) ≅ Q ⊕ M₁(E) ⊕ Sym² M₁(E) in DM(K,Q), with Sym² M₁(E) ≅ Q(1)[2].
- Sym² denotes the image of e_sym = (1+τ)/2, where τ is the symmetry constraint of DM.
- M₁(E) is odd in Kimura's sense: Sym^n M₁(E) = 0 for n ≥ 3.

These statements are standard, but the exact references were not checked in this session.

**Input (sign of Tate objects).** The symmetry τ on Q(q)[p] ⊗ Q(q)[p] is (−1)^p.
- Rationally the swap on Q(1)[1]^{⊗2} is −1, since DM is oriented and ⟨−1⟩ = 1.
- Hence the swap on Q(1)[2]^{⊗2} and on Q(q)^{⊗2} is +1.
- A shift by [1] multiplies the swap by −1.

This is also STANDARD_INPUT_UNVERIFIED.

**Proposition K.** Let p ≤ 0 be **even** and let BS hold for K in weight 2q − 1 (for example, K a
number field, by Borel). Then

  α ⊗ α = 0  in  Hom(M₁(E)^{⊗2}, Q(2q)[2p]).

*Proof.* Naturality of the symmetry gives (α⊗α)∘τ_{M₁} = τ_{Q(q)[p]}∘(α⊗α) = (−1)^p (α⊗α) = α⊗α.
So α⊗α = (α⊗α)∘e_sym factors through Sym² M₁(E) ≅ Q(1)[2]. Its restriction lies in

  Hom(Q(1)[2], Q(2q)[2p]) = H^{2p−2}(K, Q(2q−1)),

and 2p − 2 ≤ −2. This group is 0 by BS for K. On the complement (1 − e_sym), α⊗α vanishes by the
symmetry. ∎

The word-sum identities W1–W4 check e_sym² = e_sym, e_sym e_alt = e_alt e_sym = 0 and
e_sym + e_alt = id. They are checked on the realization model with the Koszul sign: on a full basis,
through `strategy_cli.py` and `strategy_check.py`. These checks are **bridges for the model only**.
The motivic statement rests on I-KUN.

**What Proposition K does *not* give (Campaign B rule).** α⊗α = 0 does not imply α = 0.

*Control (Mordell–Weil), PROVED modulo I-KUN.* Let β ∈ Hom(M₁(E), Q(1)[2]) = E(K)⊗Q. This group is
nonzero for rank ≥ 1, for example y² + y = x³ − x over Q. The same argument with p = 2 gives

  β⊗β ∈ Hom(Q(1)[2], Q(2)[4]) = H²(K, Q(1)) = 0

(weight one: H^i(K,Q(1)) = 0 for i ≠ 1). So β⊗β = 0 while β ≠ 0. The engine control F10 shows that
the encoded relations {β = 1, s = ι(b), b = 0} are consistent and force s = 0. Tensor nilpotence is
therefore satisfied by nonzero classes. This is exactly Kimura's nilpotence phenomenon, so it cannot
be the missing input.

*Odd p.* For odd p, α⊗α factors through Λ² M₁(E), the "symmetric-square motive" of E. No vanishing is
known for Hom(Λ² M₁(E), Q(2q)[2p]). This case is OPEN and recorded as OB-9.

## 3. Finite-field control and the exclusion of weight separation

**Proposition F (Soulé's argument, recast).** Let E_v be an elliptic curve over F_r and let
π ∈ End(M₁(E_v)) be its Frobenius, with P(T) = T² − aT + r. For q ≥ 1 and every p,
Hom(M₁(E_v), Q(q)[p]) = 0.

*Proof.*
1. The Frobenius endomorphism of E_v acts on weight-q motivic cohomology by r^q (I-SOULE: Soulé 1984,
   via Adams operations).
2. On the h¹-summand this says α∘π = r^q α for every α.
3. P(π) = 0 in End(M₁(E_v)) = End(E_v)⊗Q (I-END).
4. Then 0 = α∘P(π) = P(r^q) α.
5. The roots of P have absolute value r^{1/2} ≠ r^q, so P(r^q) ≠ 0, and therefore α = 0. ∎

Engine form: control F-Frob, with r = 5, a = 2, q = 2.
- The universal relation α∘π − 25 α = 0, closed under the operator action, gives two independent
  rows with determinant P(25) = 580.
- α is forced to 0 by the empty word, in every strategy mode and policy.
- W9 checks P(π) = 0 on a full basis, and the MCP search_strategy and replay_strategy accept it.

**Exclusion X7 (weight separation is unavailable in characteristic 0).** Call a relation
α∘φ = λ α, with φ ∈ End(M₁(E)) and P_φ(λ) ≠ 0, a *weight-separation relation*.
- Any such relation forces α = 0 (the argument above). Conversely, if α = 0 it holds trivially. As a
  hypothesis it is therefore equivalent to the conclusion: it is a link, in the sense of
  Proposition L.
- Over a field of characteristic 0, the known scalar actions on Hom(M₁(E), Q(q)[p]) do not produce
  such a relation:
  - ψ^k acts by k^q, but it is not composition with an element of End(M₁(E)), so it gives no relation
    between α∘φ and α;
  - [n] gives α∘[n] = nα with λ = n, which is an eigenvalue of [n] on M₁;
  - for φ ∈ End(E)⊗Q, α∘φ is a *new* element and no scalar is known for it.
- What makes the finite-field proof work is that a geometric endomorphism (Frobenius) coincides with
  an operation known to act by a scalar on motivic cohomology. Nothing like it is available over Q.

Status: PROVED as a statement about these inputs. It is not a theorem that no such relation exists.

## 4. Strategy, word-sum and quotient audit (sections 3–6 of the mission)

- **Baseline.** S0, S1a, S1b, S2a and S2b reproduce exactly. The hashes are equal to the originals:
  eec1b1b0…, 072d7059…, eba143e7…, cc305016…, be6b04dd…. The direct route, the quotient route
  (quotient dimension 1, route hash c60de4e8…), verify.py, strategy_cli (policy quotient-auto) and
  strategy_check all accept. MCP discover_quotient and check_quotient reproduce S2b with the same λ.
  See `campaign2/mcp/mcp-calls.json`.
- **Strategy grid.** Tested on S0, S2b and F-Frob, with a word longer than dim × #ops for S0 and S2b:
  - modes auto, direct, classical, structured, compose and fixed;
  - policies qualified, quotient-auto, quotient-ordered and quotient-growth.

  All give the same verdict, and all are accepted by strategy_check. Policy `research` reports
  "research policy requires a research goal" on observables. It does run on word sums, where its
  knowledge is admitted on reuse (`research_replay`).
- **Knowledge feedback.** quotient-auto knowledge on S0 and S2b is admitted by quotient-ordered,
  quotient-growth and quotient-auto (`review_reuse: complete`). On F-Frob the written knowledge is
  rejected ("invalid fields"), and the run falls back to the direct route. Short-word runs write no
  reusable observable entry.
- **Word sums.** W0–W9 are zero on a full basis: the commutator, the projector identities, CM θ²+3,
  pull–push [2]_*[2]^* = 4, cor∘res = 2, res∘cor = 1+σ, and P(π). The masks are chronological. The
  bridge from model to motive is listed per identity, with its own status, in
  `campaign2/wordsums/word-sum-identities.json`.
- **§7 polynomial/tangent route: not used.** No differential system is attached to α by any input in
  the registry. The tangent/polynomial solver needs a vector field f with a mathematical meaning, and
  making one up would be exactly the fabrication the mission forbids. Decision: documented and
  skipped.
