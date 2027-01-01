import Init

/-!
Arithmetic of an off-centre receiver. Write v = x/y with y positive.
Grid membership uses cleared denominators, so no reduction of x/y is needed.
The masks below describe support only. They do not formalize the Fourier
average, phase-table energy, or an analytic lower bound.
-/

namespace PrimeSieve.OffCenter

variable {C p K x y t n Q i j W : Nat}

/-- Cancel a factor coprime to the denominator, in either direction. -/
theorem cancel_factor (hc : Nat.gcd C p = 1) (t : Nat) :
    C ∣ p*t ↔ C ∣ t := by
  constructor
  · intro h
    have hd := Nat.dvd_trans (Nat.dvd_gcd (Nat.dvd_refl C) h)
      (Nat.gcd_mul_dvd_mul_gcd C p t)
    rw [hc, Nat.one_mul] at hd
    exact Nat.dvd_trans hd (Nat.gcd_dvd_right C t)
  · intro h
    exact Nat.dvd_trans h (Nat.dvd_mul_left t p)

private theorem common_factor (hy : 0 < y) (C t : Nat) :
    y*C ∣ y*t ↔ C ∣ t := by
  constructor
  · rintro ⟨u, hu⟩
    rw [Nat.mul_assoc] at hu
    exact ⟨u, Nat.eq_of_mul_eq_mul_left hy hu⟩
  · exact Nat.mul_dvd_mul_left y

/-- The receiver at H/C addresses v = x/y precisely when Hv/C is integral. -/
def Address (H C x y : Nat) : Prop := y*C ∣ H*x

/-- With H = pK the lifted address and the old-grid test Kv integral
are jointly equivalent to Kv/C integral. -/
theorem lifted_mask_iff (hy : 0 < y) (hc : Nat.gcd C p = 1) :
    (Address (p*K) C x y ∧ y ∣ K*x) ↔ Address K C x y := by
  unfold Address
  constructor
  · rintro ⟨h, u, hu⟩
    rw [Nat.mul_assoc p K x, hu, Nat.mul_left_comm p y u,
      common_factor hy, cancel_factor hc] at h
    rw [hu, common_factor hy]
    exact h
  · intro h
    rw [Nat.mul_assoc p K x]
    exact ⟨Nat.dvd_trans h (Nat.dvd_mul_left _ _),
      Nat.dvd_trans (Nat.dvd_mul_right y C) h⟩

/-- On the old grid v = n*t/K the extra test is automatic.
The numerator t can be on either side of K. -/
theorem old_grid_iff (hK : 0 < K) (hc : Nat.gcd C p = 1) (n t : Nat) :
    Address (p*K) C (n*t) K ↔ C ∣ n*t := by
  have h := lifted_mask_iff (x := n*t) (K := K) hK hc
  rw [and_iff_left (Nat.dvd_mul_right K (n*t))] at h
  exact h.trans (common_factor hK C (n*t))

/-- A harmonic coprime to C selects one and the same residue class.
The equivalence itself needs no size bound on the harmonic. -/
theorem harmonic_iff (hK : 0 < K) (hc : Nat.gcd C p = 1)
    (hn : Nat.gcd C n = 1) (t : Nat) :
    Address (p*K) C (n*t) K ↔ C ∣ t :=
  (old_grid_iff hK hc n t).trans (cancel_factor hn t)

theorem neighbor_iff (hK : 0 < K) (hc : Nat.gcd C p = 1)
    (hn : Nat.gcd C n = 1) (i : Nat) :
    Address (p*K) C (n*(K+i)) K ↔ C ∣ K+i :=
  harmonic_iff hK hc hn (K+i)

/-- At the centre v = n the threshold is exact, even for composite C. -/
theorem center_iff (hK : 0 < K) (hc : Nat.gcd C p = 1)
    (hCK : Nat.gcd C K = 1) (n : Nat) :
    Address (p*K) C (n*K) K ↔ C ∣ n := by
  rw [old_grid_iff hK hc, Nat.mul_comm n K, cancel_factor hCK]

theorem center_missed (hK : 0 < K) (hc : Nat.gcd C p = 1)
    (hCK : Nat.gcd C K = 1) (hn : 0 < n) (hlt : n < C) :
    ¬ Address (p*K) C (n*K) K := by
  intro h
  exact Nat.not_le.mpr hlt (Nat.le_of_dvd hn ((center_iff hK hc hCK n).mp h))

/-- A rough numerator has no divisor strictly between 1 and Q. -/
def Rough (Q t : Nat) : Prop := ∀ d, 1 < d → d ∣ t → Q ≤ d

theorem rough_hit (hK : 0 < K) (hc : Nat.gcd C p = 1)
    (hn : Nat.gcd C n = 1) (hC : 1 < C) (hr : Rough Q t)
    (h : Address (p*K) C (n*t) K) : Q ≤ C :=
  hr C hC ((harmonic_iff hK hc hn t).mp h)

/-- Two distinct hits at the same harmonic are separated by at least C. -/
theorem hit_spacing (hK : 0 < K) (hc : Nat.gcd C p = 1)
    (hn : Nat.gcd C n = 1) (hij : i < j)
    (hi : Address (p*K) C (n*(K+i)) K)
    (hj : Address (p*K) C (n*(K+j)) K) :
    C ∣ j-i ∧ i+C ≤ j := by
  have hd := Nat.dvd_sub (Nat.add_le_add_left (Nat.le_of_lt hij) K)
    ((neighbor_iff hK hc hn j).mp hj) ((neighbor_iff hK hc hn i).mp hi)
  rw [Nat.add_sub_add_left] at hd
  have hle := Nat.add_le_add_left (Nat.le_of_dvd (Nat.sub_pos_of_lt hij) hd) i
  rw [Nat.add_sub_of_le (Nat.le_of_lt hij)] at hle
  exact ⟨hd, hle⟩

/-- An increasing list of m+1 hits in [0,W] has at most 1+floor(W/C) terms. -/
theorem hit_count (hK : 0 < K) (hc : Nat.gcd C p = 1)
    (hn : Nat.gcd C n = 1) (hC : 0 < C) (a : Nat → Nat) (m : Nat)
    (hstep : ∀ u, u < m → a u < a (u+1))
    (hh : ∀ u, u ≤ m → Address (p*K) C (n*(K+a u)) K)
    (hw : a m ≤ W) : m+1 ≤ W/C+1 := by
  have hbound : ∀ u, u ≤ m → u*C ≤ a u := by
    intro u
    induction u with
    | zero => intro _; rw [Nat.zero_mul]; exact Nat.zero_le _
    | succ u ih =>
      intro hu
      have hu' := Nat.le_of_lt (show u < m from hu)
      have hs := (hit_spacing hK hc hn (hstep u hu) (hh u hu') (hh (u+1) hu)).2
      rw [Nat.succ_mul]
      exact Nat.le_trans (Nat.add_le_add_right (ih hu') C) hs
  exact Nat.add_le_add_right ((Nat.le_div_iff_mul_le hC).mpr
    (Nat.le_trans (hbound m (Nat.le_refl m)) hw)) 1

#print axioms cancel_factor
#print axioms lifted_mask_iff
#print axioms old_grid_iff
#print axioms harmonic_iff
#print axioms neighbor_iff
#print axioms center_iff
#print axioms center_missed
#print axioms rough_hit
#print axioms hit_spacing
#print axioms hit_count

end PrimeSieve.OffCenter
