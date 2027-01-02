import Init

/-!
Signed offset arithmetic for two modes of one receiver, the four sign
classes and a quadratic cost identity. All identities are finite and
denominators have been cleared. No analytic estimates are assumed here.
-/

namespace PrimeSieve.JointModes

section Frequencies

variable {C G v h j D l : Int}

/-- A certificate for a multiplicative inverse modulo C. -/
def Invertible (C G : Int) : Prop := ∃ r : Int, C ∣ r * G - 1

theorem cancel_factor (hg : Invertible C G) (hj : C ∣ j * G) :
    C ∣ j := by
  obtain ⟨r, hr⟩ := hg
  have h₁ := Int.dvd_trans hj (Int.dvd_mul_left r (j * G))
  have h₂ := Int.dvd_trans hr (Int.dvd_mul_left j (r * G - 1))
  rw [Int.mul_sub, Int.mul_one, Int.mul_left_comm j r] at h₂
  have h₃ := Int.dvd_sub h₁ h₂
  rwa [Int.sub_sub_self] at h₃

/-- A harmonic scales both the centre and its signed offset. -/
theorem scaled_hit (h : Int) (hv : C ∣ G + v) :
    C ∣ h * G + h * v := by
  rw [← Int.mul_add]
  exact Int.dvd_trans hv (Int.dvd_mul_left _ _)

/-- With the modulus scaled as well the test is equivalent, e.g. for 3C. -/
theorem scaled_modulus (hh : h ≠ 0) :
    h * C ∣ h * G + h * v ↔ C ∣ G + v := by
  rw [← Int.mul_add]
  constructor
  · rintro ⟨t, ht⟩
    rw [Int.mul_assoc] at ht
    exact ⟨t, Int.eq_of_mul_eq_mul_left hh ht⟩
  · rintro ⟨t, ht⟩
    exact ⟨t, by rw [ht, Int.mul_assoc]⟩

/-- Reusing the same offset at the two centres is impossible. -/
theorem fixed_offset (hc : 3 < C) (hg : Invertible C G)
    (hv : C ∣ G + v) : ¬ C ∣ 3 * G + v := by
  intro h₃
  have hd := Int.dvd_sub h₃ hv
  rw [show 3 * G + v - (G + v) = 2 * G by omega] at hd
  have hl := Int.le_of_dvd (by decide : (0 : Int) < 2) (cancel_factor hg hd)
  omega

/-- If j/C = l/D and D is invertible modulo C, the row is integral. -/
theorem shared_row (hd : Invertible C D) (he : j * D = l * C) :
    C ∣ j := by
  apply cancel_factor hd
  rw [he]
  exact Int.dvd_mul_left _ _

/-- A nonintegral row cannot occur on another coprime grid. -/
theorem isolated_row (hd : Invertible C D) (hj : ¬ C ∣ j) :
    j * D ≠ l * C :=
  fun he => hj (shared_row hd he)

end Frequencies

/-- Summing the four classes eliminates the two mixed products.
The free baseline a permits rescaling the full first factor. -/
theorem sign_sum (a B x y u v : Int) :
    (a+x+y)*(B+u+v) + (a+x-y)*(B+u-v) +
    (a-x+y)*(B-u+v) + (a-x-y)*(B-u-v) =
      4*(a*B + x*u + y*v) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  omega

theorem four_classes (B x y u v : Int) :
    (2+x+y)*(B+u+v) + (2+x-y)*(B+u-v) +
    (2-x+y)*(B-u+v) + (2-x-y)*(B-u-v) =
      8*B + 4*(x*u) + 4*(y*v) := by
  rw [sign_sum]
  omega

/-- The product mask of the joint table, with the omitted fourth term
in the density exactly orthogonal to its mixed spatial harmonic. -/
theorem product_mask (B x y u v : Int) :
    (1+x)*(1+y)*(B+u+v) + (1+x)*(1-y)*(B+u-v) +
    (1-x)*(1+y)*(B-u+v) + (1-x)*(1-y)*(B-u-v) =
      4*(B + x*u + y*v) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
  omega

/-- A necessary parity check for a physical integer index.
Apply once to each coordinate after clearing the denominator. -/
theorem odd_factor_forced (u v b n : Int)
    (h : (2*u+1)*(2*v+1) = b*n) : ¬ (2 : Int) ∣ b := by
  rintro ⟨w, hw⟩
  rw [hw, Int.mul_assoc] at h
  simp only [Int.add_mul, Int.mul_add, Int.mul_one, Int.one_mul, Int.mul_assoc] at h
  omega

/-- Two dyadic address intervals with ratio at least three are disjoint.
Endpoints are scaled to integers, with 1.005 = 201/200. -/
theorem disjoint_windows (a b x : Int) (ha : 0 < a) (hs : 3*a ≤ b)
    (hx : 200*x ≤ 202*a) (hy : 201*b ≤ 400*x) : False := by
  omega

private theorem square (a : Int) : a^2 = a*a := by
  rw [show (2 : Nat) = 1+1 by rfl, Int.pow_succ,
      show (1 : Nat) = 0+1 by rfl, Int.pow_succ a 0, Int.pow_zero, Int.one_mul]

theorem sum_difference (A B : Int) :
    2 * (A^2 + B^2) = (A+B)^2 + (A-B)^2 := by
  simp only [square, Int.add_mul, Int.mul_add, Int.mul_sub, Int.sub_mul]
  omega

/-- The weighted sum of squares separates into a difference and
a weighted mean, with the factor w+z cleared. -/
theorem weighted_split (w z A B : Int) :
    (w+z) * (w*A^2 + z*B^2) = w*z*(A-B)^2 + (w*A+z*B)^2 := by
  simp only [square, Int.add_mul, Int.mul_add, Int.mul_sub, Int.sub_mul,
      Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

/-- A common correction leaves the difference untouched.
The residual square vanishes at the weighted mean. -/
theorem common_correction (w z A B t : Int) :
    (w+z) * (w*(A-t)^2 + z*(B-t)^2) =
      w*z*(A-B)^2 + (w*A+z*B-(w+z)*t)^2 := by
  rw [weighted_split, show A-t-(B-t) = A-B by omega]
  rw [show w*(A-t) + z*(B-t) = w*A+z*B-(w+z)*t by
    rw [Int.mul_sub, Int.mul_sub, Int.add_mul]
    omega]

#print axioms cancel_factor
#print axioms scaled_hit
#print axioms scaled_modulus
#print axioms fixed_offset
#print axioms shared_row
#print axioms isolated_row
#print axioms sign_sum
#print axioms four_classes
#print axioms product_mask
#print axioms odd_factor_forced
#print axioms disjoint_windows
#print axioms sum_difference
#print axioms weighted_split
#print axioms common_correction

end PrimeSieve.JointModes
