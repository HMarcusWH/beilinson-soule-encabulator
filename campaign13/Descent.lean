/- Finite descent on arbitrary states. The mathematical input to this lemma
   is exactly the decreasing-step hypothesis on the selected domain. -/
namespace Descent
variable {α : Type} {step : α → α → Prop}
inductive Path (step : α → α → Prop) : α → α → Nat → Prop where
  | done (x) : Path step x x 0
  | more {x y z k} : step x y → Path step y z k → Path step x z (k + 1)

theorem eliminate (valid : α → Prop) (zero : α) (height : α → Nat)
    (lower : ∀ x, valid x → x ≠ zero →
      ∃ y, step x y ∧ valid y ∧ height y < height x)
    (x : α) (ok : valid x) : ∃ k, k ≤ height x ∧ Path step x zero k := by
  by_cases h : x = zero
  · subst x
    exact ⟨0, Nat.zero_le _, .done _⟩
  · obtain ⟨y, s, v, p⟩ := lower x ok h
    obtain ⟨k, b, q⟩ := eliminate valid zero height lower y v
    exact ⟨k+1, by omega, .more s q⟩
termination_by height x

/- Pointwise evaluations of chains with integral coefficients after clearing
   denominators. The signs in the two cone subtractions matter. -/
theorem residual (F t f v u c d e1 e2 e3 e4 e5 e6 : Int)
    (cancel : c + d = 0) :
    (F - t + f - v + u) - (F - e1 + e2 - e3 + c) -
    (u - e4 + e5 - e6 + d) =
    f - (t + v - e1 + e2 - e3 - e4 + e5 - e6) := by omega

/- Endpoints are evaluations on classes. The equality on closed differences
   is the external rigidity hypothesis, not a conclusion of this file. -/
theorem endpoint (W V : α) {β : Type} (d : α → β)
    (left right : α → Int)
    (rigid : ∀ A B, d A = d B → left A - left B = right A - right B)
    (fill : d W = d V) (l : left V = 0) (r : right V = 0) :
    left W = right W := by
  have eq := rigid W V fill
  omega
end Descent
#print axioms Descent.eliminate
#print axioms Descent.residual
#print axioms Descent.endpoint
