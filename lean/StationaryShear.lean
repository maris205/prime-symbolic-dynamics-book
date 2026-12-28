import Init

/-!
Finite frequency tests for linear shear. The zero lattice mode has
frequency parameter k²σ/√X. We work with its square after clearing
positive denominators. No statements here assume an asymptotic
expansion or even the presence of a stationary point.
-/

namespace PrimeSieve.StationaryShear

private theorem even_of_even_square {b : Nat} (h : b^2 % 2 = 0) :
    b = 2*(b/2) := by
  rw [Nat.pow_two, Nat.mul_mod] at h
  rcases (show b%2 = 0 ∨ b%2 = 1 by omega) with r | r
  · omega
  · rw [r] at h
    contradiction

/-- Descend from a positive solution (a,b) to (b/2,a). -/
theorem twice_square_ne_square {a b : Nat} (ha : 0 < a) :
    2*a^2 ≠ b^2 := by
  induction a using Nat.strongInductionOn generalizing b with
  | ind a ih =>
    intro h
    have hb := even_of_even_square (b := b) (by rw [← h, Nat.mul_mod_right])
    let c := b/2
    have step : 2*c^2 = a^2 := by
      have t : 2*a^2 = (2*c)^2 := h.trans (congrArg (fun x : Nat => x^2) hb)
      rw [Nat.mul_pow, show 2^2 = 4 from rfl] at t
      omega
    have pos : 0 < a^2 := Nat.pow_pos ha
    have hc : 0 < c := by
      by_cases u : c = 0
      · rw [u, show (0 : Nat)^2 = 0 from rfl] at step
        omega
      · omega
    have less : c < a := by
      apply Nat.lt_of_not_le
      intro le
      have cmp := Nat.pow_le_pow_left le 2
      omega
    exact ih c less hc step

private theorem sq_lt {a b : Nat} (h : a < b) : a^2 < b^2 := by
  rw [Nat.pow_two, Nat.pow_two]
  exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_right a (Nat.le_of_lt h))
    (Nat.mul_lt_mul_of_pos_left h (by omega))

private theorem sq_inj {a b : Nat} : a^2 = b^2 ↔ a = b := by
  constructor
  · intro h
    rcases Nat.lt_trichotomy a b with ha | eq | hb
    · exact False.elim (Nat.ne_of_lt (sq_lt ha) h)
    · exact eq
    · exact False.elim (Nat.ne_of_lt (sq_lt hb) h.symm)
  · rintro rfl
    rfl

/-- Cleared equality of the squared zero-mode frequencies. -/
def collision (k σ X k' σ' X' : Nat) : Prop :=
  (k^4 * σ^2) * X' = (k'^4 * σ'^2) * X

variable {k σ X k' σ' X' t q q' : Nat}

theorem collision_square :
    collision k σ X k' σ' X' ↔
    (k^2 * σ)^2 * X' = (k'^2 * σ')^2 * X := by
  unfold collision
  rw [Nat.mul_pow, Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul]

/-- Every size ratio twice a positive square excludes collision,
even with different positive integer shear labels. -/
theorem no_twice_square (hk : 0 < k) (hs : 0 < σ) (hX : 0 < X) (ht : 0 < t) :
    ¬collision k σ X k' σ' (2*t^2*X) := by
  intro h
  rw [collision_square, ← Nat.mul_assoc] at h
  have eq := Nat.eq_of_mul_eq_mul_right hX h
  rw [← Nat.mul_assoc, Nat.mul_comm _ 2, Nat.mul_assoc, ← Nat.mul_pow] at eq
  exact twice_square_ne_square
    (Nat.mul_pos (Nat.mul_pos (Nat.pow_pos hk) hs) ht) eq

theorem no_adjacent (hk : 0 < k) (hs : 0 < σ) (hX : 0 < X) :
    ¬collision k σ X k' σ' (2*X) :=
  no_twice_square (t := 1) hk hs hX (by decide)

/-- With size ratio t², the shear labels obey a linear scaling law
after weighting by the square of each harmonic. -/
theorem square_ratio (hX : 0 < X) :
    collision k σ X k' σ' (t^2*X) ↔ (k^2*σ)*t = k'^2*σ' := by
  rw [collision_square, ← Nat.mul_assoc, ← Nat.mul_pow]
  constructor
  · intro h
    exact sq_inj.mp (Nat.eq_of_mul_eq_mul_right hX h)
  · intro h
    rw [h]

theorem scale_sixteen (hs : 0 < σ) (hX : 0 < X) :
    collision k σ X k' σ (16*X) ↔ k' = 2*k := by
  rw [show (16 : Nat) = 4^2 from rfl, square_ratio hX, Nat.mul_right_comm,
    Nat.mul_comm (k^2) 4, show (4 : Nat) = 2^2 from rfl, ← Nat.mul_pow]
  constructor
  · intro h
    exact (sq_inj.mp (Nat.eq_of_mul_eq_mul_right hs h)).symm
  · rintro rfl
    rfl

theorem scale_sixteen_match (hk : 0 < k) (hs : 0 < σ) (hX : 0 < X) :
    collision k σ X k' σ (16*X) ∧ k*q = k'*q' ↔ k' = 2*k ∧ q = 2*q' := by
  rw [scale_sixteen hs hX]
  constructor
  · rintro ⟨rfl, h⟩
    rw [Nat.mul_comm 2 k, Nat.mul_assoc] at h
    exact ⟨rfl, Nat.eq_of_mul_eq_mul_left hk h⟩
  · rintro ⟨rfl, rfl⟩
    rw [Nat.mul_comm 2 k, Nat.mul_assoc]
    exact ⟨rfl, rfl⟩

/-- The squared left endpoint of the active height interval at
scale X is σ²X³. Rescaling the height by the fixed parameter c is
implicit. The squared right endpoint is sixteen times this. -/
def entry (σ X : Nat) : Nat := σ^2 * X^3

/-- For shear labels in {1,2}, even the latest right endpoint at X
does not exceed the earliest left endpoint at 4X. -/
theorem disjoint_large (hs : σ ≤ 2) (hs' : 0 < σ') (h : 4*X ≤ X') :
    16 * entry σ X ≤ entry σ' X' := by
  unfold entry
  calc
    _ ≤ 16 * (2^2 * X^3) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hs _))
    _ = (4*X)^3 := by rw [Nat.mul_pow, ← Nat.mul_assoc]
    _ ≤ X'^3 := Nat.pow_le_pow_left h _
    _ ≤ _ := Nat.le_mul_of_pos_left _ (Nat.pow_pos hs')

/-- At separated dyadic levels a frequency collision and overlapping
active intervals cannot occur together for labels in {1,2}. -/
theorem disjoint_or_distinct (hk : 0 < k) (hs : 0 < σ) (hi : σ ≤ 2)
    (hs' : 0 < σ') (hX : 0 < X) (hscale : X' = 2*X ∨ 4*X ≤ X') :
    16 * entry σ X ≤ entry σ' X' ∨ ¬collision k σ X k' σ' X' := by
  rcases hscale with rfl | h
  · exact Or.inr (no_adjacent hk hs hX)
  · exact Or.inl (disjoint_large hi hs' h)

theorem same_scale (hX : 0 < X) :
    collision k σ X k' σ' X ↔ k^2*σ = k'^2*σ' := by
  rw [collision_square]
  constructor
  · intro h
    exact sq_inj.mp (Nat.eq_of_mul_eq_mul_right hX h)
  · intro h
    rw [h]

/-- At a repeated scale with shear labels in {1,2}, equality forces
both the harmonic and the label to be identical. -/
theorem same_scale_binary (hk : 0 < k) (hk' : 0 < k') (hX : 0 < X)
    (hs : σ = 1 ∨ σ = 2) (hs' : σ' = 1 ∨ σ' = 2) :
    collision k σ X k' σ' X ↔ k = k' ∧ σ = σ' := by
  rw [same_scale hX]
  constructor
  · intro h
    by_cases eq : σ = σ'
    · have pos : 0 < σ := by omega
      rw [← eq] at h
      exact ⟨sq_inj.mp (Nat.eq_of_mul_eq_mul_right pos h), eq⟩
    · rcases hs with rfl | rfl <;> rcases hs' with rfl | rfl
      · contradiction
      · rw [Nat.mul_one, Nat.mul_comm _ 2] at h
        exact False.elim (twice_square_ne_square hk' h.symm)
      · rw [Nat.mul_one, Nat.mul_comm _ 2] at h
        exact False.elim (twice_square_ne_square hk h)
      · contradiction
  · rintro ⟨rfl, rfl⟩
    rfl

/-- For a periodic shear, the competing sideband (k,r) has normalized
stationary coordinate u/(k*r²) at the frequency of (1,1).
Both coordinates must belong to [1,2). -/
theorem periodic_first {r : Nat} (hk : 0 < k) (hr : 0 < r)
    (hfreq : X' = (k*r)^2 * X) (hactive : k * r^2 < 2) :
    k = 1 ∧ r = 1 ∧ X' = X := by
  have kbound := Nat.le_mul_of_pos_right k (Nat.pow_pos hr : 0 < r^2)
  have rbound := Nat.le_mul_of_pos_left (r^2) hk
  have row : r ≤ r^2 := by
    rw [Nat.pow_two]
    exact Nat.le_mul_of_pos_right r hr
  have ek : k = 1 := by omega
  have er : r = 1 := by omega
  rw [ek, er, show ((1 : Nat)*1)^2 = 1 from rfl, Nat.one_mul] at hfreq
  exact ⟨ek, er, hfreq⟩

/-- Equivalent overlap check before dividing through by k*X:
the second stationary address is k times the first one. -/
theorem periodic_first_overlap {r : Nat} (hk : 0 < k) (hr : 0 < r)
    (hfreq : X' = (k*r)^2 * X) (hoverlap : X' < 2*(k*X)) :
    k = 1 ∧ r = 1 ∧ X' = X := by
  have hx : 0 < X := by
    by_cases h : X = 0
    · rw [h, Nat.mul_zero, Nat.mul_zero] at hoverlap
      omega
    · omega
  apply periodic_first hk hr hfreq
  have eq : (k*r)^2 * X = k * ((k*r^2)*X) := by
    rw [Nat.mul_pow, Nat.pow_two k, Nat.mul_assoc k k, Nat.mul_assoc]
  rw [hfreq, eq, Nat.mul_left_comm 2 k] at hoverlap
  exact (Nat.mul_lt_mul_right hx).mp ((Nat.mul_lt_mul_left hk).mp hoverlap)

#print axioms twice_square_ne_square
#print axioms collision_square
#print axioms no_twice_square
#print axioms no_adjacent
#print axioms square_ratio
#print axioms scale_sixteen
#print axioms scale_sixteen_match
#print axioms disjoint_large
#print axioms disjoint_or_distinct
#print axioms same_scale
#print axioms same_scale_binary
#print axioms periodic_first
#print axioms periodic_first_overlap

end PrimeSieve.StationaryShear
