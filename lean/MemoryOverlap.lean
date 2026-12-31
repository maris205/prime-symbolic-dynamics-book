import Init

/-!
Arithmetic of overlapping sieve memories. The periods are a*g and d*g,
with g the common factor and a,d the coprime outer factors. Band labels
and relative addresses use cross-products. The dyadic inequalities are
integer versions after common rescaling. No analytic estimate is assumed.
-/

namespace PrimeSieve.MemoryOverlap

/-- Equality k*j/(a*g) = k'*j'/(d*g) in cross-product form. -/
def sameBand (a d g k j k' j' : Nat) : Prop :=
  k*j * (d*g) = k'*j' * (a*g)

/-- A common positive memory factor cancels from the band equation. -/
theorem cancel_memory {a d g k j k' j' : Nat} (hg : 0 < g) :
    sameBand a d g k j k' j' ↔ k*j*d = k'*j'*a := by
  unfold sameBand
  rw [← Nat.mul_assoc, ← Nat.mul_assoc]
  exact ⟨Nat.eq_of_mul_eq_mul_right hg, fun h => congrArg (· * g) h⟩

/-- A coprime multiplier cannot supply a missing factor. -/
theorem coprime_cancel {a u v : Nat}
    (hc : Nat.gcd a v = 1) (h : a ∣ u*v) : a ∣ u := by
  have both := Nat.dvd_gcd (Nat.dvd_mul_left a u) h
  rw [Nat.gcd_mul_left, hc, Nat.mul_one] at both
  exact both

/-- All shared bands are l/g. Only the two outer factors must be coprime. -/
theorem shared_index {a d g k j k' j' : Nat}
    (ha : 0 < a) (hg : 0 < g) (hc : Nat.gcd a d = 1) :
    sameBand a d g k j k' j' ↔ ∃ l : Nat, k*j = a*l ∧ k'*j' = d*l := by
  rw [cancel_memory hg]
  constructor
  · intro he
    have h : a ∣ k*j*d := by rw [he]; exact Nat.dvd_mul_left _ _
    obtain ⟨l, hl⟩ := coprime_cancel hc h
    refine ⟨l, hl, ?_⟩
    apply Nat.eq_of_mul_eq_mul_right ha
    rw [← he, hl]
    ac_rfl
  · rintro ⟨l, hl, hl'⟩
    rw [hl, hl']
    ac_rfl

/-- When k is coprime to a, the earlier spatial index must carry a. -/
theorem spatial_dvd {a d g k j k' j' : Nat}
    (ha : 0 < a) (hg : 0 < g) (hc : Nat.gcd a d = 1)
    (hk : Nat.gcd a k = 1) (he : sameBand a d g k j k' j') : a ∣ j := by
  obtain ⟨l, hl, _⟩ := (shared_index ha hg hc).mp he
  apply coprime_cancel hk
  rw [Nat.mul_comm]
  exact ⟨l, hl⟩

/-- A smaller positive spatial index then has no partner at that layer. -/
theorem low_index_private {a d g k j k' j' : Nat}
    (ha : 0 < a) (hg : 0 < g) (hc : Nat.gcd a d = 1)
    (hk : Nat.gcd a k = 1) (hj : 0 < j ∧ j < a) :
    ¬ sameBand a d g k j k' j' := by
  intro he
  exact Nat.not_le_of_gt hj.2 (Nat.le_of_dvd hj.1 (spatial_dvd ha hg hc hk he))

/-- The ratio w'/w = k'/k between addresses h levels apart forces both
strict angular-order inequalities, including at dyadic boundaries. -/
theorem order_range {h X w w' k k' : Nat}
    (hk : 0 < k) (hw : X ≤ w ∧ w < 2*X)
    (hw' : 2^h*X ≤ w' ∧ w' < 2^(h+1)*X) (he : k*w' = k'*w) :
    2^h*k < 2*k' ∧ k' < 2*2^h*k := by
  constructor
  · have hkp : 0 < k' := by
      have hp : 0 < w' := Nat.lt_of_lt_of_le
        (Nat.mul_pos (Nat.two_pow_pos h) (show 0 < X by omega)) hw'.1
      have hp' := Nat.mul_pos hk hp
      rw [he] at hp'
      rcases Nat.eq_zero_or_pos k' with h0 | hpos
      · rw [h0, Nat.zero_mul] at hp'
        omega
      · exact hpos
    apply Nat.lt_of_mul_lt_mul_right (a := X)
    calc
      2^h*k*X = k*(2^h*X) := by ac_rfl
      _ ≤ k*w' := Nat.mul_le_mul_left k hw'.1
      _ = k'*w := he
      _ < k'*(2*X) := Nat.mul_lt_mul_of_pos_left hw.2 hkp
      _ = 2*k'*X := by ac_rfl
  · apply Nat.lt_of_mul_lt_mul_right (a := X)
    calc
      k'*X ≤ k'*w := Nat.mul_le_mul_left k' hw.1
      _ = k*w' := he.symm
      _ < k*(2^(h+1)*X) := Nat.mul_lt_mul_of_pos_left hw'.2 hk
      _ = 2*2^h*k*X := by rw [Nat.pow_succ]; ac_rfl

/-- Matching positive U frequencies transfers the lower ratio bound to
the windings. Only the earlier winding needs an upper bound later. -/
theorem winding_ratio {h k k' q q' : Nat}
    (hr : 2^h*k < 2*k') (hu : k*q = k'*q') (hq' : 0 < q') :
    2^h*q' < 2*q := by
  apply Nat.lt_of_mul_lt_mul_right (a := k)
  calc
    2^h*q'*k = 2^h*k*q' := by ac_rfl
    _ < 2*k'*q' := Nat.mul_lt_mul_of_pos_right hr hq'
    _ = 2*q*k := by rw [Nat.mul_assoc, ← hu]; ac_rfl

/-- A strictly later layer must have strictly smaller winding. -/
theorem winding_descent {h k k' q q' : Nat}
    (hh : 0 < h) (hr : 2^h*k < 2*k') (hu : k*q = k'*q') (hq' : 0 < q') :
    q' < q := by
  have hp : 2 ≤ 2^h := Nat.pow_le_pow_right (by decide : 0 < 2) (show 1 ≤ h from hh)
  have hq := Nat.mul_le_mul_right q' hp
  have ht := winding_ratio hr hu hq'
  omega

/-- A common band and public frequency cannot bridge a gap with 2^h ≥ 2Q. -/
theorem bounded_gap {h k k' q q' Q : Nat}
    (hr : 2^h*k < 2*k') (hu : k*q = k'*q')
    (hq' : 0 < q') (hQ : q ≤ Q) : 2^h < 2*Q := by
  have hle := Nat.mul_le_mul_left (2^h) (show 1 ≤ q' from hq')
  rw [Nat.mul_one] at hle
  have ht := winding_ratio hr hu hq'
  omega

/-- Explicit integer cutoff on the distance between two active layers. -/
theorem finite_reach {h X w w' k k' q q' Q : Nat}
    (hk : 0 < k) (hw : X ≤ w ∧ w < 2*X)
    (hw' : 2^h*X ≤ w' ∧ w' < 2^(h+1)*X) (he : k*w' = k'*w)
    (hu : k*q = k'*q') (hq' : 0 < q') (hQ : q ≤ Q) :
    h ≤ Nat.log2 (2*Q-1) := by
  have hgap := bounded_gap (order_range hk hw hw' he).1 hu hq' hQ
  have hp := Nat.two_pow_pos h
  exact (Nat.le_log2 (by omega : 2*Q-1 ≠ 0)).mpr (by omega)

#print axioms cancel_memory
#print axioms coprime_cancel
#print axioms shared_index
#print axioms spatial_dvd
#print axioms low_index_private
#print axioms order_range
#print axioms winding_ratio
#print axioms winding_descent
#print axioms bounded_gap
#print axioms finite_reach

end PrimeSieve.MemoryOverlap
