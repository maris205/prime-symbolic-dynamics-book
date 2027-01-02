import Init

/-!
Two receivers with periods P*G and Q*G, following windings f/8 and f.
Frequencies and address intervals are compared after clearing denominators.
These are arithmetic tests and do not assert a nonzero Fourier amplitude.
-/

namespace PrimeSieve.MovingReceivers

section Modes

variable {P Q G C f qA qB kA kB jA jB : Nat}

def Match (P Q kA kB jA jB : Nat) : Prop :=
  Q * kA = 8 * P * kB ∧ Q * kA * jA = P * kB * jB

/-- Compare angular frequencies k*q and product frequencies k*j/period. -/
theorem frequency_iff (hp : 0 < P) (hq : 0 < Q) (hg : 0 < G)
    (hf : 0 < f*C) (ha : qA * (8*P*G) = f*C) (hb : qB * (Q*G) = f*C) :
    (kA*qA = kB*qB ∧ (kA*jA)*(Q*G) = (kB*jB)*(P*G)) ↔
      Match P Q kA kB jA jB := by
  let T := 8*P*Q*G
  have ht : 0 < T :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hp) hq) hg
  have a : T*(kA*qA) = (f*C)*(Q*kA) := by
    rw [← ha]
    dsimp only [T]
    ac_rfl
  have b : T*(kB*qB) = (f*C)*(8*P*kB) := by
    rw [← hb]
    dsimp only [T]
    ac_rfl
  have can : ∀ {m n d : Nat}, 0 < d → (d*m = d*n ↔ m = n) := by
    intro m n d hd
    exact ⟨Nat.eq_of_mul_eq_mul_left hd, congrArg (fun x => d*x)⟩
  unfold Match
  rw [← can (m := kA*qA) ht, a, b, can hf,
      show (kA*jA)*(Q*G) = G*(Q*kA*jA) by ac_rfl,
      show (kB*jB)*(P*G) = G*(P*kB*jB) by ac_rfl, can hg]

private theorem cancel_coprime {d a n : Nat}
    (ha : Nat.gcd d a = 1) (hn : d ∣ a*n) : d ∣ n := by
  have h := Nat.dvd_trans (Nat.dvd_gcd (Nat.dvd_refl d) hn)
    (Nat.gcd_mul_dvd_mul_gcd d a n)
  rw [ha, Nat.one_mul] at h
  exact Nat.dvd_trans h (Nat.gcd_dvd_right d n)

/-- An odd modulus retains exactly the same divisibility test after a
factor of eight. -/
theorem odd_dvd_eight {d n : Nat} (hd : d % 2 = 1) :
    d ∣ 8*n ↔ d ∣ n := by
  have hc : Nat.gcd d 2 = 1 := by
    rw [Nat.gcd_comm, Nat.gcd_rec, hd, Nat.gcd_one_left]
  constructor
  · intro h
    rw [show 8*n = 2*(2*(2*n)) by omega] at h
    exact cancel_coprime hc (cancel_coprime hc (cancel_coprime hc h))
  · intro h
    exact Nat.dvd_trans h (Nat.dvd_mul_left _ _)

/-- The spatial expansion by eight already follows from a positive match. -/
theorem spatial_index (hp : 0 < P) (hk : 0 < kB)
    (h : Match P Q kA kB jA jB) : jB = 8*jA := by
  obtain ⟨ha, hb⟩ := h
  rw [ha] at hb
  apply Nat.eq_of_mul_eq_mul_left (Nat.mul_pos hp hk)
  exact hb.symm.trans (by ac_rfl)

/-- The common multiplier is positive. Only Q needs to be odd. -/
theorem match_iff (hp : 0 < P) (hq : 0 < Q) (hk : 0 < kB)
    (ho : Q % 2 = 1) (hc : Nat.gcd P Q = 1) :
    Match P Q kA kB jA jB ↔
      ∃ k : Nat, 0 < k ∧ kA = 8*P*k ∧ kB = Q*k ∧ jB = 8*jA := by
  constructor
  · intro h
    have hd : Q ∣ P*(8*kB) := by
      rw [show P*(8*kB) = 8*P*kB by ac_rfl, ← h.1]
      exact Nat.dvd_mul_right Q kA
    rw [Nat.gcd_comm] at hc
    obtain ⟨k, hkb⟩ := (odd_dvd_eight ho).mp (cancel_coprime hc hd)
    have hpos : 0 < k := by
      apply Nat.pos_of_ne_zero
      intro hz
      rw [hz, Nat.mul_zero] at hkb
      omega
    refine ⟨k, hpos, ?_, hkb, spatial_index hp hk h⟩
    apply Nat.eq_of_mul_eq_mul_left hq
    rw [h.1, hkb]
    ac_rfl
  · rintro ⟨k, _, rfl, rfl, rfl⟩
    exact ⟨by ac_rfl, by ac_rfl⟩

theorem fractional_iff (hp : 0 < P) (hk : 0 < kB)
    (h : Match P Q kA kB jA jB) (hc : C % 2 = 1) :
    (¬ C ∣ jA) ↔ (¬ C ∣ jB) := by
  rw [spatial_index hp hk h, odd_dvd_eight hc]

theorem odd_row_excluded (hp : 0 < P) (hk : 0 < kB) (ho : jB % 2 = 1) :
    ¬ Match P Q kA kB jA jB := by
  intro h
  rw [spatial_index hp hk h] at ho
  omega

/-- A concrete nonintegral coincidence, with C=7, G=11 and f=1320.
This concerns the frequency lattice alone. -/
theorem arithmetic_example :
    35*(8*3*11) = 1320*7 ∧ 168*(5*11) = 1320*7 ∧
    Match 3 5 24 5 1 8 ∧ (¬ 7 ∣ (1 : Nat)) ∧ (¬ 7 ∣ (8 : Nat)) := by
  unfold Match
  decide

end Modes

section Address

/-- Use one common positive denominator for both scales and the address. -/
def Tracks (base scale : Nat) : Prop := base < 2*scale ∧ scale ≤ 2*base
def Visible (scale W : Nat) : Prop := scale ≤ W ∧ W < 2*scale

variable {A B a b W : Nat}

theorem address_bounds (ha : Tracks A a) (hw : Visible a W) :
    A < 2*W ∧ W < 4*A := by
  unfold Tracks at ha
  unfold Visible at hw
  omega

/-- The endpoints are strict even when a scale equals twice its base. -/
theorem common_address (ha : Tracks A a) (hb : Tracks B b)
    (h₁ : Visible a W) (h₂ : Visible b W) :
    A < 8*B ∧ B < 8*A := by
  have := address_bounds ha h₁
  have := address_bounds hb h₂
  omega

theorem separated (ha : Tracks A a) (hb : Tracks B b)
    (h : 8*A ≤ B ∨ 8*B ≤ A) :
    ¬ ∃ W, Visible a W ∧ Visible b W := by
  rintro ⟨w, h₁, h₂⟩
  have := common_address ha hb h₁ h₂
  omega

/-- The two tracking bases q₃/(2³*f) and q₆/(2⁶*f) agree when
q₃=f/8 and q₆=f. Thus the preceding exclusion does not separate them. -/
theorem aligned_bases {q₃ q₆ : Nat} (h : 8*q₃ = q₆) :
    2^6*q₃ = 2^3*q₆ := by
  rw [← h, ← Nat.mul_assoc]

end Address

#print axioms frequency_iff
#print axioms odd_dvd_eight
#print axioms spatial_index
#print axioms match_iff
#print axioms fractional_iff
#print axioms odd_row_excluded
#print axioms arithmetic_example
#print axioms address_bounds
#print axioms common_address
#print axioms separated
#print axioms aligned_bases

end PrimeSieve.MovingReceivers
