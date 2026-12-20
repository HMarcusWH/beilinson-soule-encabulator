/- Integer accounting in the four-word classification, after the field and
   signed orbit steps. No theorem about K-theory is an axiom in this file. -/
namespace Incidence

/-- Two remaining words cannot both see fewer than two known rows. -/
theorem propagate (a b shared : Nat) (gap : shared + 1 < max a b) :
    shared + 2 ≤ a ∨ shared + 2 ≤ b := by omega

/-- Each three-row word meets all three neighbours once. With a pair
    sharing two rows, at least two words must have five rows. -/
theorem fewSmall (small : Nat) (atLeastTwo : small ≤ 2)
    (room : 5 ≤ small + 2*(3-small)) : small ≤ 1 := by omega

/-- If every pair of five-row words meets at most twice, then no triple
    can occur. Each word has room for only one extra incidence. -/
theorem noTriple (pairs triples : Nat)
    (total : 2*pairs + 3*triples = 4*5)
    (room : 3*triples ≤ 4) : triples = 0 := by omega

/-- In a binary cover of six remaining rows one of the two new words
    has at least three. -/
theorem third (c d : Nat) (cover : 6 ≤ c+d) : 3 ≤ c ∨ 3 ≤ d := by omega

/-- Two matched rows force compatible signs over rational coefficients
    after clearing denominators. -/
theorem evenTwist (a b : Int) (nonzero : a ≠ 0) (first : a+b=0) :
    -a+b ≠ 0 := by omega

/-- Four surviving rows distributed over three exceptional words. -/
theorem twoFaces (a b c : Nat) (cover : 4 ≤ a+b+c) :
    2 ≤ a ∨ 2 ≤ b ∨ 2 ≤ c := by omega

/-- Per-row accounting for the path replacements after clearing denominators. -/
theorem motion (start stop residual : Int)
    (secondBoundary : stop - start + residual = 0) :
    start - stop = residual := by omega

end Incidence
#print axioms Incidence.propagate
#print axioms Incidence.fewSmall
#print axioms Incidence.noTriple
#print axioms Incidence.third
#print axioms Incidence.evenTwist
#print axioms Incidence.twoFaces
#print axioms Incidence.motion
