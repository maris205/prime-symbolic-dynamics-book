import Init

/-!
Integer arithmetic for difference networks. A centre G and an order k on a
branch C determine the offset k*C-G. The phase estimates use lifted
integer residues, with all errors measured before division by the period.
The last section assumes the trace estimate obtained in the text. It does
not formalize the complex Gram matrix, rank inequality or spectral estimates.
-/

namespace PrimeSieve.DifferenceNetwork

def offset (G C k : Int) : Int := k*C - G

section Frequencies

variable {G C D E u v w F : Int}

/-- A triangle of offsets is equivalent to a short signed relation at G. -/
theorem triangle_iff :
    offset G C u + offset G D v = offset G E w ↔ u*C + v*D - w*E = G := by
  unfold offset
  omega

theorem scale_offset (F G C k : Int) :
    offset (F*G) (F*C) k = F * offset G C k := by
  unfold offset
  rw [Int.mul_left_comm k F, Int.mul_sub]

/-- A common frequency scale F preserves and reflects the relation. -/
theorem scaled_triangle_iff (hf : F ≠ 0) :
    offset (F*G) (F*C) u + offset (F*G) (F*D) v = offset (F*G) (F*E) w ↔
      u*C + v*D - w*E = G := by
  rw [scale_offset, scale_offset, scale_offset, ← Int.mul_add, ← triangle_iff]
  exact ⟨Int.eq_of_mul_eq_mul_left hf, congrArg (fun s => F*s)⟩

/-- At the integer endpoint the order u*C recovers the same offset. -/
theorem paired_order (F G C u : Int) :
    offset (F*G) (F*C) u = offset (F*G) F (u*C) := by
  unfold offset
  rw [Int.mul_comm F C, Int.mul_assoc u C F]

/-- Nonzero scale and C not dividing the centre exclude a zero offset. -/
theorem misses_centre (hf : F ≠ 0) (hc : ¬ C ∣ G) (u : Int) :
    offset (F*G) (F*C) u ≠ 0 := by
  rw [scale_offset]
  intro h
  have he := Int.eq_of_mul_eq_mul_left hf (h.trans (Int.mul_zero F).symm)
  unfold offset at he
  exact hc ⟨u, (show G = u*C by omega).trans (Int.mul_comm u C)⟩

/-- Two offset labels are opposite precisely at this centred sum. -/
theorem opposite_iff :
    offset G C u = -offset G D v ↔ u*C + v*D = 2*G := by
  unfold offset
  omega

/-- Every triple of endpoints gives an additive triangle of differences. -/
theorem edge_triangle (x y z : Int) : (x-y)+(y-z) = x-z := by omega

theorem common_translation (N F x y : Int) :
    (N + F*x) - (N + F*y) = F*(x-y) := by
  rw [Int.mul_sub]
  omega

end Frequencies

section Phase

/-- At a shift t/P, the phase of d has representative r+e modulo P. -/
def Lift (P t d r e : Int) : Prop := ∃ k : Int, d*t = P*k + r + e

variable {P t d₁ d₂ d₃ r x y z : Int}

theorem lift_zero_iff :
    Lift P t d₁ r 0 ↔ (d₁*t) % P = r % P := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero]
  constructor
  · rintro ⟨k, hk⟩
    exact Int.emod_eq_zero_of_dvd ⟨k, by omega⟩
  · intro he
    obtain ⟨k, hk⟩ := Int.dvd_of_emod_eq_zero he
    exact ⟨k, by omega⟩

/-- Three deviations from a common residue recover that residue modulo P. -/
theorem error_identity (h : d₁ + d₂ = d₃)
    (h₁ : Lift P t d₁ r x) (h₂ : Lift P t d₂ r y) (h₃ : Lift P t d₃ r z) :
    ∃ k : Int, z-x-y = P*k + r := by
  obtain ⟨a, ha⟩ := h₁
  obtain ⟨b, hb⟩ := h₂
  obtain ⟨c, hc⟩ := h₃
  rw [← h, Int.add_mul] at hc
  refine ⟨a+b-c, ?_⟩
  rw [Int.mul_sub, Int.mul_add]
  omega

private theorem nearest (hp : 0 < P) (hl : -P ≤ 2*r) (hu : 2*r ≤ P) (k : Int) :
    r.natAbs ≤ (P*k+r).natAbs := by
  by_cases hz : k = 0
  · simp [hz]
  by_cases hk : 0 < k
  · have h := Int.mul_nonneg (Int.le_of_lt hp) (show 0 ≤ k-1 by omega)
    rw [Int.mul_sub, Int.mul_one] at h
    omega
  · have h := Int.mul_nonneg (Int.le_of_lt hp) (show 0 ≤ -k-1 by omega)
    rw [Int.mul_sub, Int.mul_one, Int.mul_neg] at h
    omega

/-- Any centred common residue has distance at most the sum of errors. -/
theorem phase_error_sum (hp : 0 < P) (hl : -P ≤ 2*r) (hu : 2*r ≤ P)
    (h : d₁ + d₂ = d₃)
    (h₁ : Lift P t d₁ r x) (h₂ : Lift P t d₂ r y) (h₃ : Lift P t d₃ r z) :
    r.natAbs ≤ x.natAbs + y.natAbs + z.natAbs := by
  obtain ⟨k, hk⟩ := error_identity h h₁ h₂ h₃
  have hb := nearest hp hl hu k
  rw [← hk] at hb
  omega

/-- A shared exact phase on a triangle must be neutral. -/
theorem common_phase_neutral (h : d₁ + d₂ = d₃)
    (h₁ : (d₁*t) % P = r % P) (h₂ : (d₂*t) % P = r % P)
    (h₃ : (d₃*t) % P = r % P) : r % P = 0 := by
  obtain ⟨k, hk⟩ := error_identity h (lift_zero_iff.mpr h₁)
    (lift_zero_iff.mpr h₂) (lift_zero_iff.mpr h₃)
  apply Int.emod_eq_zero_of_dvd
  refine ⟨-k, ?_⟩
  rw [Int.mul_neg]
  omega

/-- For the half-turn at least one lifted error is at least P/6 in modulus.
Multiplying through by six also covers periods not divisible by six. -/
theorem one_large_error (hp : 0 < P) (hr : 2*r = P)
    (h : d₁ + d₂ = d₃)
    (h₁ : Lift P t d₁ r x) (h₂ : Lift P t d₂ r y) (h₃ : Lift P t d₃ r z) :
    P.natAbs ≤ 6*x.natAbs ∨ P.natAbs ≤ 6*y.natAbs ∨ P.natAbs ≤ 6*z.natAbs := by
  have hb := phase_error_sum hp (by omega) (show 2*r ≤ P by omega) h h₁ h₂ h₃
  omega

theorem no_common_half_turn (hp : 0 < P) (hr : 2*r = P)
    (h : d₁ + d₂ = d₃)
    (h₁ : (d₁*t) % P = r % P) (h₂ : (d₂*t) % P = r % P) :
    (d₃*t) % P ≠ r % P := by
  intro h₃
  have hb := one_large_error hp hr h (lift_zero_iff.mpr h₁)
    (lift_zero_iff.mpr h₂) (lift_zero_iff.mpr h₃)
  omega

end Phase

section Trace

variable {L m A R : Nat}

/-- The diagonal is L, the off-diagonal sum is R/A. Assume the
trace bound after clearing the common denominator A. -/
theorem trace_gap (h : (A*L)*L ≤ m*(A*L+R)) : (A*L)*(L-m) ≤ m*R := by
  rw [Nat.mul_sub_left_distrib, Nat.mul_comm (A*L) m, Nat.sub_le_iff_le_add']
  rw [Nat.mul_add] at h
  exact h

/-- Zero off-diagonal cost forces at least L translations. -/
theorem exact_support (hA : 0 < A) (hL : 0 < L)
    (h : (A*L)*L ≤ m*(A*L+0)) : L ≤ m := by
  rw [Nat.add_zero, Nat.mul_comm m] at h
  exact Nat.le_of_mul_le_mul_left h (Nat.mul_pos hA hL)

/-- If m ≤ L/2 then the off-diagonal cost is at least L²/(2m). -/
theorem half_support_cost (hm : 2*m ≤ L) (h : (A*L)*L ≤ m*(A*L+R)) :
    (A*L)*L ≤ 2*(m*R) := by
  have hb := Nat.mul_le_mul_left (A*L) hm
  rw [Nat.mul_left_comm (A*L) 2 m, Nat.mul_comm (A*L) m] at hb
  rw [Nat.mul_add] at h
  omega

end Trace

#print axioms triangle_iff
#print axioms scale_offset
#print axioms scaled_triangle_iff
#print axioms paired_order
#print axioms misses_centre
#print axioms opposite_iff
#print axioms edge_triangle
#print axioms common_translation
#print axioms lift_zero_iff
#print axioms error_identity
#print axioms phase_error_sum
#print axioms common_phase_neutral
#print axioms one_large_error
#print axioms no_common_half_turn
#print axioms trace_gap
#print axioms exact_support
#print axioms half_support_cost

end PrimeSieve.DifferenceNetwork
