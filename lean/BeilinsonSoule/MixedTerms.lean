/-
  Step 2 of the reduction in campaign22/PLAN.md §3: mixed terms cannot hide a condition.

  Setting. `M = C ⊕ U` (rationalized units of `R`, and the free space on the monic irreducibles of
  `R[t]`), written in a basis indexed by `C ⊕ U`. An element of `Λ²M ⊗ M` is an array `T i j k`,
  alternating in `i j`. For a finite sum of symbols, `T = Θ v` with `Θ[f] = (f ∧ (1 - f)) ⊗ f`.

  Hypotheses, each a fact about `T = Θ v` that the plan states:
  * `slice`: each slice `T · · k` lies in `W`, the span of the wedges `f ∧ (1 - f)`;
  * `wedge`: the wedge observation, that an element of `W` with zero `Λ²U` part lies in `Λ²C`
    (proved in the plan from tame symbols; see `wedgeObservation_of_tame` below);
  * `alt`: `T i i k = 0`;
  * `mul`: total exterior multiplication kills `T`, since `f ∧ (1 - f) ∧ f = 0`; on distinct
    indices this is `T i j k + T j k i + T k i j = 0`;
  * `J`: `J v = 0`, that is, the `Λ²U ⊗ U` block of `T` vanishes.

  Conclusion: every entry of `T` with an index in `U` vanishes, so `T ∈ Λ²C ⊗ C`.
  The converse direction of Step 2 is immediate and not stated.

  The theorem is over any additive commutative group of coefficients and any index types.
  Field theory enters only through `wedge`; `wedgeObservation_of_tame` reduces it to the two
  tame-symbol facts that the plan cites.
-/
import Mathlib.Algebra.Group.Basic

namespace BeilinsonSoule

variable {C U A : Type*} [AddCommGroup A]

/-- A basis index lies in the `U` summand. -/
def IsU : C ⊕ U → Prop
  | .inl _ => False
  | .inr _ => True

/-- The wedge observation for a set `W` of elements of `Λ²M`, written as arrays. -/
def WedgeObservation (W : Set (C ⊕ U → C ⊕ U → A)) : Prop :=
  ∀ w ∈ W, (∀ a b : U, w (.inr a) (.inr b) = 0) → ∀ i j, (IsU i ∨ IsU j) → w i j = 0

/-- **Step 2.** If `J v = 0` then `Θ v` lies in `Λ²C ⊗ C`. -/
theorem mixed_terms (W : Set (C ⊕ U → C ⊕ U → A)) (wedge : WedgeObservation W)
    (T : C ⊕ U → C ⊕ U → C ⊕ U → A)
    (slice : ∀ k, (fun i j => T i j k) ∈ W)
    (alt : ∀ i k, T i i k = 0)
    (mul : ∀ i j k, i ≠ j → j ≠ k → i ≠ k → T i j k + T j k i + T k i j = 0)
    (J : ∀ a b c : U, T (.inr a) (.inr b) (.inr c) = 0) :
    ∀ i j k, (IsU i ∨ IsU j ∨ IsU k) → T i j k = 0 := by
  -- (a) Slices ending in `U` have zero `UU` part by `J`, hence lie in `Λ²C`.
  have hA : ∀ (c : U) i j, (IsU i ∨ IsU j) → T i j (.inr c) = 0 :=
    fun c => wedge _ (slice _) (fun a b => J a b c)
  -- (b) The `Λ²U ⊗ C` block vanishes: its exterior product has two `U` factors.
  have hB : ∀ (c : C) (a b : U), T (.inr a) (.inr b) (.inl c) = 0 := by
    intro c a b
    by_cases hab : a = b
    · subst hab; exact alt _ _
    · have h := mul (.inr a) (.inr b) (.inl c) (fun h => hab (Sum.inr.inj h))
        Sum.inr_ne_inl Sum.inr_ne_inl
      rw [hA a (.inr b) (.inl c) (Or.inl trivial), hA b (.inl c) (.inr a) (Or.inr trivial),
        add_zero, add_zero] at h
      exact h
  -- (c) So slices ending in `C` also have zero `UU` part, hence lie in `Λ²C`.
  have hC : ∀ (c : C) i j, (IsU i ∨ IsU j) → T i j (.inl c) = 0 :=
    fun c => wedge _ (slice _) (fun a b => hB c a b)
  -- (d) The `Λ²C ⊗ U` block vanishes: its exterior product has one `U` factor.
  have hD : ∀ (c : U) (a b : C), T (.inl a) (.inl b) (.inr c) = 0 := by
    intro c a b
    by_cases hab : a = b
    · subst hab; exact alt _ _
    · have h := mul (.inl a) (.inl b) (.inr c) (fun h => hab (Sum.inl.inj h))
        Sum.inl_ne_inr Sum.inl_ne_inr
      rw [hC a (.inl b) (.inr c) (Or.inr trivial), hC b (.inr c) (.inl a) (Or.inl trivial),
        add_zero, add_zero] at h
      exact h
  intro i j k h
  cases k with
  | inr c =>
    cases i with
    | inr a => exact hA c _ _ (Or.inl trivial)
    | inl a =>
      cases j with
      | inr b => exact hA c _ _ (Or.inr trivial)
      | inl b => exact hD c a b
  | inl c =>
    have hij : IsU i ∨ IsU j := by
      rcases h with h | h | h
      · exact Or.inl h
      · exact Or.inr h
      · exact absurd h id
    exact hC c i j hij

/-- **The wedge observation from tame symbols.** For each `p : U` let `τ p` be the tame symbol at
`p`, landing in the rationalized units `V p` of the residue field. The plan uses two facts:
* `steinberg`: `τ p` vanishes on `W`, since each `f ∧ (1 - f)` has trivial tame symbol;
* `units`: on an element with zero `Λ²U` part, `τ p` sees the column `c ↦ w (c, p)` through the map
  `R^× ⊗ ℚ → κ(p)^× ⊗ ℚ`, which is injective (`inj`), and `col p` determines that column.
With `w` alternating, these give the wedge observation. -/
theorem wedgeObservation_of_tame {V : U → Type*} [∀ p, AddCommGroup (V p)]
    {Col : Type*} [AddCommGroup Col]
    (W : Set (C ⊕ U → C ⊕ U → A))
    (alternating : ∀ w ∈ W, ∀ i j, w i j = - w j i)
    (τ : ∀ p : U, (C ⊕ U → C ⊕ U → A) → V p)
    (col : U → (C ⊕ U → C ⊕ U → A) → Col)
    (ι : ∀ p : U, Col → V p)
    (steinberg : ∀ p, ∀ w ∈ W, τ p w = 0)
    (units : ∀ p, ∀ w ∈ W, (∀ a b : U, w (.inr a) (.inr b) = 0) → τ p w = ι p (col p w))
    (inj : ∀ p x, ι p x = 0 → x = 0)
    (column : ∀ p w, col p w = 0 → ∀ c : C, w (.inl c) (.inr p) = 0) :
    WedgeObservation W := by
  intro w hw hUU i j hij
  have hcol : ∀ (c : C) (p : U), w (.inl c) (.inr p) = 0 := fun c p =>
    column p w (inj p _ ((units p w hw hUU).symm.trans (steinberg p w hw))) c
  cases i with
  | inr a =>
    cases j with
    | inr b => exact hUU a b
    | inl c => rw [alternating w hw, hcol c a, neg_zero]
  | inl c =>
    cases j with
    | inr b => exact hcol c b
    | inl d =>
      rcases hij with h | h
      · exact absurd h id
      · exact absurd h id

/-- Step 2 with the wedge observation discharged by the tame-symbol facts. -/
theorem mixed_terms_of_tame {V : U → Type*} [∀ p, AddCommGroup (V p)]
    {Col : Type*} [AddCommGroup Col]
    (W : Set (C ⊕ U → C ⊕ U → A))
    (alternating : ∀ w ∈ W, ∀ i j, w i j = - w j i)
    (τ : ∀ p : U, (C ⊕ U → C ⊕ U → A) → V p)
    (col : U → (C ⊕ U → C ⊕ U → A) → Col)
    (ι : ∀ p : U, Col → V p)
    (steinberg : ∀ p, ∀ w ∈ W, τ p w = 0)
    (units : ∀ p, ∀ w ∈ W, (∀ a b : U, w (.inr a) (.inr b) = 0) → τ p w = ι p (col p w))
    (inj : ∀ p x, ι p x = 0 → x = 0)
    (column : ∀ p w, col p w = 0 → ∀ c : C, w (.inl c) (.inr p) = 0)
    (T : C ⊕ U → C ⊕ U → C ⊕ U → A)
    (slice : ∀ k, (fun i j => T i j k) ∈ W)
    (alt : ∀ i k, T i i k = 0)
    (mul : ∀ i j k, i ≠ j → j ≠ k → i ≠ k → T i j k + T j k i + T k i j = 0)
    (J : ∀ a b c : U, T (.inr a) (.inr b) (.inr c) = 0) :
    ∀ i j k, (IsU i ∨ IsU j ∨ IsU k) → T i j k = 0 :=
  mixed_terms W
    (wedgeObservation_of_tame W alternating τ col ι steinberg units inj column) T slice alt mul J

end BeilinsonSoule

#print axioms BeilinsonSoule.mixed_terms_of_tame
