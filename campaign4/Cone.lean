/-
  Uniform contraction for ordered deletion chains evaluated on arbitrary
  integer test functions. The dictionary to geometric faces is external.
-/
namespace Cone
variable {α : Type}

def δ (f : List α → Int) : List α → Int
  | [] => 0
  | a :: xs => f xs - δ (fun ys => f (a :: ys)) xs

theorem square_zero (f : List α → Int) (xs : List α) : δ (δ f) xs = 0 := by
  induction xs generalizing f with
  | nil => rfl
  | cons a xs ih =>
    have sub (g h : List α → Int) (ws : List α) :
        δ (fun u => g u - h u) ws = δ g ws - δ h ws := by
      induction ws generalizing g h with
      | nil => rfl
      | cons b ws hh =>
        simp only [δ]
        rw [hh (fun us => g (b :: us)) (fun us => h (b :: us))]
        omega
    change δ f xs - δ (fun ys => f ys - δ (fun u => f (a :: u)) ys) xs = 0
    rw [sub f (δ (fun u => f (a :: u))) xs, ih]
    omega

abbrev Chain (β : Type) := List (Int × List β)
def eval (c : Chain α) (f : List α → Int) : Int :=
  match c with
  | [] => 0
  | (n,w)::cs => n * f w + eval cs f

def prepend (a : α) (c : Chain α) : Chain α :=
  c.map (fun p => (p.1, a :: p.2))

theorem cone (a : α) (c : Chain α) (f : List α → Int) :
    eval (prepend a c) (δ f) + eval c (δ (fun w => f (a :: w))) = eval c f := by
  induction c with
  | nil => rfl
  | cons p c ih =>
    obtain ⟨k,w⟩ := p
    change (k * (f w - δ (fun u => f (a :: u)) w) + eval (prepend a c) (δ f)) +
      (k * δ (fun u => f (a :: u)) w + eval c (δ (fun u => f (a :: u)))) =
      k * f w + eval c f
    rw [Int.mul_sub]
    omega

theorem fill (a : α) (c : Chain α) (closed : ∀ g, eval c (δ g) = 0) :
    ∀ f, eval (prepend a c) (δ f) = eval c f := by
  intro f
  have h := cone a c f
  rw [closed, Int.add_zero] at h
  exact h

-- h controls the effect on the second sign at the negative endpoint.
-- Z = (++ + +-) - (-+ + --), W = (++ + +-).
def axis (F : Bool → Bool → Int) (h e t : Bool) : Int :=
  F e t - F (!e) (if h then !t else t)
def Z (F : Bool → Bool → Int) : Int := F true true + F true false - (F false true + F false false)
def W (F : Bool → Bool → Int) : Int := F true true + F true false

theorem integral_face (F : Bool → Bool → Int) (h : Bool) :
    W (axis F h) = Z F := by
  cases h <;> simp [W, axis, Z] <;> omega
theorem signed_face (F : Bool → Bool → Int) (h : Bool) :
    Z (axis F h) = 2 * Z F := by
  cases h <;> simp [axis, Z] <;> omega

end Cone
#print axioms Cone.square_zero
#print axioms Cone.cone
#print axioms Cone.fill
#print axioms Cone.integral_face
#print axioms Cone.signed_face
