import Init

/-!
Integer arithmetic for lifting both coordinates to a common period.
All frequency identities have their denominators cleared. The analytic
kernel estimates, sampling assumptions and asymptotics are outside this file.
-/

namespace PrimeSieve.GrowthExponent

/-- The short period is m. The physical period is m*D, the common
angular period is m*L, and the common spatial multiplier is D*T. -/
structure Lift where
  m : Nat
  D : Nat
  L : Nat
  T : Nat
  hm : 0 < m
  hD : 0 < D
  hL : 0 < L
  hT : 0 < T

namespace Lift

variable (a : Lift)

def physical := a.m * a.D
def M := a.m * a.L
def Q := a.D * a.T
def copies := a.L * a.T
def volume := a.M * a.Q

/-- Each old atom of mass 1/physical becomes L*T atoms of mass 1/volume. -/
theorem mass_identity : a.physical * a.copies = a.volume := by
  unfold physical copies volume M Q
  ac_rfl

theorem mass_total (n : Nat) :
    n * a.volume = (n * a.copies) * a.physical := by
  rw [← mass_identity]
  ac_rfl

/-- If q*m = f*C then an angular lift by L preserves the frequency k*q. -/
theorem angular_frequency (q f C k : Nat) (hq : q * a.m = f * C) :
    (k * q) * a.M = (k * a.L) * (f * C) := by
  rw [← hq]
  unfold M
  ac_rfl

/-- Physical ratio j*m/(physical*C) equals the lifted ratio j*T/(Q*C). -/
theorem spatial_ratio (C j : Nat) :
    (j * a.m) * (a.Q * C) = (j * a.T) * (a.physical * C) := by
  unfold Q physical
  ac_rfl

/-- The product frequency k*j/physical is unchanged by lifting both modes. -/
theorem product_frequency (k j : Nat) :
    (k * j) * a.volume = ((k * a.L) * (j * a.T)) * a.physical := by
  rw [← mass_identity]
  unfold copies
  ac_rfl

/-- Once the angular frequency and the product are fixed, the lifted
indices are forced. The position conclusion needs a positive angular order. -/
theorem recover (q f C k j u v : Nat) (hq : q * a.m = f * C)
    (hf : 0 < f * C) (hk : 0 < k)
    (ha : (k * q) * a.M = u * (f * C))
    (hp : (k * j) * a.volume = (u * v) * a.physical) :
    u = k * a.L ∧ v = j * a.T := by
  have can : ∀ {r s t : Nat}, 0 < r → s * r = t * r → s = t := by
    intro r s t hr he
    rw [Nat.mul_comm s r, Nat.mul_comm t r] at he
    exact Nat.le_antisymm
      (Nat.le_of_mul_le_mul_left (Nat.le_of_eq he) hr)
      (Nat.le_of_mul_le_mul_left (Nat.le_of_eq he.symm) hr)
  have hu := can hf (ha.symm.trans (a.angular_frequency q f C k hq))
  refine ⟨hu, ?_⟩
  rw [hu] at hp
  have h := can (Nat.mul_pos a.hm a.hD) (hp.symm.trans (a.product_frequency k j))
  rw [Nat.mul_comm (k * a.L) v, Nat.mul_comm (k * a.L) (j * a.T)] at h
  exact can (Nat.mul_pos hk a.hL) h

end Lift

/-- Any matching spatial ratio must have a denominator sharing a factor
with C, unless its numerator was on a deleted row. -/
theorem isolate {C Q j u v : Nat} (hc : Nat.gcd C v = 1) (hj : ¬ C ∣ j) :
    j * v ≠ u * (Q * C) := by
  intro he
  have h : C ∣ v * j := by
    rw [Nat.mul_comm v j, he, ← Nat.mul_assoc]
    exact Nat.dvd_mul_left _ _
  have hd := Nat.dvd_trans (Nat.dvd_gcd (Nat.dvd_refl C) h)
    (Nat.gcd_mul_dvd_mul_gcd C v j)
  rw [hc, Nat.one_mul] at hd
  exact hj (Nat.dvd_trans hd (Nat.gcd_dvd_right C j))

/-- Powers after clearing the denominator in beta=p/q. -/
theorem exponent_range {p q : Nat} (h : 2*p < q) :
    0 < q - 2*p ∧ p < q - p ∧ (3*p > q ↔ q - p < 2*p) := by omega

/-- With log b = t^q, d = t^p and S = t^(q-p), the new main power
before the logarithmic loss is S/d = t^(q-2*p) in the growing range. -/
theorem scale_identity (t p q : Nat) (h : 2*p ≤ q) :
    t^p * t^(q-2*p) = t^(q-p) := by
  rw [← Nat.pow_add]
  congr 1
  omega

/-- Section 12.483, with Y = u/v and S*Y = K*d*H.
After clearing denominators, d^2*H^2/(S^2*Y^2) = 1/K^2. -/
theorem density_identity {d H S K u v : Nat} (h : S*u = K*d*H*v) :
    K^2 * (d^2 * H^2 * v^2) = S^2 * u^2 := by
  rw [← Nat.mul_pow S u, h]
  simp only [Nat.pow_two]
  ac_rfl

/-- A geometric sum for the overlapping dyadic energy tests. -/
def fourSum : Nat → Nat
  | 0 => 0
  | n+1 => fourSum n + 4^n

theorem overlap_identity (n : Nat) :
    3 * fourSum n + 1 = 4^n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [fourSum, Nat.mul_add, Nat.pow_succ]
    omega

theorem overlap_bound (n : Nat) :
    3 * fourSum (n+1) ≤ 4 * 4^n := by
  have h := overlap_identity (n+1)
  rw [Nat.pow_succ] at h
  omega

/-- Clearing the common factor 4^n * R^2 gives the uniform 4/3 bound
for the sum of (Y/(2^i*R))^2 over all i from 0 to n when Y ≤ R. -/
theorem overlap_scaled (n Y R : Nat) (h : Y ≤ R) :
    3 * fourSum (n+1) * Y^2 ≤ 4 * 4^n * R^2 := by
  rw [Nat.pow_two Y, Nat.pow_two R]
  exact Nat.mul_le_mul (overlap_bound n) (Nat.mul_le_mul h h)

#print axioms Lift.mass_identity
#print axioms Lift.mass_total
#print axioms Lift.angular_frequency
#print axioms Lift.spatial_ratio
#print axioms Lift.product_frequency
#print axioms Lift.recover
#print axioms isolate
#print axioms exponent_range
#print axioms scale_identity
#print axioms density_identity
#print axioms overlap_identity
#print axioms overlap_bound
#print axioms overlap_scaled

end PrimeSieve.GrowthExponent
