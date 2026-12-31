import Init

/-!
Arithmetic of two adjacent sieve periods a*b and b*c. At a common
height band the angular orders are proportional to the addresses.
Addresses in these lemmas are integers after common rescaling.
The integral and Fourier estimates are separate analytic arguments.
-/

namespace PrimeSieve.SharedHoles

/-- Equality of d/(a*b) and e/(b*c), written without division. -/
def sameBand (a b c d e : Nat) : Prop := d * (b*c) = e * (a*b)

/-- The common positive factor b cancels exactly. -/
theorem cancel_shared {a b c d e : Nat} (hb : 0 < b) :
    sameBand a b c d e ↔ d*c = e*a := by
  unfold sameBand
  rw [Nat.mul_comm b c, ← Nat.mul_assoc, ← Nat.mul_assoc]
  exact ⟨Nat.eq_of_mul_eq_mul_right hb, fun h => congrArg (· * b) h⟩

/-- Every common band is l/b when the two outer factors are coprime. -/
theorem shared_index {a b c d e : Nat}
    (ha : 0 < a) (hb : 0 < b) (hac : Nat.gcd a c = 1) :
    sameBand a b c d e ↔ ∃ l : Nat, d = a*l ∧ e = c*l := by
  rw [cancel_shared hb]
  constructor
  · intro h
    have hd : a ∣ d*c := by rw [h]; exact Nat.dvd_mul_left a e
    have had := Nat.dvd_gcd (Nat.dvd_mul_left a d) hd
    rw [Nat.gcd_mul_left, hac, Nat.mul_one] at had
    obtain ⟨l, hl⟩ := had
    refine ⟨l, hl, ?_⟩
    apply Nat.eq_of_mul_eq_mul_right ha
    rw [← h, hl]
    ac_rfl
  · rintro ⟨l, rfl, rfl⟩
    ac_rfl

/-- A nonmultiple of the lost factor has no partner in the next layer. -/
theorem private_index {a b c d e : Nat}
    (ha : 0 < a) (hb : 0 < b) (hac : Nat.gcd a c = 1) (hd : ¬ a ∣ d) :
    ¬ sameBand a b c d e := by
  intro h
  obtain ⟨l, hl, _⟩ := (shared_index ha hb hac).mp h
  exact hd ⟨l, hl⟩

/-- The shared index l/b is integral precisely when b divides l. -/
theorem integral_index {a : Nat} (ha : 0 < a) (b l : Nat) :
    a*b ∣ a*l ↔ b ∣ l := by
  constructor
  · rintro ⟨v, hv⟩
    rw [Nat.mul_assoc] at hv
    exact ⟨v, Nat.eq_of_mul_eq_mul_left ha hv⟩
  · exact Nat.mul_dvd_mul_left a

/-- At adjacent dyadic addresses a common band requires 1 < k'/k < 4. -/
theorem order_range {X w w' k k' : Nat}
    (hk : 0 < k) (hw : X ≤ w ∧ w < 2*X)
    (hw' : 2*X ≤ w' ∧ w' < 4*X) (hr : k*w' = k'*w) :
    k < k' ∧ k' < 4*k := by
  constructor
  · have h := Nat.mul_lt_mul_of_pos_left (Nat.lt_of_lt_of_le hw.2 hw'.1) hk
    rw [hr] at h
    exact Nat.lt_of_mul_lt_mul_right h
  · have h := Nat.mul_lt_mul_of_pos_left hw'.2 hk
    rw [hr, Nat.mul_left_comm k 4 X, ← Nat.mul_assoc] at h
    exact Nat.lt_of_mul_lt_mul_right
      (Nat.lt_of_lt_of_le h (Nat.mul_le_mul_left (4*k) hw.1))

/-- With equal angular orders the two adjacent address intervals never meet. -/
theorem equal_order_excluded {X w w' k : Nat}
    (hk : 0 < k) (hw : X ≤ w ∧ w < 2*X)
    (hw' : 2*X ≤ w' ∧ w' < 4*X) : k*w' ≠ k*w := by
  intro h
  exact Nat.lt_irrefl k (order_range hk hw hw' h).1

/-- Matching U frequencies forces the earlier winding to be larger. -/
theorem winding_descent {q q' k k' : Nat}
    (hq' : 0 < q') (hk : k < k') (hu : k*q = k'*q') : q' < q := by
  have h := Nat.mul_lt_mul_of_pos_right hk hq'
  rw [← hu] at h
  exact Nat.lt_of_mul_lt_mul_left h

/-- The pair (k,j) = (1,2a), (2,c) gives the common band 2/b. -/
theorem double_band (a b c : Nat) :
    sameBand a b c (1*(2*a)) (2*c) ∧
    (1*(2*a))*b = 2*(a*b) ∧ (2*c)*b = 2*(b*c) := by
  unfold sameBand
  rw [Nat.one_mul]
  exact ⟨by ac_rfl, by ac_rfl, by ac_rfl⟩

/-- Each address in the first interval doubles into the second one. -/
theorem double_address {X w : Nat} (hw : X ≤ w ∧ w < 2*X) :
    2*X ≤ 2*w ∧ 2*w < 4*X ∧ 1*(2*w) = 2*w := by
  omega

/-- The earlier order k' lies strictly between k/4 and k. A partner
at product index 2*k would therefore require 2 < j < 8. -/
theorem partner_range {k k' j : Nat} (hr : k' < k ∧ k < 4*k')
    (he : k'*j = 2*k) : 2 < j ∧ j < 8 := by
  constructor
  · apply Nat.lt_of_mul_lt_mul_left (a := k')
    rw [he, Nat.mul_comm k' 2]
    omega
  · apply Nat.lt_of_mul_lt_mul_left (a := k')
    rw [he, Nat.mul_comm k' 8]
    omega

/-- Excluding 2, 3, 5 and 7 from k rules out all five partner indices. -/
theorem partner_divisor_excluded {k j : Nat}
    (h2 : ¬ 2 ∣ k) (h3 : ¬ 3 ∣ k) (h5 : ¬ 5 ∣ k) (h7 : ¬ 7 ∣ k)
    (hj : 2 < j ∧ j < 8) : ¬ j ∣ 2*k := by
  rintro ⟨v, hv⟩
  rcases (show j = 3 ∨ j = 4 ∨ j = 5 ∨ j = 6 ∨ j = 7 by omega) with
    h | h | h | h | h <;> subst j
  · exact h3 ⟨k-v, by omega⟩
  · exact h2 ⟨v, by omega⟩
  · exact h5 ⟨k-2*v, by omega⟩
  · exact h3 ⟨v, by omega⟩
  · exact h7 ⟨k-3*v, by omega⟩

/-- No earlier order in the adjacent address range can realize 2*k. -/
theorem no_earlier_partner {k k' : Nat}
    (h2 : ¬ 2 ∣ k) (h3 : ¬ 3 ∣ k) (h5 : ¬ 5 ∣ k) (h7 : ¬ 7 ∣ k)
    (hr : k' < k ∧ k < 4*k') : ¬ ∃ j : Nat, k'*j = 2*k := by
  rintro ⟨j, hj⟩
  apply partner_divisor_excluded h2 h3 h5 h7 (partner_range hr hj)
  rw [← hj]
  exact Nat.dvd_mul_left j k'

#print axioms cancel_shared
#print axioms shared_index
#print axioms private_index
#print axioms integral_index
#print axioms order_range
#print axioms equal_order_excluded
#print axioms winding_descent
#print axioms double_band
#print axioms double_address
#print axioms partner_range
#print axioms partner_divisor_excluded
#print axioms no_earlier_partner

end PrimeSieve.SharedHoles
