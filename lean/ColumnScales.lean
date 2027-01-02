import Init

/-!
Column schedules and triangular weights. A rotation by the sieve count
assigns every column to every scale exactly once over a complete cycle.
All weights below are integers, with the common factor T left in place.
-/

namespace PrimeSieve.ColumnScales

/-- The two divisibility tests on a single column. -/
def hits (r l : Nat) : Nat :=
  let x := 2*(2^r+l)+7
  (if 3 ∣ x then 1 else 0) + (if 5 ∣ x then 1 else 0)

theorem periodic (r l : Nat) : hits r (l+15) = hits r l := by
  unfold hits
  dsimp only
  have h₃ : 3 ∣ 2*(2^r+(l+15))+7 ↔ 3 ∣ 2*(2^r+l)+7 := by omega
  have h₅ : 5 ∣ 2*(2^r+(l+15))+7 ↔ 5 ∣ 2*(2^r+l)+7 := by omega
  simp only [h₃, h₅]

theorem example_columns :
    (List.range 15).map (hits 16) = [1,0,0,2,0,0,1,0,1,1,0,0,1,1,0] := by decide

theorem example_counts :
    let cols := (List.range 15).map (hits 16)
    (cols.filter (· == 0)).length = 8 ∧
    (cols.filter (· == 1)).length = 6 ∧
    (cols.filter (· == 2)).length = 1 := by decide

section Routing

/-- One-based scale d for a zero-based copy h, allowing any count c. -/
def route (N c h : Nat) : Nat := 1 + (h+c)%N

def undo (N c d : Nat) : Nat := (d-1+(N-c%N))%N

variable {N c h d : Nat}

theorem route_range (hn : 0 < N) (c h : Nat) :
    1 ≤ route N c h ∧ route N c h ≤ N := by
  have := Nat.mod_lt (h+c) hn
  unfold route
  omega

theorem undo_route (hh : h < N) (c : Nat) : undo N c (route N c h) = h := by
  have hc := Nat.mod_lt c (show 0 < N by omega)
  unfold undo route
  rw [Nat.add_sub_cancel_left, ← Nat.add_mod_mod h c N, Nat.mod_add_mod,
      Nat.add_assoc, Nat.add_sub_of_le (Nat.le_of_lt hc), Nat.add_mod_right,
      Nat.mod_eq_of_lt hh]

theorem route_undo (hd : 1 ≤ d) (hle : d ≤ N) (c : Nat) :
    route N c (undo N c d) = d := by
  have hc := Nat.mod_lt c (show 0 < N by omega)
  unfold undo route
  rw [Nat.mod_add_mod, ← Nat.add_mod_mod _ c N, Nat.add_assoc,
      Nat.sub_add_cancel (Nat.le_of_lt hc), Nat.add_mod_right,
      Nat.mod_eq_of_lt (show d-1 < N by omega)]
  omega

theorem bijective_schedule (hd : 1 ≤ d) (hle : d ≤ N) (c : Nat) :
    ∃ h, h < N ∧ route N c h = d ∧ ∀ i < N, route N c i = d → i = h := by
  refine ⟨undo N c d, Nat.mod_lt _ (by omega), route_undo hd hle c, ?_⟩
  intro i hi he
  rw [← he, undo_route hi]

/-- Sum over the zero-based interval [0,n). -/
def total (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => total f n + f n

private theorem total_congr {f g : Nat → Int} (he : ∀ h < N, f h = g h) :
    total f N = total g N := by
  induction N with
  | zero => rfl
  | succ n ih =>
    rw [total, total, he n (by omega), ih (fun h hh => he h (by omega))]

private theorem shift (f : Nat → Int) (N : Nat) :
    total (fun h => f (h+1)) N + f 0 = total f N + f N := by
  induction N with
  | zero => rfl
  | succ N ih =>
    simp only [total]
    omega

/-- Reassigning copies by any column count preserves the full sum. -/
theorem cycle_sum (F : Nat → Int) (N c : Nat) :
    total (fun h => F (route N c h)) N = total (fun h => F (1+h)) N := by
  induction c with
  | zero =>
    apply total_congr
    intro h hh
    simp [route, Nat.mod_eq_of_lt hh]
  | succ c ih =>
    have hs := shift (fun h => F (route N c h)) N
    have hn : route N c N = route N c 0 := by
      unfold route
      rw [Nat.add_comm N c, Nat.add_mod_right, Nat.zero_add]
    have he : ∀ h, route N c (h+1) = route N (c+1) h := by
      intro h
      unfold route
      rw [show h+1+c = h+(c+1) by omega]
    simp only [hn, he] at hs
    omega

end Routing

section Triangles

/-- The numerator of the normalized triangular multiplier. -/
def tent (T k : Int) : Int := max (T - k.natAbs) 0

private def ramp (T k : Int) : Int := max 0 (min T k)

/-- The triangle is a first difference of a clipped linear function. -/
private theorem difference (T k : Int) (ht : 0 ≤ T) :
    tent T k = ramp T (k+T) - ramp T k := by
  unfold tent ramp
  omega

/-- Scale d is one-based, so the first displaced center is 2*T. -/
def far (N c : Nat) (T k : Int) : Int :=
  total (fun h => tent T (k-((route N c h : Int)+1)*T)) N

theorem far_formula (N c : Nat) (T k : Int) (ht : 0 ≤ T) :
    far N c T k = max 0 (min T (k-T)) - max 0 (min T (k-((N : Int)+1)*T)) := by
  unfold far
  rw [cycle_sum (fun d => tent T (k-((d : Int)+1)*T)) N c]
  induction N with
  | zero => simp [total, Int.sub_self]
  | succ N ih =>
    rw [total, ih]
    rw [difference T _ ht]
    unfold ramp
    simp only [Int.ofNat_succ, Int.ofNat_add, Int.ofNat_one, Int.add_mul, Int.one_mul]
    omega

theorem far_plateau (N c : Nat) (T k : Int) (ht : 0 ≤ T)
    (hl : 2*T ≤ k) (hr : k ≤ ((N : Int)+1)*T) : far N c T k = T := by
  rw [far_formula N c T k ht]
  omega

theorem far_low (N c : Nat) (T k : Int) (ht : 0 ≤ T) (hk : k ≤ T) :
    far N c T k = 0 := by
  have h := Int.mul_nonneg (show 0 ≤ (N : Int) by omega) ht
  rw [far_formula N c T k ht, Int.add_mul, Int.one_mul]
  omega

/-- Contributions at the negative centers are absent for positive orders. -/
theorem negative_center (T k : Int) (d : Nat) (ht : 0 ≤ T) (hk : 0 ≤ k) :
    tent T (k+((d : Int)+1)*T) = 0 := by
  have h := Int.mul_nonneg (show 0 ≤ (d : Int) by omega) ht
  unfold tent
  rw [Int.add_mul, Int.one_mul]
  omega

/-- The unshifted contribution is repeated once for every copy. -/
theorem near_sum (N : Nat) (T k : Int) :
    total (fun _ => tent T k) N = (N : Int)*tent T k := by
  induction N with
  | zero => simp [total]
  | succ N ih =>
    rw [total, ih, Int.ofNat_succ, Int.add_mul, Int.one_mul]

theorem low_response (N c : Nat) (T k : Int) (ht : 0 ≤ T) (h0 : 0 ≤ k) (hk : k ≤ T) :
    far N c T k = 0 ∧ far N c T (-k) = 0 ∧
    total (fun _ => tent T k) N = (N : Int)*tent T k :=
  ⟨far_low N c T k ht hk, far_low N c T (-k) ht (by omega), near_sum N T k⟩

/-- At order one, the common low-frequency contribution is at least
N/2 in units of T. -/
theorem first_penalty (N : Nat) (T : Int) (ht : 2 ≤ T) :
    (N : Int)*T ≤ 2*total (fun _ => tent T 1) N := by
  rw [near_sum, Int.mul_left_comm]
  apply Int.mul_le_mul_of_nonneg_left _ (by omega)
  unfold tent
  omega

end Triangles

/-- Slopes in the strip |k-h*j| ≤ W span at most 2W/J when j ≥ J > 0.
For integral slopes the number of possibilities is at most the span plus one. -/
theorem slope_span {k j J W h₁ h₂ : Int} (hj : J ≤ j) (hh : h₁ ≤ h₂)
    (hleft : k-h₁*j ≤ W) (hright : -W ≤ k-h₂*j) :
    (h₂-h₁)*J ≤ 2*W := by
  have h := Int.mul_le_mul_of_nonneg_left hj (show 0 ≤ h₂-h₁ by omega)
  rw [Int.sub_mul h₂ h₁ j] at h
  omega

#print axioms periodic
#print axioms example_columns
#print axioms example_counts
#print axioms route_range
#print axioms undo_route
#print axioms route_undo
#print axioms bijective_schedule
#print axioms cycle_sum
#print axioms far_formula
#print axioms far_plateau
#print axioms far_low
#print axioms negative_center
#print axioms near_sum
#print axioms low_response
#print axioms first_penalty
#print axioms slope_span

end PrimeSieve.ColumnScales
