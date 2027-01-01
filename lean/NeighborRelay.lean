import Init

/-!
Integer tests for neighboring angular frequencies. 'Hit' clears the
denominators of the two frequency equations. 'OnGrid' represents a reduced
rational frequency by its numerator and denominator, without division.
No assertion about spatial support, Fourier weights or analytic cancellation
is encoded here.
-/

namespace PrimeSieve.NeighborRelay

variable {K k f q M b d u j t : Nat}

/-- Angular order u and spatial index j at winding q and period M. -/
def Hit (K k f q M u j : Nat) : Prop :=
  (K*q)*u = k*f ∧ u*(K*j) = k*M

private theorem cancel_coprime {a b x : Nat}
    (hc : Nat.gcd a b = 1) (hp : a ∣ b*x) : a ∣ x := by
  have h := Nat.dvd_trans (Nat.dvd_gcd (Nat.dvd_refl a) hp)
    (Nat.gcd_mul_dvd_mul_gcd a b x)
  rw [hc, Nat.one_mul] at h
  exact Nat.dvd_trans h (Nat.gcd_dvd_right _ _)

/-- The ratio f/(K*q) equals d/b. No coprimality is needed in this step. -/
theorem reduced_equations (hK : 0 < K) (hq : 0 < q) (hk : 0 < k)
    (hb : 0 < b) (hr : b*f = (K*q)*d) :
    Hit K k f q M u j ↔ b*u = d*k ∧ (K*d)*j = b*M := by
  have h₁ : b*((K*q)*u) = (K*q)*(b*u) := Nat.mul_left_comm _ _ _
  have h₂ : b*(k*f) = (K*q)*(d*k) := by
    rw [Nat.mul_comm k f, ← Nat.mul_assoc, hr, Nat.mul_assoc]
  have h₃ (hu : b*u = d*k) : b*(u*(K*j)) = k*((K*d)*j) := by
    rw [← Nat.mul_assoc, hu]
    rw [Nat.mul_comm d k, Nat.mul_assoc, Nat.mul_left_comm d K j, Nat.mul_assoc K d j]
  have h₄ : b*(k*M) = k*(b*M) := Nat.mul_left_comm _ _ _
  constructor
  · rintro ⟨ha, hs⟩
    have hu := Nat.eq_of_mul_eq_mul_left (Nat.mul_pos hK hq)
      (h₁.symm.trans ((congrArg (b * ·) ha).trans h₂))
    exact ⟨hu, Nat.eq_of_mul_eq_mul_left hk
      ((h₃ hu).symm.trans ((congrArg (b * ·) hs).trans h₄))⟩
  · rintro ⟨hu, hj⟩
    constructor
    · apply Nat.eq_of_mul_eq_mul_left hb
      rw [h₁, h₂, hu]
    · apply Nat.eq_of_mul_eq_mul_left hb
      rw [h₃ hu, h₄, hj]

theorem hit_indices (hK : 0 < K) (hq : 0 < q) (hk : 0 < k)
    (hb : 0 < b) (hd : 0 < d) (hr : b*f = (K*q)*d)
    (h : Hit K k f q M u j) :
    u = d*k/b ∧ j = b*M/(K*d) := by
  obtain ⟨hu, hj⟩ := (reduced_equations hK hq hk hb hr).mp h
  exact ⟨(Nat.div_eq_of_eq_mul_right hb hu.symm).symm,
         (Nat.div_eq_of_eq_mul_right (Nat.mul_pos hK hd) hj.symm).symm⟩

/-- Exact positive-index resonance for a primitive source frequency k/K. -/
theorem resonance_iff (hK : 0 < K) (hk : 0 < k) (hq : 0 < q) (hM : 0 < M)
    (hb : 0 < b) (hd : 0 < d) (hr : b*f = (K*q)*d)
    (hprim : Nat.gcd k K = 1) (hred : Nat.gcd d b = 1) :
    (∃ u j, 0 < u ∧ 0 < j ∧ Hit K k f q M u j) ↔ K*d ∣ M ∧ b ∣ k := by
  constructor
  · rintro ⟨u, j, _, _, h⟩
    obtain ⟨hu, hj⟩ := (reduced_equations hK hq hk hb hr).mp h
    have hbk : b ∣ k := cancel_coprime (by rwa [Nat.gcd_comm]) ⟨u, hu.symm⟩
    have hKb : Nat.gcd K b = 1 := by
      apply Nat.eq_one_of_dvd_one
      rw [← hprim]
      exact Nat.dvd_gcd (Nat.dvd_trans (Nat.gcd_dvd_right _ _) hbk)
        (Nat.gcd_dvd_left _ _)
    have hKd : Nat.gcd (K*d) b = 1 := by
      rw [Nat.gcd_comm]
      apply Nat.eq_one_of_dvd_one
      have h' := Nat.gcd_mul_dvd_mul_gcd b K d
      rwa [Nat.gcd_comm b K, Nat.gcd_comm b d, hKb, hred, Nat.one_mul] at h'
    exact ⟨cancel_coprime hKd ⟨j, hj.symm⟩, hbk⟩
  · rintro ⟨⟨x, hx⟩, ⟨y, hy⟩⟩
    have hu : b*(d*y) = d*k := by rw [hy, Nat.mul_left_comm b d]
    have hj : (K*d)*(b*x) = b*M := by rw [hx, Nat.mul_left_comm (K*d) b]
    refine ⟨d*y, b*x, ?_, ?_, (reduced_equations hK hq hk hb hr).mpr ⟨hu, hj⟩⟩
    · exact Nat.pos_of_ne_zero fun hz => by
        rw [hz, Nat.mul_zero] at hu
        exact (Nat.ne_of_gt (Nat.mul_pos hd hk)) hu.symm
    · exact Nat.pos_of_ne_zero fun hz => by
        rw [hz, Nat.mul_zero] at hj
        exact (Nat.ne_of_gt (Nat.mul_pos hb hM)) hj.symm

theorem positive_offset_primitive (K t : Nat) :
    Nat.gcd (K+t) K = Nat.gcd t K := by
  have h := Nat.gcd_add_mul_self K t 1
  rw [Nat.one_mul, Nat.add_comm t, Nat.gcd_comm K (K+t), Nat.gcd_comm K t] at h
  exact h

/-- Consecutive hits force unit denominator in the winding ratio. -/
theorem consecutive_hits {v i : Nat} (hK : 0 < K) (hq : 0 < q) (hk : 0 < k)
    (hb : 0 < b) (hr : b*f = (K*q)*d) (hred : Nat.gcd d b = 1)
    (h₁ : Hit K k f q M u j) (h₂ : Hit K (k+1) f q M v i) : b = 1 := by
  have hu := ((reduced_equations hK hq hk hb hr).mp h₁).1
  have hv := ((reduced_equations hK hq (Nat.succ_pos k) hb hr).mp h₂).1
  have hc : Nat.gcd b d = 1 := by rwa [Nat.gcd_comm]
  have hbk : b ∣ k := cancel_coprime hc ⟨u, hu.symm⟩
  have hbk' : b ∣ k+1 := cancel_coprime hc ⟨v, hv.symm⟩
  exact Nat.eq_one_of_dvd_one ((Nat.dvd_add_iff_right hbk).mpr hbk')

/-- The normalized frequency x/y is present at order u on the K-grid. -/
def OnGrid (x y K u : Nat) : Prop := y*u = x*K

variable {x y v c : Nat}

theorem grid_lift (h : OnGrid x y K u) (d : Nat) :
    OnGrid x y (K*d) (u*d) := by
  unfold OnGrid at *
  rw [← Nat.mul_assoc, h, Nat.mul_assoc]

theorem grid_order_unique (hy : 0 < y)
    (hu : OnGrid x y K u) (hv : OnGrid x y K v) : u = v :=
  Nat.eq_of_mul_eq_mul_left hy (hu.trans hv.symm)

/-- The root-of-unity average on the child grid survives exactly for
orders inherited from the parent grid. -/
theorem parent_hit_iff (hy : 0 < y) (hd : 0 < d)
    (hv : OnGrid x y (K*d) v) :
    (∃ u, OnGrid x y K u) ↔ d ∣ v := by
  constructor
  · rintro ⟨u, hu⟩
    exact ⟨u, (grid_order_unique hy hv (grid_lift hu d)).trans (Nat.mul_comm _ _)⟩
  · rintro ⟨u, hu⟩
    refine ⟨u, Nat.eq_of_mul_eq_mul_right hd ?_⟩
    unfold OnGrid at hv
    rw [hu, Nat.mul_comm d u, ← Nat.mul_assoc, ← Nat.mul_assoc x] at hv
    exact hv

/-- Two successive lifts give the direct lift at the product ratio. -/
theorem iterated_lift (h : OnGrid x y K u) (d c : Nat) :
    OnGrid x y (K*(d*c)) (u*(d*c)) := by
  simpa only [Nat.mul_assoc] using grid_lift (grid_lift h d) c

theorem inherited_offset (d K t : Nat) :
    d ∣ K*d + t ↔ d ∣ t :=
  (Nat.dvd_add_iff_right (Nat.dvd_mul_left d K)).symm

/-- For reduced x/y the support on a chain is a terminal segment. -/
theorem primitive_grid_iff (hp : Nat.gcd x y = 1) (K : Nat) :
    (∃ u, OnGrid x y K u) ↔ y ∣ K := by
  constructor
  · rintro ⟨u, hu⟩
    exact cancel_coprime (by rwa [Nat.gcd_comm]) ⟨u, hu.symm⟩
  · rintro ⟨j, rfl⟩
    refine ⟨x*j, ?_⟩
    unfold OnGrid
    exact Nat.mul_left_comm _ _ _

#print axioms reduced_equations
#print axioms hit_indices
#print axioms resonance_iff
#print axioms positive_offset_primitive
#print axioms consecutive_hits
#print axioms grid_lift
#print axioms grid_order_unique
#print axioms parent_hit_iff
#print axioms iterated_lift
#print axioms inherited_offset
#print axioms primitive_grid_iff

end PrimeSieve.NeighborRelay
