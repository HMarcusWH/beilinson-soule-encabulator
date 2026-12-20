import Cone

/-! A chain is an integer linear combination of words, evaluated on test functions.
    Alt should be instantiated with alternating tests vanishing on repetitions.
    Inv picks the projectively invariant alternating tests. Only this
    closure property is needed. No geometric or motivic comparison is assumed here. -/
namespace Lift
open Cone
variable {α : Type}
abbrev Test (β : Type) := List β → Int
abbrev Form (β : Type) := Test β → Int

inductive FiniteChain : Form α → Prop
  | zero : FiniteChain (fun _ => 0)
  | word (w : List α) : FiniteChain (fun f => f w)
  | sub {c e : Form α} : FiniteChain c → FiniteChain e → FiniteChain (fun f => c f - e f)

def d (c : Form α) : Form α := fun f => c (δ f)
def h (a : α) (c : Form α) : Form α := fun f => c (fun w => f (a :: w))

theorem face_word (w : List α) : FiniteChain (α := α) (fun f => δ f w) := by
  induction w with
  | nil => exact .zero
  | cons a xs ih =>
    have prep {c : Form α} (hc : FiniteChain c) : FiniteChain (h a c) := by
      induction hc with
      | zero => exact .zero
      | word w => exact .word (a :: w)
      | sub _ _ ih1 ih2 => exact .sub ih1 ih2
    exact .sub (.word xs) (prep ih)

theorem finite_d {c : Form α} (hc : FiniteChain c) : FiniteChain (d c) := by
  induction hc with
  | zero => exact .zero
  | word w => exact face_word w
  | sub _ _ ih1 ih2 => exact .sub ih1 ih2

theorem finite_h (a : α) {c : Form α} (hc : FiniteChain c) : FiniteChain (h a c) := by
  induction hc with
  | zero => exact .zero
  | word w => exact .word (a :: w)
  | sub _ _ ih1 ih2 => exact .sub ih1 ih2

theorem contraction (a : α) {c : Form α} (hc : FiniteChain c) (f : Test α) :
    d (h a c) f + h a (d c) f = c f := by
  induction hc with
  | zero => rfl
  | word w => exact Int.sub_add_cancel _ _
  | sub _ _ ih1 ih2 =>
    dsimp only [d,h] at *
    omega

theorem dd {c : Form α} (hc : FiniteChain c) (f : Test α) : d (d c) f = 0 := by
  induction hc with
  | zero => rfl
  | word w => exact square_zero f w
  | sub _ _ ih1 ih2 =>
    dsimp only [d] at *
    omega

theorem correction_iff (a : α) (Alt Inv : Test α → Prop)
    (restrict : ∀ f, Inv f → Alt (fun w => f (a :: w)))
    {z : Form α} (hz : FiniteChain z) :
    (∃ w : Form α, FiniteChain w ∧ (∀ f, Inv f → w f = 0) ∧
       (∀ f, Alt f → d w f = d z f)) ↔
    (∃ u : Form α, FiniteChain u ∧ (∀ f, Inv f → d u f = z f)) := by
  constructor
  · rintro ⟨w, hw, hwzero, hdw⟩
    refine ⟨h a (fun f => z f - w f), finite_h a (.sub hz hw), ?_⟩
    intro f hf
    have hc := contraction a (FiniteChain.sub hz hw) f
    have eq := hdw _ (restrict f hf)
    have van := hwzero f hf
    dsimp only [d,h] at *
    omega
  · rintro ⟨u, hu, he⟩
    refine ⟨(fun f => z f - d u f), .sub hz (finite_d hu), ?_, ?_⟩
    · intro f hf
      change z f - d u f = 0
      rw [he f hf, Int.sub_self]
    · intro f _
      change z (δ f) - d (d u) f = z (δ f)
      rw [dd hu, Int.sub_zero]

end Lift
#print axioms Lift.correction_iff
