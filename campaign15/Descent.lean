/- Abstract arithmetic of binary splitting. No hypothesis that a cut
   exists on the full projective complex is added. -/
namespace ShortCut

theorem smaller (a b l r : Nat) (ha : 2 ≤ a) (hb : 2 ≤ b)
    (hl : l ≤ a + 1) (hr : r ≤ b + 1) :
    l < a + b ∧ r < a + b ∧ (l - 2) + (r - 2) ≤ a + b - 2 := by omega

theorem signedSplit (A B W P Q : Int) (left : P = A - W) (right : Q = B + W) :
    P + Q = A + B := by omega

variable {α : Type}

/-- An induction principle on whichever domain admits the short cuts. -/
theorem finite (size : α → Nat) (valid solved : α → Prop)
    (base : ∀ x, valid x → size x ≤ 5 → solved x)
    (step : ∀ x, valid x → 5 < size x →
      ∃ (y z : α) (a b : Nat), valid y ∧ valid z ∧ size x = a+b ∧
        2 ≤ a ∧ 2 ≤ b ∧ size y ≤ a+1 ∧ size z ≤ b+1 ∧
        (solved y → solved z → solved x))
    (x : α) (ok : valid x) : solved x := by
  by_cases h : size x ≤ 5
  · exact base x ok h
  · obtain ⟨y,z,a,b,hy,hz,e,ha,hb,hl,hr,p⟩ := step x ok (by omega)
    have ⟨u,v,_⟩ := smaller a b (size y) (size z) ha hb hl hr
    exact p (finite size valid solved base step y hy)
      (finite size valid solved base step z hz)
termination_by size x
decreasing_by all_goals omega

end ShortCut
#print axioms ShortCut.smaller
#print axioms ShortCut.signedSplit
#print axioms ShortCut.finite
