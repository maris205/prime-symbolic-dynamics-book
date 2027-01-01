import Init

/-!
Arithmetic support of a mixed frequency network. Coordinates x/y are positive
or zero with y positive. The common-grid theorem needs reduced receiver ratios
T/C and S/D, but x/y need not be reduced. The signed identities below concern
the ideal multipliers 1, -1, -1, +1 only. No Fourier or energy estimate is used.
-/

namespace PrimeSieve.MixedNetwork

variable {T S C D x y K p n t : Nat}

/-- Frequency x/y is on the grid (C/T) ℤ, after clearing denominators. -/
def OnGrid (T C x y : Nat) : Prop := y*C ∣ T*x

private theorem cancel_left (hy : 0 < y) (a b : Nat) :
    y*a ∣ y*b ↔ a ∣ b := by
  constructor
  · rintro ⟨u, hu⟩
    rw [Nat.mul_assoc] at hu
    exact ⟨u, Nat.eq_of_mul_eq_mul_left hy hu⟩
  · exact Nat.mul_dvd_mul_left y

/-- A factor coprime to the modulus does not change the hit test. -/
theorem cancel_coprime (hc : Nat.gcd C p = 1) (t : Nat) :
    C ∣ p*t ↔ C ∣ t := by
  constructor
  · intro h
    have hd := Nat.dvd_trans (Nat.dvd_gcd (Nat.dvd_refl C) h)
      (Nat.gcd_mul_dvd_mul_gcd C p t)
    rw [hc, Nat.one_mul] at hd
    exact Nat.dvd_trans hd (Nat.gcd_dvd_right C t)
  · intro h
    exact Nat.dvd_trans h (Nat.dvd_mul_left t p)

private theorem cross_divisor (h : Nat.gcd T C = 1)
    (hu : OnGrid T C x y) (hv : y ∣ S*x) : y*C ∣ S*x := by
  have h₁ : y*C ∣ T*(S*x) := by
    rw [Nat.mul_left_comm]
    exact Nat.dvd_trans hu (Nat.dvd_mul_left _ _)
  have h₂ : y*C ∣ C*(S*x) := by
    rw [Nat.mul_comm y C]
    exact Nat.mul_dvd_mul_left C hv
  have h₃ := Nat.dvd_gcd h₁ h₂
  rw [Nat.gcd_mul_right, h, Nat.one_mul] at h₃
  exact h₃

/-- The common grid has step lcm(C,D) / gcd(T,S). -/
theorem common_grid_iff (hy : 0 < y)
    (h₁ : Nat.gcd T C = 1) (h₂ : Nat.gcd S D = 1) :
    (OnGrid T C x y ∧ OnGrid S D x y) ↔
      OnGrid (Nat.gcd T S) (Nat.lcm C D) x y := by
  constructor
  · rintro ⟨hu, hv⟩
    have hu' := cross_divisor h₁ hu (Nat.dvd_trans (Nat.dvd_mul_right y D) hv)
    have hv' := cross_divisor h₂ hv (Nat.dvd_trans (Nat.dvd_mul_right y C) hu)
    unfold OnGrid at hu hv ⊢
    have hC := Nat.dvd_gcd hu hu'
    have hD := Nat.dvd_gcd hv' hv
    rw [Nat.gcd_mul_right] at hC hD
    obtain ⟨z, hz⟩ := Nat.dvd_trans (Nat.dvd_mul_right y C) hC
    rw [hz, cancel_left hy] at hC hD ⊢
    exact Nat.lcm_dvd hC hD
  · intro h
    constructor
    · exact Nat.dvd_trans (Nat.mul_dvd_mul_left y (Nat.dvd_lcm_left C D))
        (Nat.dvd_trans h (Nat.mul_dvd_mul_right (Nat.gcd_dvd_left T S) x))
    · exact Nat.dvd_trans (Nat.mul_dvd_mul_left y (Nat.dvd_lcm_right C D))
        (Nat.dvd_trans h (Nat.mul_dvd_mul_right (Nat.gcd_dvd_right T S) x))

/-- No common positive frequency strictly below the grid step. -/
theorem below_grid (hy : 0 < y) (hx : 0 < x) (hg : 0 < Nat.gcd T S)
    (h₁ : Nat.gcd T C = 1) (h₂ : Nat.gcd S D = 1)
    (hlt : Nat.gcd T S * x < y * Nat.lcm C D) :
    ¬ (OnGrid T C x y ∧ OnGrid S D x y) := by
  intro h
  exact Nat.not_le.mpr hlt
    (Nat.le_of_dvd (Nat.mul_pos hg hx) ((common_grid_iff hy h₁ h₂).mp h))

/-- A grid step at least H excludes every positive frequency below H. -/
theorem no_edge {H : Nat} (hy : 0 < y) (hx : 0 < x) (hg : 0 < Nat.gcd T S)
    (h₁ : Nat.gcd T C = 1) (h₂ : Nat.gcd S D = 1)
    (hband : x < H*y) (hstep : Nat.gcd T S * H ≤ Nat.lcm C D) :
    ¬ (OnGrid T C x y ∧ OnGrid S D x y) := by
  apply below_grid hy hx hg h₁ h₂
  have h := Nat.mul_lt_mul_of_pos_left hband hg
  rw [← Nat.mul_assoc] at h
  rw [Nat.mul_comm y]
  exact Nat.lt_of_lt_of_le h (Nat.mul_le_mul_right y hstep)

/-- At n*t/K, a lift from K to p*K retains precisely multiples of C
when p is coprime to C. -/
theorem lifted_hit (hK : 0 < K) (hp : Nat.gcd C p = 1) (n t : Nat) :
    OnGrid (p*K) C (n*t) K ↔ C ∣ n*t := by
  unfold OnGrid
  rw [Nat.mul_comm p K, Nat.mul_assoc, cancel_left hK, cancel_coprime hp]

/-- All divisors of a modulus inherit its coprimality to the harmonic. -/
theorem coprime_submodulus (hd : C ∣ D) (hn : Nat.gcd D n = 1) :
    Nat.gcd C n = 1 := by
  apply Nat.dvd_one.mp
  have h := Nat.dvd_gcd (Nat.dvd_trans (Nat.gcd_dvd_left C n) hd)
    (Nat.gcd_dvd_right C n)
  rw [hn] at h
  exact h

/-- The same hit condition holds at every harmonic coprime to 6. -/
theorem diamond_hit (hK : 0 < K) (hp : Nat.gcd C p = 1)
    (hc : C ∣ 6) (hn : Nat.gcd 6 n = 1) (t : Nat) :
    OnGrid (p*K) C (n*t) K ↔ C ∣ t :=
  (lifted_hit hK hp n t).trans (cancel_coprime (coprime_submodulus hc hn) t)

theorem six_iff (t : Nat) : 6 ∣ t ↔ 2 ∣ t ∧ 3 ∣ t := by
  constructor
  · intro h
    exact ⟨Nat.dvd_trans (by decide : 2 ∣ 6) h, Nat.dvd_trans (by decide : 3 ∣ 6) h⟩
  · rintro ⟨h₂, h₃⟩
    have h := Nat.lcm_dvd h₂ h₃
    rw [show Nat.lcm 2 3 = 6 by decide] at h
    exact h

/-- Integer signs are needed since dropping the intersection can give -1. -/
def hit (d t : Nat) : Int := if d ∣ t then 1 else 0
def survivor (t : Nat) : Int := if ¬ 2 ∣ t ∧ ¬ 3 ∣ t then 1 else 0
def withoutSix (t : Nat) : Int := 1 - hit 2 t - hit 3 t
def diamond (t : Nat) : Int := withoutSix t + hit 6 t

/-- Inclusion-exclusion at the four receivers 1,2,3,6. -/
theorem diamond_eq_survivor (t : Nat) : diamond t = survivor t := by
  unfold diamond withoutSix hit survivor
  by_cases h₂ : 2 ∣ t
  · by_cases h₃ : 3 ∣ t
    · rw [if_pos h₂, if_pos h₃, if_pos ((six_iff t).mpr ⟨h₂, h₃⟩),
        if_neg (fun h => h.1 h₂)]
      rfl
    · rw [if_pos h₂, if_neg h₃, if_neg (fun h => h₃ ((six_iff t).mp h).2),
        if_neg (fun h => h.1 h₂)]
      rfl
  · by_cases h₃ : 3 ∣ t
    · rw [if_neg h₂, if_pos h₃, if_neg (fun h => h₂ ((six_iff t).mp h).1),
        if_neg (fun h => h.2 h₃)]
      rfl
    · rw [if_neg h₂, if_neg h₃, if_neg (fun h => h₂ ((six_iff t).mp h).1),
        if_pos ⟨h₂, h₃⟩]
      rfl

/-- At a double hit, omitting the positive correction restores unit magnitude. -/
theorem missing_six (h : 6 ∣ t) : withoutSix t = -1 ∧ diamond t = 0 := by
  obtain ⟨h₂, h₃⟩ := (six_iff t).mp h
  unfold diamond withoutSix hit
  rw [if_pos h₂, if_pos h₃, if_pos h]
  exact ⟨rfl, rfl⟩

theorem unchanged_elsewhere (h : ¬ 6 ∣ t) : withoutSix t = diamond t := by
  unfold diamond
  rw [show hit 6 t = 0 from if_neg h, Int.add_zero]

/-- Surviving 2 and 3 is exactly coprimality to 6. -/
theorem survives_iff_coprime (n : Nat) :
    (¬ 2 ∣ n ∧ ¬ 3 ∣ n) ↔ Nat.gcd 6 n = 1 := by
  constructor
  · rintro ⟨h₂, h₃⟩
    have small : ∀ d : Fin 7, d.val ∣ 6 → ¬ 2 ∣ d.val → ¬ 3 ∣ d.val →
        d.val = 1 := by decide
    have h := Nat.gcd_dvd_left 6 n
    exact small ⟨Nat.gcd 6 n, Nat.lt_succ_of_le (Nat.le_of_dvd (by decide) h)⟩ h
      (fun hd => h₂ (Nat.dvd_trans hd (Nat.gcd_dvd_right 6 n)))
      (fun hd => h₃ (Nat.dvd_trans hd (Nat.gcd_dvd_right 6 n)))
  · intro hn
    have h₂ := coprime_submodulus (by decide : 2 ∣ 6) hn
    have h₃ := coprime_submodulus (by decide : 3 ∣ 6) hn
    exact ⟨fun h => (by decide : ¬ 2 ∣ 1)
      (h₂ ▸ Nat.dvd_gcd (Nat.dvd_refl 2) h),
      fun h => (by decide : ¬ 3 ∣ 1)
      (h₃ ▸ Nat.dvd_gcd (Nat.dvd_refl 3) h)⟩

/-- At an arbitrary harmonic, the two coordinates must both survive. -/
theorem survivor_mul (n t : Nat) : survivor (n*t) = survivor n * survivor t := by
  unfold survivor
  by_cases hn : ¬ 2 ∣ n ∧ ¬ 3 ∣ n
  · have hg := (survives_iff_coprime n).mp hn
    have h₂ := coprime_submodulus (by decide : 2 ∣ 6) hg
    have h₃ := coprime_submodulus (by decide : 3 ∣ 6) hg
    rw [if_pos hn, Int.one_mul]
    simp only [cancel_coprime h₂ t, cancel_coprime h₃ t]
  · have hnt : ¬ (¬ 2 ∣ n*t ∧ ¬ 3 ∣ n*t) := by
      intro hs
      exact hn ⟨fun h => hs.1 (Nat.dvd_trans h (Nat.dvd_mul_right n t)),
        fun h => hs.2 (Nat.dvd_trans h (Nat.dvd_mul_right n t))⟩
    rw [if_neg hnt, if_neg hn, Int.zero_mul]

theorem harmonic_multiplier (n t : Nat) :
    diamond (n*t) = survivor n * survivor t := by
  rw [diamond_eq_survivor, survivor_mul]

/-- The four lifts can use different integer factors. -/
def liftedIndicator (K p C n t : Nat) : Int :=
  if K*C ∣ (p*K)*(n*t) then 1 else 0

theorem lifted_indicator_eq (hK : 0 < K) (hp : Nat.gcd C p = 1) (n t : Nat) :
    liftedIndicator K p C n t = hit C (n*t) := by
  have h := lifted_hit hK hp n t
  unfold OnGrid at h
  unfold liftedIndicator hit
  simp only [h]

/-- Signed support on the common grid for arbitrary harmonics and lifts. -/
theorem lifted_diamond {p₁ p₂ p₃ p₆ : Nat} (hK : 0 < K)
    (h₂ : Nat.gcd 2 p₂ = 1) (h₃ : Nat.gcd 3 p₃ = 1) (h₆ : Nat.gcd 6 p₆ = 1)
    (n t : Nat) :
    liftedIndicator K p₁ 1 n t - liftedIndicator K p₂ 2 n t -
      liftedIndicator K p₃ 3 n t + liftedIndicator K p₆ 6 n t =
      survivor n * survivor t := by
  rw [lifted_indicator_eq hK (Nat.gcd_one_left p₁),
    lifted_indicator_eq hK h₂, lifted_indicator_eq hK h₃, lifted_indicator_eq hK h₆,
    show hit 1 (n*t) = 1 from if_pos (Nat.one_dvd _)]
  exact harmonic_multiplier n t

#print axioms cancel_coprime
#print axioms common_grid_iff
#print axioms below_grid
#print axioms no_edge
#print axioms lifted_hit
#print axioms coprime_submodulus
#print axioms diamond_hit
#print axioms six_iff
#print axioms diamond_eq_survivor
#print axioms missing_six
#print axioms unchanged_elsewhere
#print axioms survives_iff_coprime
#print axioms survivor_mul
#print axioms harmonic_multiplier
#print axioms lifted_indicator_eq
#print axioms lifted_diamond

end PrimeSieve.MixedNetwork
