import Init

/-!
Finite index facts for the joint angular and lattice frequencies.
These identities do not assume Poisson summation or identify any
asymptotic amplitude.
-/

namespace PrimeSieve.JointReturn

variable {k j : Nat}

/-- k is the angular harmonic and j the positive lattice frequency. -/
theorem product_one (hk : 0 < k) (hj : 0 < j) :
    k*j = 1 ↔ k = 1 ∧ j = 1 := by
  have lo := Nat.le_mul_of_pos_right k hj
  have hi := Nat.le_mul_of_pos_left j hk
  constructor
  · intro eq
    omega
  · rintro ⟨rfl, rfl⟩
    rfl

theorem product_two (hk : 0 < k) (hj : 0 < j) :
    k*j = 2 ↔ (k = 1 ∧ j = 2) ∨ (k = 2 ∧ j = 1) := by
  constructor
  · intro eq
    have lo := Nat.le_mul_of_pos_right k hj
    rcases (show k = 1 ∨ k = 2 by omega) with rfl | rfl
    · rw [Nat.one_mul] at eq
      exact Or.inl ⟨rfl, eq⟩
    · rw [Nat.two_mul] at eq
      exact Or.inr ⟨rfl, by omega⟩
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> rfl

def sign (j : Nat) : Int := (-1 : Int)^j

theorem opposite_signs : sign 2 = 1 ∧ sign 1 = -1 ∧ sign 2 + sign 1 = 0 := by
  decide

theorem product_two_sign (hk : 0 < k) (hj : 0 < j) (eq : k*j = 2) :
    (k = 1 ∧ j = 2 ∧ sign j = 1) ∨ (k = 2 ∧ j = 1 ∧ sign j = -1) := by
  rcases (product_two hk hj).mp eq with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide

/-- A kick coordinate m can be signed. -/
def frequency (k q : Nat) (m : Int) : Nat × Int := (k*q, (k : Int)*m)

variable {q q' : Nat} {m m' : Int}

theorem match_two :
    frequency 1 q m = frequency 2 q' m' ↔ q = 2*q' ∧ m = 2*m' := by
  simp [frequency]

/-- The two opposite signs cancel for every common test of the
frequency vector exactly when both coordinates match. -/
theorem cancel_two_iff :
    (∀ f : Nat × Int → Int,
      sign 2 * f (frequency 1 q m) + sign 1 * f (frequency 2 q' m') = 0) ↔
    q = 2*q' ∧ m = 2*m' := by
  rw [← match_two]
  constructor
  · intro h
    have htest := h (fun v => if frequency 1 q m = v then 1 else 0)
    by_cases eq : frequency 1 q m = frequency 2 q' m'
    · exact eq
    · simp [eq, opposite_signs.1] at htest
  · intro eq f
    rw [eq, ← Int.add_mul, opposite_signs.2.2, Int.zero_mul]

/-- Floor increments needed when the width exponent is at most 1/3. -/
structure SparseFloor (a : Nat → Nat) : Prop where
  zero : a 0 = 0
  mono : ∀ s, a s ≤ a (s+1)
  span : ∀ s, a (s+3) ≤ a s + 1

private theorem mono_div {x y b : Nat} (hb : 0 < b) (h : x ≤ y) :
    x/b ≤ y/b :=
  (Nat.le_div_iff_mul_le hb).mpr (Nat.le_trans (Nat.div_mul_le_self x b) h)

/-- Rational floor schedules satisfy the increment hypotheses,
including the boundary case 3*u = v. -/
theorem rational_schedule (u v : Nat) (hv : 0 < v) (h : 3*u ≤ v) :
    SparseFloor (fun s => (s*u)/v) := by
  constructor
  · simp
  · intro s
    exact mono_div hv (Nat.mul_le_mul_right u (Nat.le_succ s))
  · intro s
    have hstep : (s+3)*u ≤ s*u+v := by
      rw [Nat.add_mul]
      exact Nat.add_le_add_left h _
    have hdiv := mono_div hv hstep
    rw [Nat.add_div_right _ hv] at hdiv
    exact hdiv

def exponent (a : Nat → Nat) (s : Nat) : Nat := s - a s

variable {a : Nat → Nat}

private theorem floor_step (h : SparseFloor a) (s : Nat) : a (s+1) ≤ a s + 1 :=
  Nat.le_trans (h.mono (s+1)) (Nat.le_trans (h.mono (s+2)) (h.span s))

private theorem floor_bound (h : SparseFloor a) (s : Nat) : a s ≤ s := by
  induction s with
  | zero => exact Nat.le_of_eq h.zero
  | succ s ih =>
    have step := floor_step h s
    omega

theorem exponent_step (h : SparseFloor a) (s : Nat) :
    exponent a s ≤ exponent a (s+1) ∧ exponent a (s+1) ≤ exponent a s + 1 := by
  have lo := h.mono s
  have hi := floor_step h s
  unfold exponent
  omega

theorem three_step (h : SparseFloor a) (s : Nat) :
    exponent a s + 2 ≤ exponent a (s+3) := by
  have bound := floor_bound h s
  have span := h.span s
  unfold exponent
  omega

private theorem monotone (h : SparseFloor a) {s t : Nat} (le : s ≤ t) :
    exponent a s ≤ exponent a t := by
  induction le with
  | refl => exact Nat.le_refl _
  | @step t _ ih => exact Nat.le_trans ih (exponent_step h t).1

private theorem two_step (h : SparseFloor a) (s : Nat) :
    exponent a s + 1 ≤ exponent a (s+2) := by
  have step := three_step h s
  have last : exponent a (s+3) ≤ exponent a (s+2) + 1 := (exponent_step h (s+2)).2
  omega

variable {s : Nat}

/-- A repeated exponent occurs exactly twice. -/
theorem repeated_pair (h : SparseFloor a) (eq : exponent a s = exponent a (s+1))
    (t : Nat) : exponent a t = exponent a s ↔ t = s ∨ t = s+1 := by
  constructor
  · intro hit
    by_cases lo : t < s
    · have gap := two_step h t
      have le := monotone h (show t+2 ≤ s+1 by omega)
      omega
    · by_cases hi : s+1 < t
      · have gap := two_step h s
        have le := monotone h (show s+2 ≤ t by omega)
        omega
      · omega
  · rintro (rfl | rfl)
    · rfl
    · exact eq.symm

/-- For s = 0 the lower neighboring exponent is absent. Writing the
lower equality by adding one avoids truncation of natural subtraction. -/
theorem lower_neighbor (h : SparseFloor a) (eq : exponent a s = exponent a (s+1))
    (t : Nat) : exponent a t + 1 = exponent a s ↔ t+1 = s := by
  constructor
  · intro hit
    by_cases lo : t+2 ≤ s
    · have gap := three_step h t
      have le := monotone h (show t+3 ≤ s+1 by omega)
      omega
    · by_cases hi : s ≤ t
      · have le := monotone h hi
        omega
      · omega
  · intro step
    subst s
    have gap := two_step h t
    have eq' : exponent a (t+1) = exponent a (t+2) := eq
    have le := (exponent_step h t).2
    omega

theorem upper_neighbor (h : SparseFloor a) (eq : exponent a s = exponent a (s+1))
    (t : Nat) : exponent a t = exponent a s + 1 ↔ t = s+2 := by
  constructor
  · intro hit
    by_cases hi : s+3 ≤ t
    · have gap := three_step h s
      have le := monotone h hi
      omega
    · by_cases lo : t ≤ s+1
      · have le := monotone h lo
        omega
      · omega
  · intro step
    subst t
    have gap := two_step h s
    have le : exponent a (s+2) ≤ exponent a (s+1) + 1 := (exponent_step h (s+1)).2
    omega

#print axioms product_one
#print axioms product_two
#print axioms opposite_signs
#print axioms product_two_sign
#print axioms match_two
#print axioms cancel_two_iff
#print axioms rational_schedule
#print axioms exponent_step
#print axioms three_step
#print axioms repeated_pair
#print axioms lower_neighbor
#print axioms upper_neighbor

/-!
Section 12.212. Use units of ε = 1/100000. If D ≤ a ε, the bound
4 (D + √(2 m (D + ε))) < b ε follows from positive slack and the
squared inequality below. This checks the integer constants only.
The recurrence for the norms is proved in the text.
-/

def dyadicStep (m a b : Nat) : Prop :=
  a + 1 < 100000 ∧ 4*a < b ∧
  16 * (2*m) * (a+1) * 100000 < (b-4*a)^2

/-- The first two old terms imply D₂ < 57/1000. -/
theorem dyadic_step_two : dyadicStep 2 4 5700 := by
  unfold dyadicStep
  decide

/-- The four old terms at the next step imply D₃ < 3. -/
theorem dyadic_step_four : dyadicStep 4 5700 300000 := by
  unfold dyadicStep
  decide

/-- At frequency 64 the eight old terms exceed four new ones,
the accumulated error and the allowed residual. -/
theorem dyadic_last_gap :
    4 * 100000 + 300000 + 1 < 8 * 100000 := by
  decide

/-- Undo the √2 normalization, use weight 8⁻³ and square ε. -/
theorem dyadic_floor_denominator :
    2 * 8^3 * 100000^2 = 1024 * 10^10 := by
  decide

#print axioms dyadic_step_two
#print axioms dyadic_step_four
#print axioms dyadic_last_gap
#print axioms dyadic_floor_denominator

end PrimeSieve.JointReturn
