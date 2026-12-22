/-
  σ-reduction, part (a): closedness of even symbols is decided over R(x²).

  Setting. Let f ∈ R be a non-square, X = x², L' = R(X) ⊂ L = R(x). For each monic irreducible q of
  R[X], the polynomial q(x²) factors in R[x] into primes that no other q' shares. Hence on L'
  the divisor map of L factors as D_x = ι ∘ D_X, where ι sends the basis vector of q to a combination
  of the primes over q with nonzero weights (the multiplicities), and the supports of different q are
  disjoint. For a symbol g ∈ L', J_x[g] = (Λ²ι ⊗ ι)(J_X[g]), and the same holds for finite
  combinations by linearity.

  In coordinates: `own Q` is the prime of R[X] under the prime `Q` of R[x] (if any), `w Q` the weight,
  and `pick q` one prime over `q`. The array `T` on primes of R[x] is the transport of the array `T'`
  on primes of R[X]. The theorem: `T = 0` if and only if `T' = 0`. Applied to `T' = J_X v` and
  `T = J_x v`, a combination `v` of symbols in L' is closed over L exactly when it is closed over L',
  where p = X - f is a split (degree-one) prime.

  Field theory enters only through the hypotheses `pick_own`, `pick_weight` and the transport formula
  `transport`, which encode the factorization of q(x²).
-/
import Mathlib.Algebra.Field.Basic

namespace BeilinsonSoule

variable {I' I K : Type*} [Field K]

/-- The transport of an array along a disjoint-support map with weights. -/
def transported (own : I → Option I') (w : I → K) (T' : I' → I' → I' → K) (Q₁ Q₂ Q₃ : I) : K :=
  match own Q₁, own Q₂, own Q₃ with
  | some q₁, some q₂, some q₃ => w Q₁ * w Q₂ * w Q₃ * T' q₁ q₂ q₃
  | _, _, _ => 0

/-- **σ-reduction (a).** Transport along a disjoint-support map with nonzero weights is injective
on arrays: the transported array vanishes exactly when the original does. -/
theorem transported_eq_zero_iff (own : I → Option I') (w : I → K) (pick : I' → I)
    (pick_own : ∀ q, own (pick q) = some q) (pick_weight : ∀ q, w (pick q) ≠ 0)
    (T' : I' → I' → I' → K) :
    (∀ Q₁ Q₂ Q₃, transported own w T' Q₁ Q₂ Q₃ = 0) ↔ (∀ q₁ q₂ q₃, T' q₁ q₂ q₃ = 0) := by
  constructor
  · intro h q₁ q₂ q₃
    have h' := h (pick q₁) (pick q₂) (pick q₃)
    simp only [transported, pick_own] at h'
    rcases mul_eq_zero.mp h' with h₁ | h₁
    · rcases mul_eq_zero.mp h₁ with h₂ | h₂
      · rcases mul_eq_zero.mp h₂ with h₃ | h₃
        · exact absurd h₃ (pick_weight q₁)
        · exact absurd h₃ (pick_weight q₂)
      · exact absurd h₂ (pick_weight q₃)
    · exact h₁
  · intro h Q₁ Q₂ Q₃
    unfold transported
    split
    · rename_i q₁ q₂ q₃ _ _ _
      rw [h q₁ q₂ q₃, mul_zero]
    · rfl

/-- The form used for `J`: if `T` is the transport of `T'`, then `T = 0 ↔ T' = 0`. -/
theorem closed_iff_closed_below (own : I → Option I') (w : I → K) (pick : I' → I)
    (pick_own : ∀ q, own (pick q) = some q) (pick_weight : ∀ q, w (pick q) ≠ 0)
    (T' : I' → I' → I' → K) (T : I → I → I → K)
    (transport : ∀ Q₁ Q₂ Q₃, T Q₁ Q₂ Q₃ = transported own w T' Q₁ Q₂ Q₃) :
    (∀ Q₁ Q₂ Q₃, T Q₁ Q₂ Q₃ = 0) ↔ (∀ q₁ q₂ q₃, T' q₁ q₂ q₃ = 0) := by
  simp only [transport]
  exact transported_eq_zero_iff own w pick pick_own pick_weight T'

end BeilinsonSoule

#print axioms BeilinsonSoule.closed_iff_closed_below
