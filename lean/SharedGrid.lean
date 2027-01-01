import Init

/-!
Two grids with periods g*a and g*b and coprime private factors a and b.
The offsets, replica labels and harmonic indices are signed integers.
This file verifies the support and phase arithmetic only.
-/

namespace PrimeSieve.SharedGrid

variable {g a b C E : Nat} {s t : Int}

/-- Signed offset equality s/(g*a) = t/(g*b), with denominators cleared. -/
def Meet (g a b : Nat) (s t : Int) : Prop :=
  (↑g * ↑b : Int) * s = (↑g * ↑a : Int) * t

private theorem int_dvd {d : Nat} {x : Int} : (↑d : Int) ∣ x ↔ d ∣ x.natAbs := by
  rw [← Int.natAbs_dvd_natAbs, Int.natAbs_ofNat]

/-- Cancel a coprime multiplier, including at negative offsets. -/
theorem cancel_private (hab : Nat.gcd a b = 1) (x : Int) :
    (↑a : Int) ∣ ↑b * x ↔ (↑a : Int) ∣ x := by
  rw [int_dvd, int_dvd, Int.natAbs_mul, Int.natAbs_ofNat]
  constructor
  · intro h
    have hd := Nat.dvd_trans (Nat.dvd_gcd (Nat.dvd_refl a) h)
      (Nat.gcd_mul_dvd_mul_gcd a b x.natAbs)
    rw [hab, Nat.one_mul] at hd
    exact Nat.dvd_trans hd (Nat.gcd_dvd_right a x.natAbs)
  · intro h
    exact Nat.dvd_trans h (Nat.dvd_mul_left _ b)

/-- All intersections are multiples of 1/g. The offset pair is (a*u,b*u). -/
theorem shared_iff (hg : 0 < g) (ha : 0 < a) (hab : Nat.gcd a b = 1) :
    Meet g a b s t ↔ ∃ u : Int, s = ↑a*u ∧ t = ↑b*u := by
  unfold Meet
  rw [Int.mul_assoc, Int.mul_assoc]
  constructor
  · intro he
    have h := Int.eq_of_mul_eq_mul_left (Int.ofNat_ne_zero.mpr (Nat.ne_of_gt hg)) he
    have hd : (↑a : Int) ∣ ↑b*s := h.symm ▸ Int.dvd_mul_right (↑a) t
    obtain ⟨u, hu⟩ := (cancel_private hab s).mp hd
    refine ⟨u, hu, ?_⟩
    rw [hu, Int.mul_left_comm] at h
    exact Int.eq_of_mul_eq_mul_left (Int.ofNat_ne_zero.mpr (Nat.ne_of_gt ha)) h.symm
  · rintro ⟨u, rfl, rfl⟩
    rw [Int.mul_left_comm (↑b : Int)]

theorem shared_unique (ha : 0 < a) {u v : Int}
    (hu : s = ↑a*u) (hv : s = ↑a*v) : u = v :=
  Int.eq_of_mul_eq_mul_left (Int.ofNat_ne_zero.mpr (Nat.ne_of_gt ha)) (hu.symm.trans hv)

/-- A nonzero common wave first occurs at |s| = a or later on the left. -/
theorem no_small_left (hg : 0 < g) (ha : 0 < a) (hab : Nat.gcd a b = 1)
    (hs : s ≠ 0) (hsmall : s.natAbs < a) : ¬ Meet g a b s t := by
  intro h
  obtain ⟨u, hu, _⟩ := (shared_iff hg ha hab).mp h
  exact Nat.not_le.mpr hsmall (Nat.le_of_dvd (Int.natAbs_pos.mpr hs)
    (int_dvd.mp ⟨u, hu⟩))

theorem no_small_right (hg : 0 < g) (hb : 0 < b) (hab : Nat.gcd a b = 1)
    (ht : t ≠ 0) (hsmall : t.natAbs < b) : ¬ Meet g a b s t := by
  intro h
  exact no_small_left hg hb ((Nat.gcd_comm b a).trans hab) ht hsmall
    (show Meet g b a t s from Eq.symm h)

/-- The bound is attained when both periods are positive. -/
theorem first_pair (g a b : Nat) : Meet g a b ↑a ↑b := by
  unfold Meet
  rw [Int.mul_right_comm]

/-- At a common offset u/g around harmonic n, the two branch tests reduce
to a single test on n*g+u, even when C and E have a common divisor. -/
theorem branch_hits (hc : Nat.gcd C a = 1) (he : Nat.gcd E b = 1) (n u : Int) :
    ((↑C : Int) ∣ n*(↑g*↑a) + ↑a*u ∧ (↑E : Int) ∣ n*(↑g*↑b) + ↑b*u) ↔
      (↑(Nat.lcm C E) : Int) ∣ n*↑g+u := by
  rw [Int.mul_comm (↑g : Int) ↑a, Int.mul_comm (↑g : Int) ↑b,
    Int.mul_left_comm n (↑a : Int), Int.mul_left_comm n (↑b : Int),
    ← Int.mul_add, ← Int.mul_add, cancel_private hc, cancel_private he]
  simp only [int_dvd]
  constructor
  · exact fun h => Nat.lcm_dvd h.1 h.2
  · exact fun h => ⟨Nat.dvd_trans (Nat.dvd_lcm_left C E) h,
      Nat.dvd_trans (Nat.dvd_lcm_right C E) h⟩

/-- At s=a*u the phase numerator of a replica r+g*v reduces from modulus
g*a to modulus g, independently of the replica index v. -/
theorem replica_residue (ha : 0 < a) (g : Nat) (u r v : Int) :
    ((↑a : Int)*u)*(r+↑g*v) % (↑g*↑a) = ↑a * (u*r % ↑g) := by
  rw [Int.mul_comm (↑g : Int) ↑a, Int.mul_assoc,
    Int.mul_emod_mul_of_pos _ _ (Int.ofNat_pos.mpr ha), Int.mul_add,
    Int.mul_left_comm u, Int.add_mul_emod_self_left]

/-- One step between adjacent replicas fixes the phase residue if and only
if the private factor divides the signed offset. -/
theorem replica_step_iff (hg : 0 < g) (ha : 0 < a) (s r : Int) :
    s*(r+↑g) % (↑g*↑a) = s*r % (↑g*↑a) ↔ (↑a : Int) ∣ s := by
  constructor
  · intro h
    have hd : (↑g*↑a : Int) ∣ s*(r+↑g) - s*r := by
      apply Int.dvd_of_emod_eq_zero
      rw [Int.sub_emod, h, Int.sub_self, Int.zero_emod]
    rw [Int.mul_add, Int.add_comm, Int.add_sub_cancel, Int.mul_comm s] at hd
    obtain ⟨v, hv⟩ := hd
    rw [Int.mul_assoc] at hv
    exact ⟨v, Int.eq_of_mul_eq_mul_left (Int.ofNat_ne_zero.mpr (Nat.ne_of_gt hg)) hv⟩
  · rintro ⟨u, rfl⟩
    have h₁ := replica_residue ha g u r 1
    have h₀ := replica_residue ha g u r 0
    rw [Int.mul_one] at h₁
    rw [Int.mul_zero, Int.add_zero] at h₀
    exact h₁.trans h₀.symm

/-- Both residue numerators agree after rescaling to the common denominator
g*a*b. The two replica indices can be chosen independently. -/
theorem replica_coincidence (ha : 0 < a) (hb : 0 < b)
    (g : Nat) (u r v w : Int) :
    ↑b * (((↑a : Int)*u)*(r+↑g*v) % (↑g*↑a)) =
    ↑a * (((↑b : Int)*u)*(r+↑g*w) % (↑g*↑b)) := by
  rw [replica_residue ha, replica_residue hb, Int.mul_left_comm]

#print axioms cancel_private
#print axioms shared_iff
#print axioms shared_unique
#print axioms no_small_left
#print axioms no_small_right
#print axioms first_pair
#print axioms branch_hits
#print axioms replica_residue
#print axioms replica_step_iff
#print axioms replica_coincidence

end PrimeSieve.SharedGrid
