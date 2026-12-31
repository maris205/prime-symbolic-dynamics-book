import Init

/-!
Finite resonance tests for a quadratic spatial phase.
X,Y are the two group counts, c,d their sieve hit counts. The target
has angular order k = 1 or 2 and spatial index 1. The competing orders
are K,r. The two assumptions below come from the stationary-address
ratio and from equality of the constant terms of the phase derivatives.
No stationary-phase or integral estimates are used or proved here.
-/

namespace PrimeSieve.ChirpResonance

/-- Strict overlap of the normalized stationary addresses. -/
def overlap (k K X Y : Nat) : Prop :=
  k*Y < 2*K*X ∧ K*X < 2*k*Y

/-- Squared and cleared constant-term equality. -/
def matching (k K r X Y c d : Nat) : Prop :=
  (k*(15-c))^2 * Y = (K*r*(15-d))^2 * X

private theorem even_of_even_square {b : Nat} (h : b^2 % 2 = 0) :
    b = 2*(b/2) := by
  rw [Nat.pow_two, Nat.mul_mod] at h
  rcases (show b%2 = 0 ∨ b%2 = 1 by omega) with r | r
  · omega
  · rw [r] at h
    contradiction

/-- Infinite descent on the positive integer a. -/
theorem twice_square_ne_square {a b : Nat} (ha : 0 < a) :
    2*a^2 ≠ b^2 := by
  induction a using Nat.strongInductionOn generalizing b with
  | ind a ih =>
    intro h
    have hb := even_of_even_square (b := b) (by rw [← h, Nat.mul_mod_right])
    let e := b/2
    have step : 2*e^2 = a^2 := by
      have t : 2*a^2 = (2*e)^2 := h.trans (congrArg (fun x : Nat => x^2) hb)
      rw [Nat.mul_pow, show 2^2 = 4 from rfl] at t
      omega
    have pos : 0 < a^2 := Nat.pow_pos ha
    have he : 0 < e := by
      by_cases u : e = 0
      · rw [u, show (0 : Nat)^2 = 0 from rfl] at step
        omega
      · omega
    have less : e < a := by
      apply Nat.lt_of_not_le
      intro le
      have cmp := Nat.pow_le_pow_left le 2
      omega
    exact ih e less he step

/-- A scale ratio twice any positive square cannot match. -/
theorem no_twice_square {a b t X : Nat} (ha : 0 < a) (ht : 0 < t) (hx : 0 < X) :
    a^2 * (2*t^2*X) ≠ b^2 * X := by
  intro h
  rw [← Nat.mul_assoc] at h
  have eq := Nat.eq_of_mul_eq_mul_right hx h
  rw [← Nat.mul_assoc, Nat.mul_comm _ 2, Nat.mul_assoc, ← Nat.mul_pow] at eq
  exact twice_square_ne_square (Nat.mul_pos ha ht) eq

private theorem sq_inj {a b : Nat} (h : a^2 = b^2) : a = b := by
  have mono : ∀ {x y : Nat}, x < y → x^2 < y^2 := by
    intro x y lt
    rw [Nat.pow_two, Nat.pow_two]
    exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_right x (Nat.le_of_lt lt))
      (Nat.mul_lt_mul_of_pos_left lt (by omega))
  rcases Nat.lt_trichotomy a b with ha | eq | hb
  · exact False.elim (Nat.ne_of_lt (mono ha) h)
  · exact eq
  · exact False.elim (Nat.ne_of_lt (mono hb) h.symm)

variable {k K r X Y c d : Nat}

private theorem intercept_bounds (m : Nat) (hd : d ≤ 2) :
    13*m ≤ m*(15-d) ∧ m*(15-d) ≤ 15*m := by
  rw [Nat.mul_comm m]
  exact ⟨Nat.mul_le_mul_right m (by omega), Nat.mul_le_mul_right m (by omega)⟩

/-- Eliminating the scale ratio leaves only a bounded range of K. -/
theorem order_bound (hk : 0 < k) (hK : 0 < K) (hr : 0 < r) (hx : 0 < X)
    (hc : c ≤ 2) (hd : d ≤ 2) (ov : overlap k K X Y)
    (eq : matching k K r X Y c d) : 169*K < 450*k := by
  have lb : 13*K ≤ K*r*(15-d) :=
    Nat.le_trans (Nat.mul_le_mul_left 13 (Nat.le_mul_of_pos_right _ hr))
      (intercept_bounds (K*r) hd).1
  have ub := (intercept_bounds k hc).2
  have hp : 0 < (k*(15-c))^2 := Nat.pow_pos (Nat.mul_pos hk (by omega))
  have hpos := Nat.mul_pos (Nat.mul_pos hk hK) hx
  apply (Nat.mul_lt_mul_left hpos).mp
  calc
    _ = k*((13*K)^2*X) := by
      rw [Nat.mul_pow, show 13^2 = 169 from rfl, Nat.pow_two]
      ac_rfl
    _ ≤ k*((K*r*(15-d))^2*X) :=
      Nat.mul_le_mul_left k (Nat.mul_le_mul_right X (Nat.pow_le_pow_left lb _))
    _ = (k*Y)*(k*(15-c))^2 := by
      rw [← eq]
      ac_rfl
    _ < (2*K*X)*(k*(15-c))^2 := Nat.mul_lt_mul_of_pos_right ov.1 hp
    _ ≤ (2*K*X)*(15*k)^2 :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_left ub _)
    _ = _ := by
      rw [Nat.mul_pow, show 15^2 = 225 from rfl, Nat.pow_two,
        show 450 = 2*225 from rfl]
      ac_rfl

theorem scale_bounds (hk : 0 < k) (hk2 : k ≤ 2) (hK : 0 < K) (hr : 0 < r)
    (hx : 0 < X) (hc : c ≤ 2) (hd : d ≤ 2) (ov : overlap k K X Y)
    (eq : matching k K r X Y c d) : X < 4*Y ∧ Y < 8*X := by
  constructor
  · calc
      X ≤ K*X := Nat.le_mul_of_pos_left _ hK
      _ < 2*k*Y := ov.2
      _ ≤ 4*Y := Nat.mul_le_mul_right _ (by omega)
  · have bound := order_bound hk hK hr hx hc hd ov eq
    have h : 2*K ≤ k*8 := by omega
    apply (Nat.mul_lt_mul_left hk).mp
    calc
      k*Y < 2*K*X := ov.1
      _ ≤ k*8*X := Nat.mul_le_mul_right _ h
      _ = k*(8*X) := Nat.mul_assoc _ _ _

/-- At four times the target scale the overlap requires K > 2k,
but the constant-term equation gives 13K ≤ 30k. -/
theorem no_fourfold (hk : 0 < k) (hk2 : k ≤ 2) (hr : 0 < r)
    (hx : 0 < X) (hc : c ≤ 2) (hd : d ≤ 2)
    (ov : overlap k K X (4*X)) : ¬matching k K r X (4*X) c d := by
  intro eq
  have lo := ov.1
  rw [← Nat.mul_assoc] at lo
  have lower := (Nat.mul_lt_mul_right hx).mp lo
  unfold matching at eq
  rw [← Nat.mul_assoc, show 4 = 2^2 from rfl, ← Nat.mul_pow] at eq
  have val := sq_inj (Nat.eq_of_mul_eq_mul_right hx eq)
  have lb := (intercept_bounds (K*r) hd).1
  have ub := (intercept_bounds k hc).2
  have kr := Nat.le_mul_of_pos_right K hr
  omega

/-- At equal scales even the two hit counts are forced to agree. -/
theorem same_scale (hk : 0 < k) (hk2 : k ≤ 2) (hr : 0 < r)
    (hx : 0 < X) (hc : c ≤ 2) (hd : d ≤ 2)
    (ov : overlap k K X X) (eq : matching k K r X X c d) :
    K = k ∧ r = 1 ∧ d = c := by
  have val := sq_inj (Nat.eq_of_mul_eq_mul_right hx eq)
  have h1 := intercept_bounds k hc
  have h2 := intercept_bounds (K*r) hd
  have lo := (Nat.mul_lt_mul_right hx).mp ov.1
  have kr := Nat.le_mul_of_pos_right K hr
  have total : K*r = k := by omega
  have same : K = k := by omega
  rw [total] at val
  have labels := Nat.eq_of_mul_eq_mul_left hk val
  have order : K*r = K*1 := by rw [Nat.mul_one, total, same]
  exact ⟨same, Nat.eq_of_mul_eq_mul_left (by omega) order, by omega⟩

private theorem ratios {i j : Nat}
    (a : 2^i < 4*2^j) (b : 2^j < 8*2^i) :
    2^i = 2^j ∨ 2^i = 2*2^j ∨ 2^j = 2*2^i ∨ 2^j = 4*2^i := by
  have hleft : i < 2+j := by
    apply Nat.lt_of_not_le
    intro h
    have le := Nat.pow_le_pow_right (n := 2) (by decide) h
    rw [Nat.pow_add, show (2 : Nat)^2 = 4 from rfl] at le
    omega
  have hright : j < 3+i := by
    apply Nat.lt_of_not_le
    intro h
    have le := Nat.pow_le_pow_right (n := 2) (by decide) h
    rw [Nat.pow_add, show (2 : Nat)^3 = 8 from rfl] at le
    omega
  rcases (show i = j ∨ i = 1+j ∨ j = 1+i ∨ j = 2+i by omega) with h | h | h | h
  · exact Or.inl (by rw [h])
  · exact Or.inr (Or.inl (by rw [h, Nat.pow_add]))
  · exact Or.inr (Or.inr (Or.inl (by rw [h, Nat.pow_add])))
  · exact Or.inr (Or.inr (Or.inr (by rw [h, Nat.pow_add])))

/-- Isolation of the first two angular orders, at spatial index 1.
The two dyadic exponents may belong to two blocks with the same X. -/
theorem isolated {i j : Nat} (hk : 0 < k) (hk2 : k ≤ 2)
    (hK : 0 < K) (hr : 0 < r) (hc : c ≤ 2) (hd : d ≤ 2)
    (ov : overlap k K (2^i) (2^j)) (eq : matching k K r (2^i) (2^j) c d) :
    2^j = 2^i ∧ K = k ∧ r = 1 ∧ d = c := by
  have hx : 0 < (2 : Nat)^i := Nat.pow_pos (by decide)
  have hy : 0 < (2 : Nat)^j := Nat.pow_pos (by decide)
  have bounds := scale_bounds hk hk2 hK hr hx hc hd ov eq
  rcases ratios bounds.1 bounds.2 with h | h | h | h
  · rw [← h] at ov eq
    exact ⟨h.symm, same_scale hk hk2 hr hx hc hd ov eq⟩
  · unfold matching at eq
    rw [h] at eq
    have pos : 0 < K*r*(15-d) := Nat.mul_pos (Nat.mul_pos hK hr) (by omega)
    exact False.elim (no_twice_square (t := 1) pos (by decide) hy eq.symm)
  · unfold matching at eq
    rw [h] at eq
    have pos : 0 < k*(15-c) := Nat.mul_pos hk (by omega)
    exact False.elim (no_twice_square (t := 1) pos (by decide) hx eq)
  · rw [h] at ov eq
    exact False.elim (no_fourfold hk hk2 hr hx hc hd ov eq)

#print axioms twice_square_ne_square
#print axioms no_twice_square
#print axioms order_bound
#print axioms scale_bounds
#print axioms no_fourfold
#print axioms same_scale
#print axioms isolated

end PrimeSieve.ChirpResonance
