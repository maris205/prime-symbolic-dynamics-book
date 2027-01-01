import Init

/-!
Integer resonances for a fixed target order n, integer spatial alias J
and target winding q. The receiver has order k, period M and winding q'.
Only the divisibility and periodicity steps are formalized here.
-/

namespace PrimeSieve.SynchronousFocus

variable {k M j n J q q' : Nat}

/-- Remove the common divisor d of the order and the receiver period. -/
def reduced (k M : Nat) : Nat := k / Nat.gcd k M

/-- The exact spacing a of admissible aliases. -/
def spacing (k M n : Nat) : Nat := reduced (reduced k M) n

theorem factor (k M : Nat) : Nat.gcd k M * reduced k M = k :=
  Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)

theorem reduced_pos (hk : 0 < k) (M : Nat) : 0 < reduced k M := by
  apply Nat.pos_of_ne_zero
  intro h
  have e := factor k M
  rw [h, Nat.mul_zero] at e
  exact (Nat.ne_of_gt hk) e.symm

theorem reduced_dvd_iff (hk : 0 < k) (M w : Nat) :
    reduced k M ∣ w ↔ k ∣ w*M := by
  constructor
  · intro h
    have hprod := Nat.mul_dvd_mul (Nat.gcd_dvd_right k M) h
    rwa [factor, Nat.mul_comm M] at hprod
  · intro h
    have hd := Nat.dvd_gcd (Nat.dvd_mul_left k w) h
    rw [Nat.gcd_mul_left, Nat.mul_comm w] at hd
    apply Nat.dvd_of_mul_dvd_mul_left (Nat.gcd_pos_of_pos_left M hk)
    rwa [factor]

theorem spacing_dvd_iff (hk : 0 < k) (M n l : Nat) :
    spacing k M n ∣ l ↔ k ∣ n*l*M := by
  unfold spacing
  rw [reduced_dvd_iff (reduced_pos hk M), Nat.mul_comm l, reduced_dvd_iff hk]

theorem alias_period (hk : 0 < k) (M n l t : Nat) :
    k ∣ n*(l + spacing k M n*t)*M ↔ k ∣ n*l*M := by
  rw [← spacing_dvd_iff hk, ← spacing_dvd_iff hk]
  exact (Nat.dvd_add_iff_left (Nat.dvd_mul_right _ _)).symm

theorem match_divisors (hk : 0 < k)
    (hj : k*j = n*J*M) (hq : k*q' = n*q) :
    reduced k M ∣ n*J ∧ reduced k M ∣ n*q ∧
    spacing k M n ∣ J ∧ spacing k M n ∣ q := by
  have hJ := (reduced_dvd_iff hk M (n*J)).mpr ⟨j, hj.symm⟩
  have hw : reduced k M ∣ n*q := by
    rw [← hq]
    apply Nat.dvd_trans _ (Nat.dvd_mul_right k q')
    exact ⟨Nat.gcd k M, by rw [Nat.mul_comm, factor]⟩
  refine ⟨hJ, hw, (spacing_dvd_iff hk M n J).mpr ⟨j, hj.symm⟩, ?_⟩
  apply (reduced_dvd_iff (reduced_pos hk M) n q).mpr
  rwa [Nat.mul_comm q]

theorem unit_spacing_iff (hk : 0 < k) (M n : Nat) :
    spacing k M n = 1 ↔ reduced k M ∣ n := by
  unfold spacing
  rw [← Nat.dvd_one, reduced_dvd_iff (reduced_pos hk M), Nat.one_mul]

theorem proper_divisor {b : Nat} (hd : b ∣ n) (hlt : b < n) :
    2*b ≤ n := by
  obtain ⟨t, rfl⟩ := hd
  have h : 1 < t := Nat.lt_of_mul_lt_mul_left (by rwa [Nat.mul_one] : b*1 < b*t)
  rw [Nat.mul_comm]
  exact Nat.mul_le_mul_left b h

/-- All shared factors are paid for by the target winding, even for d=1. -/
theorem shared_dvd (hq : k*q' = n*q) (hc : Nat.gcd M n = 1) :
    Nat.gcd k M ∣ q := by
  have h : Nat.gcd k M ∣ n*q := by
    rw [← hq]
    exact Nat.dvd_trans (Nat.gcd_dvd_left _ _) (Nat.dvd_mul_right k q')
  have hd := Nat.dvd_trans (Nat.dvd_gcd (Nat.gcd_dvd_right _ _) h)
    (Nat.gcd_mul_dvd_mul_gcd M n q)
  rw [hc, Nat.one_mul] at hd
  exact Nat.dvd_trans hd (Nat.gcd_dvd_right _ _)

theorem shared_dvd_of_coprime_alias (hq : k*q' = n*q)
    (hc : Nat.gcd M (n*J) = 1) : Nat.gcd k M ∣ q := by
  apply shared_dvd hq
  apply Nat.eq_one_of_dvd_one
  rw [← hc]
  exact Nat.dvd_gcd (Nat.gcd_dvd_left _ _)
    (Nat.dvd_trans (Nat.gcd_dvd_right _ _) (Nat.dvd_mul_right n J))

theorem no_shared (hq : k*q' = n*q) (hn : Nat.gcd M n = 1)
    (hc : Nat.gcd M q = 1) : Nat.gcd k M = 1 := by
  apply Nat.eq_one_of_dvd_one
  rw [← hc]
  exact Nat.dvd_gcd (Nat.gcd_dvd_right _ _) (shared_dvd hq hn)

#print axioms factor
#print axioms reduced_pos
#print axioms reduced_dvd_iff
#print axioms spacing_dvd_iff
#print axioms alias_period
#print axioms match_divisors
#print axioms unit_spacing_iff
#print axioms proper_divisor
#print axioms shared_dvd
#print axioms shared_dvd_of_coprime_alias
#print axioms no_shared

end PrimeSieve.SynchronousFocus
