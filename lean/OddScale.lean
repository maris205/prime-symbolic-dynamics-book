import Init

/-!
Odd rational scales on a common angular grid. K = T*L and the receiver
scale is T/C in lowest terms. N is the positive integer K+2v, where v
may have either sign. All frequency comparisons clear denominators.
-/

namespace PrimeSieve.OddScale

private theorem cancel_coprime {d t n : Nat}
    (hc : Nat.gcd d t = 1) (h : d ∣ t*n) : d ∣ n := by
  have hd := Nat.dvd_trans (Nat.dvd_gcd (Nat.dvd_refl d) h)
    (Nat.gcd_mul_dvd_mul_gcd d t n)
  rw [hc, Nat.one_mul] at hd
  exact Nat.dvd_trans hd (Nat.gcd_dvd_right d n)

private theorem cancel_power {p t n a : Nat} (hp : 0 < p)
    (hc : Nat.gcd p t = 1) (h : p^a ∣ t*n) : p^a ∣ n := by
  induction a generalizing n with
  | zero => rw [Nat.pow_zero]; exact Nat.one_dvd n
  | succ a ih =>
    rw [Nat.pow_succ, Nat.mul_comm (p^a) p] at h
    have h₁ := Nat.dvd_trans (Nat.dvd_mul_right p (p^a)) h
    obtain ⟨w, hw⟩ := cancel_coprime hc h₁
    rw [hw, Nat.mul_left_comm t p] at h
    rw [hw, Nat.pow_succ, Nat.mul_comm (p^a) p]
    exact Nat.mul_dvd_mul (Nat.dvd_refl p) (ih (Nat.dvd_of_mul_dvd_mul_left hp h))

section Angular

variable {T L C K N p a u : Nat}

/-- The angular order k equals (T/C)*(N/K). -/
def Hit (K T C N : Nat) : Prop := ∃ k : Nat, K*C*k = T*N

theorem hit_iff (ht : 0 < T) (hk : K = T*L) :
    Hit K T C N ↔ L*C ∣ N := by
  unfold Hit
  rw [hk]
  constructor
  · rintro ⟨k, he⟩
    rw [Nat.mul_assoc T L C, Nat.mul_assoc T] at he
    exact ⟨k, (Nat.eq_of_mul_eq_mul_left ht he).symm⟩
  · rintro ⟨k, rfl⟩
    exact ⟨k, by ac_rfl⟩

/-- Exactly the integral scales pass the angular test at the centre. -/
theorem center_iff (ht : 0 < T) (hl : 0 < L) (hk : K = T*L)
    (hc : Nat.gcd T C = 1) : Hit K T C K ↔ C = 1 := by
  rw [hit_iff ht hk, hk, Nat.mul_comm T L]
  constructor
  · intro h
    have hd := Nat.dvd_gcd (Nat.dvd_of_mul_dvd_mul_left hl h) (Nat.dvd_refl C)
    rw [hc] at hd
    exact Nat.eq_one_of_dvd_one hd
  · intro h
    rw [h, Nat.mul_one]
    exact Nat.dvd_mul_right L T

/-- Given the certificate K=p^a*u with p not dividing u, a denominator
factor p forces at least one additional power at every hit. -/
theorem extra_power (ht : 0 < T) (hk : K = T*L) (hc : Nat.gcd T C = 1)
    (hp : 0 < p) (hd : p ∣ C) (hu : K = p^a*u) (hn : ¬ p ∣ u)
    (h : Hit K T C N) : p^(a+1) ∣ N ∧ ¬ p^(a+1) ∣ K := by
  have hpt := Nat.gcd_dvd_gcd_of_dvd_left T hd
  rw [Nat.gcd_comm C T, hc] at hpt
  have hpow : p^a ∣ T*L := ⟨u, hk.symm.trans hu⟩
  have hl := cancel_power hp (Nat.eq_one_of_dvd_one hpt) hpow
  rw [Nat.pow_succ]
  refine ⟨Nat.dvd_trans (Nat.mul_dvd_mul hl hd) ((hit_iff ht hk).mp h), ?_⟩
  intro hs
  rw [hu] at hs
  exact hn (Nat.dvd_of_mul_dvd_mul_left (Nat.pow_pos hp) hs)

/-- When p is odd, the signed displacement has exactly the old exponent.
This is stronger than simply excluding v=0. -/
theorem offset_power {v : Int} (ht : 0 < T) (hk : K = T*L) (hc : Nat.gcd T C = 1)
    (ho : p % 2 = 1) (hd : p ∣ C) (hu : K = p^a*u) (hn : ¬ p ∣ u)
    (hv : (N : Int) = K + 2*v) (h : Hit K T C N) :
    p^a ∣ v.natAbs ∧ ¬ p^(a+1) ∣ v.natAbs := by
  have hp : 0 < p := by omega
  obtain ⟨hN, hK⟩ := extra_power ht hk hc hp hd hu hn h
  have h₁ := Nat.dvd_trans (Nat.pow_dvd_pow p (show a ≤ a+1 by omega)) hN
  have h₂ : p^a ∣ K := ⟨u, hu⟩
  have hs := Int.dvd_sub (Int.ofNat_dvd.mpr h₁) (Int.ofNat_dvd.mpr h₂)
  rw [show (N : Int) - K = 2*v by omega] at hs
  have hsmall := Int.natAbs_dvd_natAbs.mpr hs
  rw [Int.natAbs_ofNat, Int.natAbs_mul] at hsmall
  have hcop : Nat.gcd p 2 = 1 := by
    rw [Nat.gcd_comm, Nat.gcd_rec, ho, Nat.gcd_one_left]
  refine ⟨cancel_power hp hcop hsmall, ?_⟩
  intro hlarge
  have hdv : ((p^(a+1) : Nat) : Int) ∣ v :=
    Int.natAbs_dvd_natAbs.mp (by rw [Int.natAbs_ofNat]; exact hlarge)
  have hs' := Int.dvd_sub (Int.ofNat_dvd.mpr hN)
    (Int.dvd_trans hdv (Int.dvd_mul_left 2 v))
  rw [show (N : Int) - 2*v = K by omega] at hs'
  exact hK (Int.ofNat_dvd.mp hs')

end Angular

section TwoScales

variable {G H C N Z k j : Nat}

/-- The first receiver has period G and indices (N,Z). The other has
period G*H and indices (k,j). Compare angular and product frequencies. -/
def Match (G H C N Z k j : Nat) : Prop :=
  N*(G*H) = k*C*G ∧ N*Z*(G*H) = k*j*G

theorem match_iff (hg : 0 < G) (hh : 0 < H) (hn : 0 < N) :
    Match G H C N Z k j ↔ H*N = C*k ∧ j = Z*C := by
  constructor
  · rintro ⟨ha, hb⟩
    have eq : H*N = C*k := by
      apply Nat.eq_of_mul_eq_mul_right hg
      exact (show H*N*G = N*(G*H) by ac_rfl).trans
        (ha.trans (by ac_rfl))
    have hk : 0 < k := by
      have hpos := Nat.mul_pos hh hn
      rw [eq] at hpos
      apply Nat.pos_of_ne_zero
      intro hz
      rw [hz, Nat.mul_zero] at hpos
      omega
    refine ⟨eq, ?_⟩
    apply Nat.eq_of_mul_eq_mul_left hk
    apply Nat.eq_of_mul_eq_mul_right hg
    rw [← hb, show N*Z*(G*H) = H*N*(Z*G) by ac_rfl, eq]
    ac_rfl
  · rintro ⟨he, rfl⟩
    unfold Match
    rw [show N*(G*H) = H*N*G by ac_rfl,
        show N*Z*(G*H) = H*N*(Z*G) by ac_rfl, he]
    exact ⟨by ac_rfl, by ac_rfl⟩

/-- Existence of a partner is decided by C dividing N alone. -/
theorem partner_iff (hg : 0 < G) (hh : 0 < H) (hn : 0 < N)
    (hc : Nat.gcd H C = 1) :
    (∃ k j, Match G H C N Z k j) ↔ C ∣ N := by
  rw [Nat.gcd_comm] at hc
  constructor
  · rintro ⟨k, j, h⟩
    exact cancel_coprime hc ⟨k, ((match_iff hg hh hn).mp h).1⟩
  · rintro ⟨t, ht⟩
    exact ⟨H*t, Z*C, (match_iff hg hh hn).mpr ⟨by rw [ht]; ac_rfl, rfl⟩⟩

theorem explicit_partner (hg : 0 < G) (hh : 0 < H) (hn : 0 < N)
    (hc : 0 < C) (hd : C ∣ N) :
    Match G H C N Z (H*N/C) (Z*C) := by
  obtain ⟨t, ht⟩ := hd
  apply (match_iff hg hh hn).mpr
  rw [ht, Nat.mul_left_comm H C t, Nat.mul_div_cancel_left _ hc]
  exact ⟨rfl, rfl⟩

theorem center_excluded (hg : 0 < G) (hh : 0 < H) (hc : Nat.gcd H C = 1)
    (hd : ¬ C ∣ G) : ¬ ∃ k j, Match G H C G Z k j :=
  fun h => hd ((partner_iff hg hh hg hc).mp h)

/-- G=1009, H=5, C=3, Z=7. The local displacement 1 becomes 45 on
the grid K=45*G. The extra factor of 3 is present only off centre. -/
theorem example_hit :
    Match 1009 5 3 1011 7 1685 21 ∧
    45405*3*1685 = 5045*(45405+2*45) ∧
    27 ∣ (45405+2*45 : Nat) ∧ ¬ 27 ∣ (45405 : Nat) := by
  unfold Match
  decide

end TwoScales

#print axioms hit_iff
#print axioms center_iff
#print axioms extra_power
#print axioms offset_power
#print axioms match_iff
#print axioms partner_iff
#print axioms explicit_partner
#print axioms center_excluded
#print axioms example_hit

end PrimeSieve.OddScale
