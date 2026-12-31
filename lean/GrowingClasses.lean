import Init

/-!
Integer isolation for a layer with a prime number of residue classes.
Rational band labels are compared by cross-multiplication. Address
inequalities are written after a common scaling to natural numbers.
Fourier coefficients and estimates for the full variance belong to the text.
-/

namespace PrimeSieve.GrowingClasses

/-- The positive divisors of a prime are one and the prime itself. -/
def PrimePeriod (b : Nat) : Prop :=
  1 < b ∧ ∀ d : Nat, d ∣ b → d = 1 ∨ d = b

/-- Distinct prime periods have no common positive factor beyond one. -/
theorem distinct_coprime {b c : Nat} (hb : PrimePeriod b) (hc : PrimePeriod c)
    (hne : b ≠ c) : Nat.gcd b c = 1 := by
  rcases hb.2 _ (Nat.gcd_dvd_left b c) with h | h
  · exact h
  rcases hc.2 _ (Nat.gcd_dvd_right b c) with g | g
  · exact g
  · exact False.elim (hne (h.symm.trans g))

/-- At order one, j/b cannot be any order times any spatial index over
a distinct prime c, as long as j is not a multiple of b. -/
theorem cross_layer {b c j : Nat} (hb : PrimePeriod b) (hc : PrimePeriod c)
    (hne : b ≠ c) (hj : ¬ b ∣ j) (k' j' : Nat) : j*c ≠ k'*j'*b := by
  intro he
  have h : b ∣ j*c := by rw [he]; exact Nat.dvd_mul_left b _
  have both := Nat.dvd_gcd (Nat.dvd_mul_left b j) h
  rw [Nat.gcd_mul_left, distinct_coprime hb hc hne, Nat.mul_one] at both
  exact hj both

/-- At a common band, multiplying the first-order address by an order
of at least two leaves the same half-open dyadic layer. -/
theorem order_escapes {X w k' : Nat} (hw : X ≤ w ∧ w < 2*X) (hk : 2 ≤ k') :
    2*X ≤ k'*w :=
  Nat.mul_le_mul hk hw.1

/-- The first-order term has exactly one possible (period, order, index)
triple. Repeated physical blocks are not distinguished here. -/
theorem first_order_isolated {b c j k' j' X w : Nat}
    (hb : PrimePeriod b) (hc : PrimePeriod c) (hj : ¬ b ∣ j)
    (hk : 0 < k') (he : j*c = k'*j'*b)
    (hw : X ≤ w ∧ w < 2*X) (hin : b = c → k'*w < 2*X) :
    c = b ∧ k' = 1 ∧ j' = j := by
  have heq : b = c := by
    by_cases h : b = c
    · exact h
    · exact False.elim (cross_layer hb hc h hj k' j' he)
  have hn : ¬ 2 ≤ k' := fun h => Nat.not_lt_of_ge (order_escapes hw h) (hin heq)
  have hk1 : k' = 1 := by omega
  rw [← heq, hk1, Nat.one_mul] at he
  exact ⟨heq.symm, hk1, Nat.eq_of_mul_eq_mul_right (by have := hb.1; omega) he.symm⟩

/-- The representative of a residue in the L-th complete block. -/
def representative (b L s : Nat) : Nat := L*b+s

theorem representative_range {b s : Nat} (L : Nat) (hs : s < b) :
    L*b ≤ representative b L s ∧ representative b L s < (L+1)*b := by
  unfold representative
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem representative_mod {b s : Nat} (L : Nat) (hs : s < b) :
    representative b L s % b = s := by
  unfold representative
  rw [Nat.mul_comm L b, Nat.mul_add_mod, Nat.mod_eq_of_lt hs]

theorem nonzero_representative {b s : Nat} (L : Nat) (hs : 0 < s ∧ s < b) :
    ¬ b ∣ representative b L s := by
  intro h
  have hz := Nat.mod_eq_zero_of_dvd h
  rw [representative_mod L hs.2] at hz
  omega

/-- Every index of the block comes from exactly one residue. -/
theorem representative_cover {b L j : Nat} (hj : L*b ≤ j ∧ j < (L+1)*b) :
    ∃ s : Nat, s < b ∧ representative b L s = j ∧
      ∀ t : Nat, representative b L t = j → t = s := by
  rw [Nat.add_mul, Nat.one_mul] at hj
  refine ⟨j-L*b, by omega, ?_, ?_⟩
  · unfold representative
    omega
  · intro t ht
    unfold representative at ht
    omega

/-- Winding Q times a power of two on column s. -/
def winding (Q s : Nat) : Nat := Q * 2^s

/-- If the second residue is larger, a collision transfers the whole
power-of-two ratio to the first angular order. -/
theorem winding_shift {Q k l s t : Nat} (hq : 0 < Q) (hst : s ≤ t) :
    k * winding Q s = l * winding Q t ↔ k = l * 2^(t-s) := by
  have hp : 0 < winding Q s := Nat.mul_pos hq (Nat.two_pow_pos _)
  have h : winding Q t = winding Q s * 2^(t-s) := by
    unfold winding
    rw [Nat.mul_assoc, ← Nat.pow_add, Nat.add_sub_of_le hst]
  rw [h, Nat.mul_comm (winding Q s) (2^(t-s)), ← Nat.mul_assoc]
  exact ⟨Nat.eq_of_mul_eq_mul_right hp, fun hkl => congrArg (· * winding Q s) hkl⟩

theorem strict_shift {Q k l s t : Nat} (hq : 0 < Q) (hst : s < t)
    (he : k * winding Q s = l * winding Q t) : 2 ∣ k := by
  have h := (winding_shift hq (Nat.le_of_lt hst)).mp he
  have ht : t-s = (t-s-1).succ := by omega
  rw [ht, Nat.pow_succ, ← Nat.mul_assoc] at h
  rw [h]
  exact Nat.dvd_mul_left _ _

/-- Odd orders can meet only on the same residue and at the same order. -/
theorem odd_order_unique {Q k l s t : Nat} (hq : 0 < Q)
    (hk : ¬ 2 ∣ k) (hl : ¬ 2 ∣ l)
    (he : k * winding Q s = l * winding Q t) : k = l ∧ s = t := by
  have hst : ¬ s < t := fun h => hk (strict_shift hq h he)
  have hts : ¬ t < s := fun h => hl (strict_shift hq h he.symm)
  have h : s = t := by omega
  rw [← h] at he
  exact ⟨Nat.eq_of_mul_eq_mul_right (Nat.mul_pos hq (Nat.two_pow_pos _)) he, h⟩

/-- A fixed positive angular order separates all residue windings. -/
theorem fixed_order_unique {Q k s t : Nat} (hq : 0 < Q) (hk : 0 < k)
    (he : k * winding Q s = k * winding Q t) : s = t := by
  have h := Nat.eq_of_mul_eq_mul_left hk he
  have h1 : 1 * winding Q s = 1 * winding Q t := by rw [h]
  exact (odd_order_unique hq (by decide) (by decide) h1).2

/-- With possibly overlapping periods, a competing order coprime to
its own period must divide the first-order numerator. -/
theorem collision_order_dvd {M M' J s k' j' : Nat}
    (hc : Nat.gcd k' M' = 1) (he : (M*J+s)*M' = k'*j'*M) :
    k' ∣ M*J+s := by
  have hd : k' ∣ (M*J+s)*M' := by
    rw [he, Nat.mul_assoc]
    exact Nat.dvd_mul_right _ _
  have both := Nat.dvd_gcd (Nat.dvd_mul_left k' (M*J+s)) hd
  rw [Nat.gcd_mul_left, hc, Nat.mul_one] at both
  exact both

/-- A divisor of Q dividing a number with remainder one must be one. -/
theorem unit_residue_divisor {Q k n : Nat}
    (hq : k ∣ Q) (hr : n % Q = 1) (h : k ∣ n) : k = 1 := by
  have hd := (Nat.dvd_mod_iff hq).mpr h
  rw [hr] at hd
  exact Nat.eq_one_of_dvd_one hd

/-- A first-order representative chosen to be one modulo Q excludes
all competing orders larger than one among the divisors of Q. -/
theorem unit_order_collision {M M' J s k' j' Q : Nat}
    (hc : Nat.gcd k' M' = 1) (he : (M*J+s)*M' = k'*j'*M)
    (hq : k' ∣ Q) (hr : (M*J+s) % Q = 1) : k' = 1 :=
  unit_residue_divisor hq hr (collision_order_dvd hc he)

/-- Distinct representatives below d remain distinct after scaling
by M'/d and reducing modulo the positive multiple M' of d. -/
theorem scaled_mod_injective {M' d P P' : Nat}
    (hm : 0 < M') (hd : d ∣ M') (hp : P < d) (hp' : P' < d)
    (he : (P*(M'/d)) % M' = (P'*(M'/d)) % M') : P = P' := by
  have hpos : 0 < M'/d := by
    have hmul := Nat.mul_div_cancel' hd
    rcases Nat.eq_zero_or_pos (M'/d) with hz | h
    · rw [hz, Nat.mul_zero] at hmul
      omega
    · exact h
  have hlt := Nat.mul_lt_mul_of_pos_right hp hpos
  have hlt' := Nat.mul_lt_mul_of_pos_right hp' hpos
  rw [Nat.mul_div_cancel' hd] at hlt hlt'
  rw [Nat.mod_eq_of_lt hlt, Nat.mod_eq_of_lt hlt'] at he
  exact Nat.eq_of_mul_eq_mul_right hpos he

#print axioms distinct_coprime
#print axioms cross_layer
#print axioms order_escapes
#print axioms first_order_isolated
#print axioms representative_range
#print axioms representative_mod
#print axioms nonzero_representative
#print axioms representative_cover
#print axioms winding_shift
#print axioms strict_shift
#print axioms odd_order_unique
#print axioms fixed_order_unique
#print axioms collision_order_dvd
#print axioms unit_residue_divisor
#print axioms unit_order_collision
#print axioms scaled_mod_injective

end PrimeSieve.GrowingClasses
