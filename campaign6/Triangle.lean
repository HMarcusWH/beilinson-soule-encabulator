import Lift

/-! The canonical lift of a triangle restriction, with a factor of two to
    stay integral. The identities concern word evaluations. Testing on
    alternating functions then enforces the exterior sign convention. -/
namespace Triangle
open Lift Cone
variable {α : Type}

def extend (a b : α) (t : Form α) : Form α :=
  fun f => 2 * t f - h a (d t) f - h b (d t) f

theorem finite_extend (a b : α) {t : Form α} (ht : FiniteChain t) :
    FiniteChain (extend a b t) := by
  have two : FiniteChain (fun f => 2 * t f) := by
    have e : (fun f => 2 * t f) = (fun f => t f - (0 - t f)) := by
      funext f
      omega
    rw [e]
    exact .sub ht (.sub .zero ht)
  exact .sub (.sub two (finite_h a (finite_d ht))) (finite_h b (finite_d ht))

theorem closed (a b : α) {t : Form α} (ht : FiniteChain t) (f : Test α) :
    d (extend a b t) f = 0 := by
  have first := contraction a (finite_d ht) f
  have second := contraction b (finite_d ht) f
  have z1 := dd ht (fun w => f (a :: w))
  have z2 := dd ht (fun w => f (b :: w))
  dsimp only [d,h,extend] at *
  omega

theorem repeated_zero {t : Form α} (ht : FiniteChain t) (f : Test α)
    (hf : ∀ w, f w = 0) : t f = 0 := by
  induction ht with
  | zero => rfl
  | word w => exact hf w
  | sub _ _ ih jh =>
    dsimp only
    omega

theorem projected (a b : α) {t : Form α} (ht : FiniteChain t) (f : Test α)
    (ha : ∀ w, f (a :: b :: a :: w) = 0)
    (hb : ∀ w, f (a :: b :: b :: w) = 0) :
    h a (h b (extend a b t)) f = 2 * h a (h b t) f := by
  have e := repeated_zero (finite_d ht) (fun w => f (a :: b :: a :: w)) ha
  have g := repeated_zero (finite_d ht) (fun w => f (a :: b :: b :: w)) hb
  dsimp only [h,extend] at *
  omega

theorem double_cone (a b : α) {c : Form α} (hc : FiniteChain c)
    (cl : ∀ f, d c f = 0) (f : Test α) :
    d (h a (h b c)) f = h b c f - h a c f := by
  have e := contraction a (finite_h b hc) f
  have g := contraction b hc (fun w => f (a :: w))
  have z := cl (fun w => f (a :: b :: w))
  dsimp only [h,d] at *
  omega
end Triangle
#print axioms Triangle.finite_extend
#print axioms Triangle.closed
#print axioms Triangle.projected
#print axioms Triangle.double_cone
