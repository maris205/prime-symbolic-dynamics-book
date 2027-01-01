import Init

/-!
Shared-denominator arithmetic and the three-translation recursion.
The first part compares integer frequency labels. The second part sums
over all length-L words on {0,1,2}, retaining the multiplicity of each
translation index. Analytic weights and the full spectrum are not modeled.
-/

namespace PrimeSieve.SharedDenominator

section Orders

variable {P q q' G G' k k' j : Int}

/-- With q = P*q', precisely the orders P*k have the same frequency. -/
theorem order_iff (hq : q = P*q') (hne : q' ≠ 0) :
    k'*q' = k*q ↔ k' = P*k := by
  rw [hq, ← Int.mul_assoc, Int.mul_comm k P]
  exact ⟨Int.eq_of_mul_eq_mul_right hne, congrArg (fun x => x*q')⟩

theorem nonmultiple_misses (hq : q = P*q') (hne : q' ≠ 0) (h : ¬ P ∣ k') :
    ∀ u : Int, k'*q' ≠ u*q := by
  intro u hu
  exact h ⟨u, (order_iff hq hne).mp hu⟩

/-- The matching order also preserves each spatial translation phase label. -/
theorem common_labels (hq : q = P*q') (hg : G' = P*G) (hk : k' = P*k) :
    k'*q' = k*q ∧ k'*j*G = k*j*G' := by
  subst k' q G'
  constructor
  · rw [Int.mul_comm P k, Int.mul_assoc]
  · rw [← Int.mul_assoc (k*j), Int.mul_comm (k*j) P, Int.mul_assoc P k]

theorem hit_iff (hq : q = P*q') (hg : G' = P*G) (hne : q' ≠ 0) :
    (∃ u : Int, k'*q' = u*q ∧ ∀ i : Int, k'*i*G = u*i*G') ↔ P ∣ k' := by
  constructor
  · rintro ⟨u, hu, _⟩
    exact ⟨u, (order_iff hq hne).mp hu⟩
  · rintro ⟨u, hu⟩
    exact ⟨u, (common_labels (j := 0) hq hg hu).1,
      fun i => (common_labels (j := i) hq hg hu).2⟩

end Orders

section Translations

/-- Weighted sum of f over the three shifts at each step, without division by 3. -/
def walk : Nat → (Nat → Int) → Nat → Int
  | 0 => fun f n => f n
  | L+1 => fun f n => walk L f n + walk L f (n+1) + walk L f (n+2)

variable {f : Nat → Int} {r : Int}

/-- The multiplicity of a given endpoint is a nonnegative integer. -/
theorem count_nonneg (L n i : Nat) :
    0 ≤ walk L (fun x => if x = i then 1 else 0) n := by
  induction L generalizing n with
  | zero => simp only [walk]; split <;> omega
  | succ L ih =>
    simp only [walk]
    have := ih n
    have h₁ := ih (n+1)
    have h₂ := ih (n+2)
    omega

theorem count_pos (L n i : Nat) :
    0 < walk L (fun x => if x = i then 1 else 0) n ↔ n ≤ i ∧ i ≤ n+2*L := by
  induction L generalizing n with
  | zero => simp only [walk]; split <;> omega
  | succ L ih =>
    simp only [walk]
    have h₀ := ih n
    have h₁ := ih (n+1)
    have h₂ := ih (n+2)
    have p₀ := count_nonneg L n i
    have p₁ := count_nonneg L (n+1) i
    have p₂ := count_nonneg L (n+2) i
    omega

/-- Multiplicity of z^i in the expansion by words. -/
def coeff (L i : Nat) : Int := walk L (fun x => if x = i then 1 else 0) 0

theorem positive_coeff (L i : Nat) : 0 < coeff L i ↔ i ≤ 2*L := by
  simp [coeff, count_pos]

theorem coeff_zero (L i : Nat) : coeff L i = 0 ↔ 2*L < i := by
  have h : 0 ≤ coeff L i := count_nonneg L 0 i
  have := positive_coeff L i
  omega

/-- A one-step multiplier iterates exactly. -/
theorem mode (h : ∀ x, f x + f (x+1) + f (x+2) = r*f x) (L n : Nat) :
    walk L f n = r^L * f n := by
  induction L generalizing n with
  | zero => simp [walk, Int.pow_zero]
  | succ L ih =>
    simp only [walk, ih]
    rw [← Int.mul_add, ← Int.mul_add, h, Int.pow_succ, Int.mul_assoc]

/-- Polynomial evaluation, retaining repeated words at the same endpoint. -/
def F (L : Nat) (z : Int) : Int := walk L (fun n => z^n) 0

theorem polynomial (L : Nat) (z : Int) : F L z = (1+z+z*z)^L := by
  have h : ∀ x : Nat, z^x + z^(x+1) + z^(x+2) = (1+z+z*z)*z^x := by
    intro x
    rw [Int.mul_comm (1+z+z*z), Int.mul_add, Int.mul_add, Int.mul_one,
      ← Int.mul_assoc, Int.pow_succ z (x+1), Int.pow_succ z x]
  have he := mode (f := fun n => z^n) h L 0
  simpa [F, Int.pow_zero] using he

theorem at_one (L : Nat) : F L 1 = 3^L := by
  rw [polynomial]
  rfl

theorem at_neg_one (L : Nat) : F L (-1) = 1 := by
  rw [polynomial, show (1 : Int) + (-1) + (-1)*(-1) = 1 by decide]
  induction L with
  | zero => exact Int.pow_zero 1
  | succ L ih => rw [Int.pow_succ, ih, Int.one_mul]

/-- Equal multiplicity of all three residue classes after the first step. -/
theorem residue_counts (L n i : Nat) (hi : i < 3) :
    walk (L+1) (fun x => if x % 3 = i then 1 else 0) n = 3^L := by
  induction L generalizing n with
  | zero =>
    simp only [walk, Int.pow_zero]
    split <;> split <;> split <;> omega
  | succ L ih =>
    rw [walk]
    dsimp only
    rw [ih, ih, ih, Int.pow_succ]
    omega

/-- Multiplication by the formal cubic root z in the basis (1,z),
using z² = -1-z. -/
def cubic : Nat → Int × Int
  | 0 => (1,0)
  | n+1 => (-(cubic n).2, (cubic n).1 - (cubic n).2)

theorem cubic_cancel (n : Nat) :
    (cubic n).1 + (cubic (n+1)).1 + (cubic (n+2)).1 = 0 ∧
    (cubic n).2 + (cubic (n+1)).2 + (cubic (n+2)).2 = 0 := by
  simp only [cubic]
  omega

theorem zero_mode (h : ∀ x, f x + f (x+1) + f (x+2) = 0) (L n : Nat) :
    walk (L+1) f n = 0 := by
  have he := mode (f := f) (r := 0) (by intro x; rw [h, Int.zero_mul]) (L+1) n
  rw [he, Int.pow_succ, Int.mul_zero, Int.zero_mul]

/-- F at either primitive cubic root, in coordinates, for positive depth. -/
theorem at_cubic (L : Nat) :
    (walk (L+1) (fun n => (cubic n).1) 0, walk (L+1) (fun n => (cubic n).2) 0) =
      (0,0) := by
  rw [zero_mode (f := fun n => (cubic n).1) (fun x => (cubic_cancel x).1),
      zero_mode (f := fun n => (cubic n).2) (fun x => (cubic_cancel x).2)]

end Translations

#print axioms order_iff
#print axioms nonmultiple_misses
#print axioms common_labels
#print axioms hit_iff
#print axioms count_nonneg
#print axioms count_pos
#print axioms positive_coeff
#print axioms coeff_zero
#print axioms mode
#print axioms polynomial
#print axioms at_one
#print axioms at_neg_one
#print axioms residue_counts
#print axioms cubic_cancel
#print axioms zero_mode
#print axioms at_cubic

end PrimeSieve.SharedDenominator
