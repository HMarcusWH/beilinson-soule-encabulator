# Campaign 3 — literature and novelty audit (§16, §18)

Status vocabulary as in `claims.json`. "Checked" means the bibliographic record was located this session
(web search, catalogue records listed below); it does **not** mean the cited theorem was re-read line by
line. Statements used as inputs therefore stay STANDARD_INPUT_UNVERIFIED unless noted otherwise.

## 1. Proposition K audit (§16)

Proposition K (P6 §2): for p ≤ 0 even and BS for the base field in weight 2q − 1, α ⊗ α = 0 for
α ∈ Hom(M₁(E), Q(q)[p]). Inputs and their sources:

| Input | Content used | Reference (record located) | Status after audit |
|---|---|---|---|
| I-KUN (a) Chow–Künneth | h(E) = h⁰ ⊕ h¹ ⊕ h², h² = L | Deninger–Murre, *Motivic decomposition of abelian schemes and the Fourier transform*, J. reine angew. Math. 422 (1991) (pages given as 201–219 in secondary bibliographies); Künnemann, *On the Chow motive of an abelian scheme*, in Motives (Seattle 1991), Proc. Sympos. Pure Math. 55 Part 1, AMS 1994, 189–205 | STANDARD_INPUT_UNVERIFIED (for a curve this is elementary: rational point O gives the projectors) |
| I-KUN (b) oddness | h¹(E) is oddly finite-dimensional: Sym^{3} h¹(E) = 0, and the categorical Sym² h¹(E) ≅ L | Kimura, *Chow groups are finite dimensional, in some sense*, Math. Ann. 331 (2005) 173–201, doi:10.1007/s00208-004-0577-3 (curves: h¹ is odd of dimension 2g) | STANDARD_INPUT_UNVERIFIED |
| I-DM embedding | Chow motives embed fully faithfully and ⊗-compatibly in DM_gm(K,Q); h¹(E) ↦ M₁(E), L ↦ Q(1)[2] | Voevodsky, *Triangulated categories of motives over a field*, in Cycles, Transfers and Motivic Homology Theories, Ann. of Math. Stud. 143 (2000) | STANDARD_INPUT_UNVERIFIED |
| I-SIGN | the symmetry on Q(q)[p]^{⊗2} is (−1)^p rationally | follows from: Q(1)[2] = image of L is even (Chow side, no Koszul sign), and a shift by [1] contributes −1 in a triangulated ⊗-category | STANDARD_INPUT_UNVERIFIED |

**Sign-convention audit.** The two places where a sign error would break Prop K are checked against
each other:
1. Categorical vs. classical Sym². For an *odd* object V of dimension 2 the categorical Sym² V is the
   classical Λ² of the underlying space, of dimension 1. Hence categorical Sym² M₁(E) ≅ Q(1)[2] (=
   det h¹ = L) and categorical Λ² M₁(E) is the 3-dimensional "classical symmetric square motive" of E.
   P6 uses exactly this: e_sym = (1 + τ)/2 with τ the DM symmetry.
2. Parity of the target. For p even, τ acts by +1 on Q(q)[p]^{⊗2}, so α⊗α is τ-invariant and factors
   through the categorical Sym² M₁(E) = Q(1)[2]. For p odd it factors through the categorical Λ² (OB-9).
A model check in the realization (super vector spaces with Koszul sign) is W1–W4 of Campaign 2; it is
a bridge for the model only.

**Mordell–Weil control (re-audited).** β ∈ Hom(M₁(E), Q(1)[2]) ≅ E(K)⊗Q (p = 2, even). The same
argument gives β⊗β ∈ Hom(Q(1)[2], Q(2)[4]) = H²(K, Q(1)) = 0 although β ≠ 0 for E = 37a1 over Q
(rank 1). So the conclusion α⊗α = 0 is satisfied by non-zero classes. **We do not infer α = 0 from
tensor nilpotence** (Campaign B rule, unchanged). Prop K is consistent with Kimura's nilpotence theorem
(odd finite-dimensional objects have nilpotent ideals of numerically trivial maps) and adds nothing
beyond it for BS.

**Odd p.** Still OPEN (OB-9): Hom(Λ² M₁(E), Q(2q)[2p]) has no known vanishing.

## 2. Literature and novelty audit (§18)

| Campaign 3 item | Closest prior work (record located) | Verdict |
|---|---|---|
| Corrected SA-2, SA\*, outcome classes | Elementary linear algebra (rowspan / annihilator duality; invariant-subspace argument) | Not new mathematics; the *correction of our own Campaign 2 claim* is the content |
| Dual witness λA = 0, λz = 1 | Fredholm alternative / linear duality over Q | Standard; used as a library-relative obstruction only |
| Countermodel-guided relation generation | Counterexample-guided inductive synthesis (CEGIS) in program synthesis | Methodological transfer, no mathematical novelty claimed |
| Cubical complex conventions | Bloch, *Algebraic cycles and higher K-theory*, Adv. Math. 61 (1986); cubical version: Totaro (1992), Levine, *Mixed Motives* (AMS 1998) | Standard (I-CUBE, STANDARD_INPUT_UNVERIFIED) |
| K₂(Q) laboratory: Steinberg and bilinearity curves, d = (c, 1−c) | Totaro, *Milnor K-theory is the simplest part of algebraic K-theory*, K-Theory 6 (1992) 177–189; Nesterenko–Suslin, Izv. Akad. Nauk SSSR (1989) | **Rediscovery** (positive control). The symbolic generic-point computation (`k2-symbolic.json`) reproduces Totaro's formulas |
| Explicit cubical cycles and polylog relations | Gangl–Müller-Stach, *Polylogarithmic identities in cubical higher Chow groups*, in Algebraic K-theory (Seattle 1997), Proc. Sympos. Pure Math. 67, AMS 1999, 25–40 | Prior work goes much further (weight 2, CH²(F,3) ≅ B₂(F)_Q); our engine is a small exact re-implementation |
| Regulators on cubical cycles | Kerr–Lewis–Müller-Stach, *The Abel–Jacobi map for higher Chow groups*, Compositio Math. 142 (2006) 374–396, doi:10.1112/S0010437X05001867 | Not used (no transcendental computation in Campaign 3) |
| Admissible cycles in z²(E,4), z²(E,5) for E/Q, boundary search with dual witnesses | No located reference performs this exact search | Possibly new as an *experiment*; it proves nothing about BS (see final report §10) |
| BS status | Borel (number fields), Quillen/Harder (finite fields, function fields of curves over F_q); open for H⁰(E, Q(2)), E/Q | Unchanged |

Sources consulted in this session (bibliographic records): doi.org/10.1007/S00208-004-0577-3;
geodesic.mathdoc.fr (JRAM 422, 1991); arXiv:1110.4264 (Moonen, bibliography for Künnemann 1994);
math.ucla.edu/~totaro/papers/public_html/milnor.pdf; maths.dur.ac.uk/users/herbert.gangl/chowlast.pdf;
arXiv:math/0409116 and the Cambridge Core record of Compositio 142.
