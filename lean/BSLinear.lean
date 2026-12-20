/-
  Campaign 3: corrected linear statements and abstract chain-level implications.
  Core Lean only; coefficients in Int (rational statements follow by clearing denominators).
  No placeholders, no custom axioms (see #print axioms below).  The geometric bridge (that Bloch's cubical complex
  satisfies the hypotheses) is NOT formalised here; see proofs/P8.
-/
namespace BSLinear

/-- A finite Int-linear combination of functionals `V → Int`. -/
def comb {V : Type} : List (Int × (V → Int)) → V → Int
  | [] => fun _ => 0
  | (c, r) :: rest => fun x => c * r x + comb rest x

theorem comb_vanish {V : Type} (L : List (Int × (V → Int))) (e : V)
    (h : ∀ p ∈ L, p.2 e = 0) : comb L e = 0 := by
  induction L with
  | nil => rfl
  | cons p rest ih =>
    obtain ⟨c, r⟩ := p
    have h1 : r e = 0 := h (c, r) (List.Mem.head _)
    have h2 : comb rest e = 0 := ih (fun q hq => h q (List.Mem.tail _ hq))
    show c * r e + comb rest e = 0
    rw [h1, h2, Int.mul_zero]; rfl

/-- Corrected SA-2 (detection is impossible): if `e` lies in the kernel of every row, any functional
    in the row span vanishes at `e`, whatever word produced it.  Transferred control (a nonzero
    forced functional vanishing at `e`) is NOT excluded, and is realised by the swap example. -/
theorem no_detection {V : Type} (rows : List (Int × (V → Int))) (f : V → Int) (e : V)
    (hker : ∀ p ∈ rows, p.2 e = 0) (hspan : ∀ x, f x = comb rows x) : f e = 0 := by
  rw [hspan]; exact comb_vanish rows e hker

/-- Words of operators act by composition (rightmost first is irrelevant for invariance). -/
def applyWord {V : Type} : List (V → V) → V → V
  | [] => id
  | A :: w => fun x => A (applyWord w x)

theorem word_preserves {V : Type} (U : V → Prop) (w : List (V → V))
    (hU : ∀ A ∈ w, ∀ u, U u → U (A u)) : ∀ u, U u → U (applyWord w u) := by
  induction w with
  | nil => intro u hu; exact hu
  | cons A rest ih =>
    intro u hu
    exact hU A (List.Mem.head _) _ (ih (fun B hB => hU B (List.Mem.tail _ hB)) u hu)

/-- SA* (no invertibility needed): rows that annihilate an invariant subspace `U` still annihilate
    `U` after composition with any word; hence a target nonzero somewhere on `U` is never in the span
    of the word-closure of the rows. -/
theorem sa_star {V : Type} (U : V → Prop) (ops : List (V → V))
    (hinv : ∀ A ∈ ops, ∀ u, U u → U (A u))
    (closure : List (Int × (V → Int)))
    (hcl : ∀ p ∈ closure, ∃ r : V → Int, ∃ w : List (V → V),
        (∀ A ∈ w, A ∈ ops) ∧ (∀ u, U u → r u = 0) ∧ ∀ x, p.2 x = r (applyWord w x))
    (t : V → Int) (u0 : V) (hu0 : U u0) (ht : t u0 ≠ 0) :
    ¬ (∀ x, t x = comb closure x) := by
  intro hspan
  apply ht
  rw [hspan]
  apply comb_vanish
  intro p hp
  obtain ⟨r, w, hw, hr, hp2⟩ := hcl p hp
  rw [hp2]
  exact hr _ (word_preserves U w (fun A hA => hinv A (hw A hA)) u0 hu0)

/-- Dual witness certificate: a functional killing every library boundary and taking value 1 on the
    target shows the target is not an integer combination of library boundaries. -/
theorem dual_witness {C : Type} [Add C] [OfNat C 0] (lam : C → Int)
    (hadd : ∀ a b, lam (a + b) = lam a + lam b) (h0 : lam 0 = 0)
    (bdry : List C) (hkill : ∀ b ∈ bdry, lam b = 0) (z : C) (hz : lam z = 1) :
    ∀ cs : List C, (∀ c ∈ cs, c ∈ bdry) → cs.foldr (· + ·) 0 ≠ z := by
  have key : ∀ cs : List C, (∀ c ∈ cs, c ∈ bdry) → lam (cs.foldr (· + ·) 0) = 0 := by
    intro cs
    induction cs with
    | nil => intro _; exact h0
    | cons c rest ih =>
      intro hcs
      show lam (c + rest.foldr (· + ·) 0) = 0
      rw [hadd, hkill c (hcs c (List.Mem.head _)), ih (fun d hd => hcs d (List.Mem.tail _ hd))]
      rfl
  intro cs hcs heq
  have h := key cs hcs
  rw [heq, hz] at h
  exact absurd h (by decide)

/-- Contraction implies vanishing of homology (integral form, no division):
    if d5 h4 + h3 d4 = m * id on 4-chains, every closed 4-chain z satisfies d5 (h4 z) = m * z. -/
theorem contraction_kills {C3 C4 C5 : Type} [Add C4] [OfNat C3 0]
    (d4 : C4 → C3) (d5 : C5 → C4) (h4 : C4 → C5) (h3 : C3 → C4) (smul : Int → C4 → C4)
    (zero4 : C4) (hh3 : h3 0 = zero4) (hadd0 : ∀ a : C4, a + zero4 = a) (m : Int)
    (homotopy : ∀ z, d5 (h4 z) + h3 (d4 z) = smul m z) :
    ∀ z, d4 z = 0 → d5 (h4 z) = smul m z := by
  intro z hz
  have := homotopy z
  rw [hz, hh3, hadd0] at this
  exact this

/-- Projected contraction: d5 h4 + h3 d4 = m * pi on 4-chains kills the projected part of
    every closed 4-chain up to the integer m. -/
theorem projected_contraction_kills {C3 C4 C5 : Type} [Add C4] [OfNat C3 0]
    (d4 : C4 → C3) (d5 : C5 → C4) (h4 : C4 → C5) (h3 : C3 → C4) (pim : C4 → C4)
    (zero4 : C4) (hh3 : h3 0 = zero4) (hadd0 : ∀ a : C4, a + zero4 = a)
    (homotopy : ∀ z, d5 (h4 z) + h3 (d4 z) = pim z) :
    ∀ z, d4 z = 0 → d5 (h4 z) = pim z := by
  intro z hz
  have := homotopy z
  rw [hz, hh3, hadd0] at this
  exact this

/-- The swap example of the corrected SA-2, checked by evaluation:
    R = (0,1), t = (1,0), A = swap.  tA = (0,1) = R is forced and nonzero, yet (tA)(e1) = 0. -/
def swapA : Int × Int → Int × Int := fun v => (v.2, v.1)
def rowR : Int × Int → Int := fun v => v.2
def tgt : Int × Int → Int := fun v => v.1

theorem swap_transferred :
    (∀ v, tgt (swapA v) = rowR v) ∧ rowR (1, 0) = 0 ∧ tgt (1, 0) = 1 ∧ tgt (swapA (0, 1)) ≠ 0 := by
  refine ⟨fun v => rfl, rfl, rfl, by decide⟩

end BSLinear

#print axioms BSLinear.no_detection
#print axioms BSLinear.sa_star
#print axioms BSLinear.dual_witness
#print axioms BSLinear.contraction_kills
#print axioms BSLinear.projected_contraction_kills
#print axioms BSLinear.swap_transferred
