import Init

/-!
Finite counting estimates for a joint sample of roots.
These are integer inequalities with denominators cleared. The Fourier
identity and the estimates of the two coordinate axes are inputs.
-/

namespace PrimeSieve.RootStrata

/-- A finite sum over [0,n). -/
def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => total f n + f n

theorem sum_bound {n a b : Nat} {f g : Nat → Nat}
    (h : ∀ i < n, a * f i ≤ b * g i) :
    a * total f n ≤ b * total g n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [total, total, Nat.mul_add, Nat.mul_add]
    exact Nat.add_le_add (ih (fun i hi => h i (by omega))) (h n (by omega))

/-- Each diagonal entry of a nonnegative matrix contributes once. -/
theorem diagonal_bound {n h : Nat} {K : Nat → Nat → Nat}
    (hd : ∀ i < n, h ≤ K i i) :
    n * h ≤ total (fun i => total (K i) n) n := by
  have term : ∀ (f : Nat → Nat) (N i : Nat), i < N → f i ≤ total f N := by
    intro f N
    induction N with
    | zero => intros; omega
    | succ N ih =>
      intro i hi
      rw [total]
      by_cases he : i = N
      · rw [he]; omega
      · have := ih i (by omega)
        omega
  have agg : ∀ m ≤ n, m * h ≤ total (fun i => total (K i) n) m := by
    intro m
    induction m with
    | zero => simp [total]
    | succ m ih =>
      intro hm
      have hl : m < n := by omega
      rw [Nat.succ_mul, total]
      exact Nat.add_le_add (ih (by omega)) (Nat.le_trans (hd m hl) (term (K m) n m hl))
  exact agg n (Nat.le_refl n)

/-- The origin occurs in both axes. Removing them leaves the interior. -/
theorem remove_axes {n J K origin xAxis uAxis interior : Nat}
    {pair : Nat → Nat → Nat} (hd : ∀ i < n, J * K ≤ pair i i)
    (hsplit : total (fun i => total (pair i) n) n + origin =
        interior + xAxis + uAxis) :
    n * (J * K) + origin ≤ interior + xAxis + uAxis := by
  rw [← hsplit]
  exact Nat.add_le_add_right (diagonal_bound hd) _

/-- If each axis uses at most a quarter of the diagonal budget,
at least half of that budget survives off the axes. -/
theorem half_survives {D origin xAxis uAxis interior : Nat}
    (hd : D + origin ≤ interior + xAxis + uAxis)
    (hx : 4 * xAxis ≤ D) (hu : 4 * uAxis ≤ D) :
    D + 2 * origin ≤ 2 * interior := by omega

/-- Charge a band to its occupancy, only when it fits the cap. -/
def light (cap count : Nat) : Nat := if count ≤ cap then count else 0

/-- The mass lost to dense bands is bounded by the count of ordered
pairs of distinct entries in the same band, divided by the cap. -/
theorem light_mass (f : Nat → Nat) (n cap : Nat) :
    cap * total f n ≤ cap * total (fun i => light cap (f i)) n +
      total (fun i => f i * (f i - 1)) n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [total, total, total, Nat.mul_add, Nat.mul_add]
    by_cases h : f n ≤ cap
    · have hz := Nat.zero_le (f n * (f n - 1))
      simp only [light, if_pos h] at *
      omega
    · have hc := Nat.mul_le_mul_left (f n) (show cap ≤ f n - 1 by omega)
      rw [Nat.mul_comm (f n) cap] at hc
      have hz := Nat.zero_le (cap * light cap (f n))
      omega

/-- For a rational threshold with square root p/q, the choice
p*S ≤ q*K*d gives the quadratic bound on usable mass. -/
theorem usable_mass {U d p q S K : Nat} (hq : 0 < q)
    (hm : q * U ≤ d * (p * S)) (hscale : p * S ≤ q * (K * d)) :
    U ≤ K * d^2 := by
  have h := Nat.le_trans hm (Nat.mul_le_mul_left d hscale)
  rw [Nat.mul_left_comm d q, Nat.mul_left_comm d K, ← Nat.pow_two] at h
  exact Nat.le_of_mul_le_mul_left h hq

/-- Cancel the square after setting R = 2*(1+U) in the dual test.
Both S and V may be multiplied by the same denominator. -/
theorem test_bound {S V U : Nat}
    (ht : (1+U)^2 * S ≤ V * (2*(1+U))^3) :
    S ≤ 8 * (1+U) * V := by
  have hpos : 0 < (1+U)^2 := by
    rw [Nat.pow_two]
    exact Nat.mul_pos (by omega) (by omega)
  have he : V * (2*(1+U))^3 = (1+U)^2 * (8 * (1+U) * V) := by
    rw [Nat.mul_pow, show (2:Nat)^3 = 8 by decide, Nat.pow_succ (1+U) 2]
    ac_rfl
  rw [he] at ht
  exact Nat.le_of_mul_le_mul_left ht hpos

theorem quadratic_budget {U d p q S K V : Nat} (hq : 0 < q)
    (hm : q * U ≤ d * (p * S)) (hscale : p * S ≤ q * (K * d))
    (ht : (1+U)^2 * S ≤ V * (2*(1+U))^3) :
    S ≤ 8 * (1 + K * d^2) * V := by
  have h := usable_mass hq hm hscale
  exact Nat.le_trans (test_bound ht)
    (Nat.mul_le_mul_right V (Nat.mul_le_mul_left 8 (Nat.add_le_add_left h 1)))

#print axioms sum_bound
#print axioms diagonal_bound
#print axioms remove_axes
#print axioms half_survives
#print axioms light_mass
#print axioms usable_mass
#print axioms test_bound
#print axioms quadratic_budget

end PrimeSieve.RootStrata
