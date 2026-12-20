import Lift

/- Integral chain arithmetic after clearing denominators. Geometric realization
   of the maps and existence of a splitting step are separate hypotheses. -/
namespace Reduced
open Cone Lift
variable {α : Type}

theorem coneLift (o : α) (T : Form α) (fin : FiniteChain T)
    (closed : ∀ f, d T f = 0) :
    ∃ B : Form α, FiniteChain B ∧ ∀ f, d B f = T f := by
  refine ⟨h o T, finite_h o fin, ?_⟩
  intro f
  have a := contraction o fin f
  have b : h o (d T) f = 0 := closed _
  omega

/-- Independent of any choice of lift. The kernel filling hypothesis is
    used only on the closed difference after restoring a six-boundary. -/
theorem quotient (q : Form α → Form α)
    (linear : ∀ u v f, q (fun t => u t - v t) f = q u f - q v f)
    (kernel : ∀ z, FiniteChain z → (∀ f, d z f = 0) → (∀ f, q z f = 0) →
      ∃ s, FiniteChain s ∧ ∀ f, d s f = z f)
    (z : Form α) (fin : FiniteChain z) (closed : ∀ f, d z f = 0) :
    (∃ u, FiniteChain u ∧ ∀ f, q (d u) f = q z f) ↔
    (∃ u, FiniteChain u ∧ ∀ f, d u f = z f) := by
  constructor
  · rintro ⟨u, fu, eq⟩
    have cl : ∀ f, d (fun t => z t - d u t) f = 0 := by
      intro f
      change d z f - d (d u) f = 0
      rw [closed f, dd fu f, Int.sub_zero]
    have vanish : ∀ f, q (fun t => z t - d u t) f = 0 := by
      intro f
      rw [linear z (d u) f, eq f, Int.sub_self]
    obtain ⟨s, fs, e⟩ := kernel _ (.sub fin (finite_d fu)) cl vanish
    refine ⟨(fun t => u t - (0 - s t)), .sub fu (.sub .zero fs), ?_⟩
    intro f
    change d u f - (0 - d s f) = z f
    have := e f
    omega
  · rintro ⟨u, fu, e⟩
    exact ⟨u, fu, by rw [show d u = z from funext e]; exact fun _ => rfl⟩

theorem compare {P V : Type} (q : P → V) (closed fills : P → Prop)
    (cycle reduces : V → Prop)
    (map : ∀ x, closed x → cycle (q x))
    (lift : ∀ v, cycle v → ∃ x, closed x ∧ q x = v)
    (reflect : ∀ x, closed x → (reduces (q x) ↔ fills x)) :
    (∀ x, closed x → fills x) ↔ (∀ v, cycle v → reduces v) := by
  constructor
  · intro h v hv
    obtain ⟨x,hx,rfl⟩ := lift v hv
    exact (reflect x hx).mpr (h x hx)
  · intro h x hx
    exact (reflect x hx).mp (h _ (map x hx))

theorem descend (size : α → Nat) (cycle solved : α → Prop)
    (base : ∀ x, cycle x → size x ≤ 5 → solved x)
    (step : ∀ x, cycle x → 5 < size x → solved x ∨
      ∃ (y z : α) (a b s : Nat), cycle y ∧ cycle z ∧ size x = a+b ∧
        s < min a b ∧ size y ≤ a+s ∧ size z ≤ b+s ∧
        (solved y → solved z → solved x))
    (x : α) (ok : cycle x) : solved x := by
  by_cases h : size x ≤ 5
  · exact base x ok h
  · rcases step x ok (by omega) with done | ⟨y,z,a,b,s,hy,hz,e,h₁,h₂,h₃,f⟩
    · exact done
    · exact f (descend size cycle solved base step y hy)
        (descend size cycle solved base step z hz)
termination_by size x
decreasing_by all_goals omega

theorem correction (a b : α) (Inv : Test α → Prop)
    (c u : Form α) (fc : FiniteChain c) (fu : FiniteChain u)
    (cl : ∀ f, d c f = 0)
    (fill : ∀ f, Inv f → d u f = h a (h b c) f) :
    ∃ w, FiniteChain w ∧ (∀ f, Inv f → w f = 0) ∧
      ∀ f, d w f = h b c f - h a c f := by
  refine ⟨fun f => h a (h b c) f - d u f, .sub (finite_h a (finite_h b fc)) (finite_d fu), ?_, ?_⟩
  · intro f hf
    change h a (h b c) f - d u f = 0
    rw [fill f hf, Int.sub_self]
  · intro f
    have h₁ := contraction a (finite_h b fc) f
    have h₂ := contraction b fc (fun w => f (a :: w))
    have h₃ := cl (fun w => f (a :: b :: w))
    have h₄ := dd fu f
    dsimp only [h, d] at *
    omega
end Reduced

#print axioms Reduced.coneLift
#print axioms Reduced.quotient
#print axioms Reduced.compare
#print axioms Reduced.descend
#print axioms Reduced.correction
