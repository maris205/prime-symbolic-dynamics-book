import Init

/-!
Integer bookkeeping for angular orders, repeated sampling on residue
classes, and the focused Fourier example. All congruences use remainders
of natural numbers. The estimates for Fourier amplitudes are separate.
-/

namespace PrimeSieve.CriticalFocus

variable {k M M' J J' j j' s i r : Nat}

/-- The target band is J+s/M. Its partner has order k and index j. -/
def Hit (M M' k s J j : Nat) : Prop :=
  k*j*M = (J*M+s)*M'

def cycleLength (k M' : Nat) : Nat := k / Nat.gcd k M'

def grid (k M' s i : Nat) : Nat := (s + i*M') % k

private theorem balanced {x y m : Nat} (h : x % m = y % m) :
    x + m * (y / m) = y + m * (x / m) := by
  have hx := Nat.mod_add_div x m
  have hy := Nat.mod_add_div y m
  omega

private theorem shifted_iff {x y m : Nat} :
    x % m = (x+y) % m ↔ m ∣ y := by
  constructor
  · intro h
    have he := balanced h
    have hd : m ∣ y + m * (x / m) := by
      rw [Nat.add_assoc] at he
      rw [← Nat.add_left_cancel he]
      exact Nat.dvd_mul_right _ _
    exact (Nat.dvd_add_iff_left (Nat.dvd_mul_right _ _)).mpr hd
  · intro h
    obtain ⟨u, rfl⟩ := h
    rw [Nat.add_mul_mod_self_left]

/-- Dividing the order by the gcd gives the exact period of the step. -/
theorem period_dvd_iff (hk : 0 < k) (M' w : Nat) :
    k ∣ w*M' ↔ cycleLength k M' ∣ w := by
  have hd := Nat.gcd_dvd_left k M'
  have hp := Nat.gcd_pos_of_pos_left M' hk
  have he : Nat.gcd k M' * cycleLength k M' = k := Nat.mul_div_cancel' hd
  constructor
  · intro h
    have hboth := Nat.dvd_gcd (Nat.dvd_mul_left k w) h
    rw [Nat.gcd_mul_left, Nat.mul_comm w] at hboth
    obtain ⟨u, hu⟩ := hboth
    refine ⟨u, Nat.eq_of_mul_eq_mul_left hp ?_⟩
    rw [hu, ← Nat.mul_assoc, he]
  · rintro ⟨u, rfl⟩
    obtain ⟨v, hv⟩ := Nat.gcd_dvd_right k M'
    refine ⟨u*v, ?_⟩
    calc
      _ = cycleLength k M' * u * (Nat.gcd k M' * v) :=
        congrArg (cycleLength k M' * u * ·) hv
      _ = Nat.gcd k M' * cycleLength k M' * (u*v) := by ac_rfl
      _ = _ := by rw [he]

theorem numerator_dvd (h : Hit M M' k s J j) (hc : Nat.gcd k M' = 1) :
    k ∣ J*M+s := by
  have hd : k ∣ (J*M+s)*M' := by
    unfold Hit at h
    rw [← h, Nat.mul_assoc]
    exact Nat.dvd_mul_right _ _
  have both := Nat.dvd_gcd (Nat.dvd_mul_left k (J*M+s)) hd
  rw [Nat.gcd_mul_left, hc, Nat.mul_one] at both
  exact both

private theorem grid_step_iff (hk : 0 < k) (M' s i w : Nat) :
    grid k M' s i = grid k M' s (i+w) ↔
    i % cycleLength k M' = (i+w) % cycleLength k M' := by
  unfold grid
  rw [Nat.add_mul, ← Nat.add_assoc, shifted_iff, period_dvd_iff hk, shifted_iff]

theorem grid_iff (hk : 0 < k) (M' s i j : Nat) :
    grid k M' s i = grid k M' s j ↔
    i % cycleLength k M' = j % cycleLength k M' := by
  rcases Nat.le_total i j with h | h
  · obtain ⟨w, rfl⟩ := Nat.exists_eq_add_of_le h
    exact grid_step_iff hk M' s i w
  · obtain ⟨w, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [eq_comm, eq_comm (a := (j+w) % cycleLength k M')]
    exact grid_step_iff hk M' s j w

theorem same_remainder (hk : 0 < k) (hm : Nat.gcd k M = 1)
    (hm' : Nat.gcd k M' = 1) (h : Hit M M' k s J j) (h' : Hit M M' k s J' j') :
    J % k = J' % k := by
  have hg : grid k M s J = grid k M s J' := by
    unfold grid
    rw [Nat.add_comm s, Nat.add_comm s, Nat.mod_eq_zero_of_dvd (numerator_dvd h hm'),
        Nat.mod_eq_zero_of_dvd (numerator_dvd h' hm')]
  have hr := (grid_iff hk M s J J').mp hg
  simpa [cycleLength, hm] using hr

private theorem mul_residue {x y m : Nat} (h : x % m = y % m) (t : Nat) :
    t*x % m = t*y % m := by
  rw [Nat.mul_mod, Nat.mul_mod t y, h]

private theorem strong_induction {P : Nat → Prop} (k : Nat)
    (ind : ∀ n, (∀ m, m < n → P m) → P n) : P k := by
  suffices ∀ n, n ≤ k → P n from this k (Nat.le_refl _)
  induction k with
  | zero =>
    intro n h
    apply ind
    intro m hm
    omega
  | succ k ih =>
    intro n h
    apply ind
    intro m hm
    exact ih m (by omega)

/-- A constructive Euclidean-algorithm witness for the gcd on the sampled grid. -/
private theorem gcd_on_grid (k M' : Nat) :
    ∃ i, (i*M') % k = Nat.gcd k M' % k := by
  induction k using strong_induction generalizing M' with
  | ind k ih =>
    rcases Nat.eq_zero_or_pos k with h | hk
    · subst k
      exact ⟨1, by rw [Nat.one_mul, Nat.gcd_zero_left]⟩
    let t := M' % k
    let d := Nat.gcd k M'
    obtain ⟨u, hu⟩ := ih t (Nat.mod_lt M' hk) k
    rw [← Nat.gcd_rec k M'] at hu
    let A := d/t
    let B := (u*k)/t
    have h : u*k + t*A = d + t*B := balanced hu
    have ht : ∀ v : Nat, t*v % k = M'*v % k := by
      intro v
      rw [Nat.mul_comm, Nat.mul_comm M']
      exact mul_residue (Nat.mod_mod M' k) v
    have he : M'*A % k = (d + M'*B) % k := by
      rw [← ht A, ← Nat.mul_add_mod k u (t*A), Nat.mul_comm k u, h,
          Nat.add_mod, ht B, ← Nat.add_mod]
    refine ⟨A + (k-1)*B, ?_⟩
    calc
      _ = (M'*A + (k-1)*(M'*B)) % k := by rw [Nat.add_mul]; congr 1; ac_rfl
      _ = (d + M'*B + (k-1)*(M'*B)) % k := by
        rw [Nat.add_mod, he, ← Nat.add_mod]
      _ = (d + k*(M'*B)) % k := by
        rw [Nat.add_assoc, Nat.add_comm (M'*B), ← Nat.succ_mul,
            show (k-1).succ = k by omega]
      _ = _ := by rw [Nat.add_mul_mod_self_left]

theorem cycle_positive (hk : 0 < k) (M' : Nat) : 0 < cycleLength k M' := by
  have he : Nat.gcd k M' * cycleLength k M' = k :=
    Nat.mul_div_cancel' (Nat.gcd_dvd_left k M')
  rcases Nat.eq_zero_or_pos (cycleLength k M') with hz | hp
  · rw [hz, Nat.mul_zero] at he
    omega
  · exact hp

theorem grid_injective (hk : 0 < k) (s : Nat)
    (hi : i < cycleLength k M') (hj : j < cycleLength k M')
    (h : grid k M' s i = grid k M' s j) : i = j := by
  have hm := (grid_iff hk M' s i j).mp h
  rwa [Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj] at hm

/-- Each period visits exactly once every point of the specified gcd class. -/
theorem grid_cover (hk : 0 < k) (M' s r : Nat) :
    (∃ i, i < cycleLength k M' ∧ grid k M' s i = r) ↔
    r < k ∧ r % Nat.gcd k M' = s % Nat.gcd k M' := by
  let d := Nat.gcd k M'
  have hd : d ∣ k := Nat.gcd_dvd_left k M'
  constructor
  · rintro ⟨i, _, rfl⟩
    refine ⟨Nat.mod_lt _ hk, ?_⟩
    have hdiv : d ∣ i*M' := Nat.dvd_trans (Nat.gcd_dvd_right _ _) (Nat.dvd_mul_left _ _)
    unfold grid
    rw [Nat.mod_mod_of_dvd _ hd]
    exact (shifted_iff.mpr hdiv).symm
  · rintro ⟨hr, he⟩
    have hs : s ≤ r+k*s := by
      have hle := Nat.mul_le_mul_right s (show 1 ≤ k from hk)
      rw [Nat.one_mul] at hle
      omega
    obtain ⟨v, hv⟩ := Nat.exists_eq_add_of_le hs
    have hdv : d ∣ v := by
      apply (shifted_iff (x := s)).mp
      rw [← hv, ← shifted_iff.mpr (Nat.dvd_trans hd (Nat.dvd_mul_right k s))]
      exact he.symm
    obtain ⟨w, hw⟩ := hdv
    obtain ⟨u, hu⟩ := gcd_on_grid k M'
    have hu' : w*u*M' % k = v % k := by
      rw [Nat.mul_assoc, mul_residue hu, hw, Nat.mul_comm d]
    refine ⟨(w*u) % cycleLength k M', Nat.mod_lt _ (cycle_positive hk M'), ?_⟩
    rw [(grid_iff hk M' s _ (w*u)).mpr (Nat.mod_mod _ _)]
    unfold grid
    rw [Nat.add_mod, hu', ← Nat.add_mod, ← hv, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hr]

/-- Both signs occur in the cosine expansion. -/
def Alias (P a k j : Nat) : Prop :=
  (a*k) % P = j % P ∨ (a*k+j) % P = 0

variable {P K a : Nat}

theorem exact_multiple (ha : (a*K) % P = 1) (t : Nat) :
    (a*(K*t)) % P = t % P := by
  have h : (a*K) % P = 1 % P := by
    rw [← ha, Nat.mod_mod]
  rw [← Nat.mul_assoc, Nat.mul_comm (a*K), mul_residue h, Nat.mul_one]

/-- In the low spatial range, only the positive congruence can contribute,
and its angular order is exactly K times its spatial index. -/
theorem focused_order (ha : (a*K) % P = 1) (hk : 0 < k) (hs : 2*k ≤ P)
    (hj : 2*(K*j) < P) (he : Alias P a k j) : k = K*j := by
  have h₁ : (K*(a*k)) % P = k := by
    rw [Nat.mul_left_comm, exact_multiple ha, Nat.mod_eq_of_lt (by omega : k < P)]
  rcases he with h | h
  · have h₂ := mul_residue h K
    rwa [h₁, Nat.mod_eq_of_lt (by omega : K*j < P)] at h₂
  · have h₂ := mul_residue (show (a*k+j) % P = 0 % P by rw [h, Nat.zero_mod]) K
    rw [Nat.mul_add, Nat.add_mod, h₁, Nat.add_mod_mod,
        Nat.mod_eq_of_lt (by omega : k+K*j < P), Nat.mul_zero, Nat.zero_mod] at h₂
    exact False.elim (Nat.ne_of_gt (Nat.lt_of_lt_of_le hk (Nat.le_add_right k (K*j))) h₂)

theorem off_multiple_gap (ha : (a*K) % P = 1) (hs : 2*k ≤ P)
    (hn : ¬ K ∣ k) (he : Alias P a k j) : P ≤ 2*K*j := by
  have hk : 0 < k := Nat.pos_of_ne_zero (fun hz => hn (hz ▸ Nat.dvd_zero K))
  rw [Nat.mul_assoc]
  rcases Nat.lt_or_ge (2*(K*j)) P with hj | hj
  · exact (hn ⟨j, focused_order ha hk hs hj he⟩).elim
  · exact hj

#print axioms period_dvd_iff
#print axioms numerator_dvd
#print axioms grid_iff
#print axioms same_remainder
#print axioms cycle_positive
#print axioms grid_injective
#print axioms grid_cover
#print axioms exact_multiple
#print axioms focused_order
#print axioms off_multiple_gap

end PrimeSieve.CriticalFocus
