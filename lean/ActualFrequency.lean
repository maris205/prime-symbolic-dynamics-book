import Init

/-!
Arithmetic for the actual-frequency construction.  A branch denominator
is d * 2^i + 1.  The common modulus d need not itself be prime.
Residues below are exact integer identities, not bounds for Fourier sums.
-/

namespace PrimeSieve.ActualFrequency

def denominator (d i : Nat) : Nat := d * 2^i + 1

/-- Every exponent gap up to H is covered by the common modulus. -/
def Covers (d H : Nat) : Prop :=
  ∀ t : Nat, 0 < t → t ≤ H → 2^t - 1 ∣ d

variable {d i j H g : Nat}

/-- Removing the common exponential term leaves a number depending only
on the gap, not the size of the denominator. -/
theorem gap_identity (d i t : Nat) :
    denominator d i * 2^t = denominator d (i+t) + (2^t - 1) := by
  unfold denominator
  rw [Nat.add_mul, Nat.one_mul, Nat.pow_add, Nat.mul_assoc,
      Nat.add_assoc, Nat.add_sub_of_le (Nat.two_pow_pos t)]

theorem common_dvd_gap (hij : i < j) (hi : g ∣ denominator d i)
    (hj : g ∣ denominator d j) : g ∣ 2^(j-i) - 1 := by
  have h := Nat.dvd_trans hi (Nat.dvd_mul_right _ (2^(j-i)))
  rw [gap_identity, Nat.add_sub_of_le (Nat.le_of_lt hij)] at h
  have hsub := Nat.dvd_sub (Nat.le_add_right _ _) h hj
  rw [Nat.add_sub_cancel_left] at hsub
  exact hsub

theorem coprime_modulus (d i : Nat) : Nat.gcd d (denominator d i) = 1 := by
  apply Nat.eq_one_of_dvd_one
  have ha := Nat.dvd_trans (Nat.gcd_dvd_left d (denominator d i))
    (Nat.dvd_mul_right d (2^i))
  have hb := Nat.gcd_dvd_right d (denominator d i)
  unfold denominator at *
  have hsub := Nat.dvd_sub (Nat.le_add_right _ _) hb ha
  rw [Nat.add_sub_cancel_left] at hsub
  exact hsub

/-- The hypotheses allow both 0, ..., H-1 and 1, ..., H as index sets. -/
theorem coprime_of_lt (hc : Covers d H) (hij : i < j) (hj : j ≤ H) :
    Nat.gcd (denominator d i) (denominator d j) = 1 := by
  have hsmall := hc (j-i) (Nat.sub_pos_of_lt hij) (Nat.le_trans (Nat.sub_le j i) hj)
  have hi := Nat.gcd_dvd_left (denominator d i) (denominator d j)
  have hdiv := common_dvd_gap hij hi (Nat.gcd_dvd_right _ _)
  have h := Nat.dvd_gcd (Nat.dvd_trans hdiv hsmall) hi
  rw [coprime_modulus] at h
  exact Nat.eq_one_of_dvd_one h

theorem pairwise_coprime (hc : Covers d H) (hi : i ≤ H) (hj : j ≤ H)
    (hne : i ≠ j) : Nat.gcd (denominator d i) (denominator d j) = 1 := by
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · exact coprime_of_lt hc h hj
  · rw [Nat.gcd_comm]
    exact coprime_of_lt hc h hi

/-- A nontrivial divisor used to cover denominators can cover at most one index. -/
theorem distinct_divisor (hc : Covers d H) (hi : i ≤ H) (hj : j ≤ H)
    (hg : 1 < g) (gi : g ∣ denominator d i) (gj : g ∣ denominator d j) : i = j := by
  by_cases heq : i = j
  · exact heq
  · have h := Nat.dvd_gcd gi gj
    rw [pairwise_coprime hc hi hj heq, Nat.dvd_one] at h
    exact False.elim ((Nat.ne_of_gt hg) h)

/-- An explicit even choice, before scaling to the required size. -/
def baseModulus : Nat → Nat
  | 0 => 2
  | h+1 => baseModulus h * (2^(h+1) - 1)

theorem base_positive (H : Nat) : 0 < baseModulus H := by
  induction H with
  | zero => exact Nat.zero_lt_succ 1
  | succ h ih =>
    exact Nat.mul_pos ih (Nat.sub_pos_of_lt (Nat.one_lt_two_pow (Nat.succ_ne_zero h)))

theorem base_even (H : Nat) : 2 ∣ baseModulus H := by
  induction H with
  | zero => exact Nat.dvd_refl _
  | succ h ih => exact Nat.dvd_trans ih (Nat.dvd_mul_right _ _)

theorem base_covers (H : Nat) : Covers (baseModulus H) H := by
  induction H with
  | zero =>
    intro t ht ht0
    exact False.elim ((Nat.not_le_of_lt ht) ht0)
  | succ h ih =>
    intro t ht htH
    rcases Nat.lt_or_eq_of_le htH with hlt | heq
    · exact Nat.dvd_trans (ih t ht (Nat.le_of_lt_succ hlt)) (Nat.dvd_mul_right _ _)
    · rw [heq]
      exact Nat.dvd_mul_left _ _

theorem scaled_covers (hb : baseModulus H ∣ d) : Covers d H :=
  fun t ht htH => Nat.dvd_trans (base_covers H t ht htH) hb

/-- Even d makes d/2 a nonzero element of order two modulo d. -/
theorem half_turn (hd : 0 < d) (he : 2 ∣ d) (L : Nat) :
    (d*L + d/2) % d = d/2 ∧ d/2 ≠ 0 ∧ (d/2 + d/2) % d = 0 := by
  have hlt := Nat.div_lt_self hd (show 1 < 2 from by decide)
  have hdouble : d/2 + d/2 = d := by
    rw [← Nat.two_mul, Nat.mul_div_cancel' he]
  refine ⟨by rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hlt], ?_, ?_⟩
  · intro h
    rw [h, Nat.zero_add] at hdouble
    exact (Nat.ne_of_gt hd) hdouble.symm
  · rw [hdouble, Nat.mod_self]

theorem branch_residue (d i : Nat) (k : Int) :
    k * ↑(denominator d i) % (↑d : Int) = k % ↑d := by
  unfold denominator
  rw [Int.natCast_add, Int.natCast_mul, Int.natCast_one, Int.mul_add,
    Int.mul_one, Int.add_comm, Int.mul_left_comm, Int.add_mul_emod_self_left]

/-- The centre need only lie close to the selected residue u, with signed error e. -/
theorem offset_residue (d i : Nat) (k n u L e : Int) :
    (k * ↑(denominator d i) - n*(↑d*L + (u+e))) % (↑d : Int) =
      (k - n*(u+e)) % ↑d := by
  rw [Int.sub_emod, branch_residue, Int.mul_add n (↑d*L),
    Int.add_comm (n * (↑d*L)), Int.mul_left_comm n (↑d : Int),
    Int.add_mul_emod_self_left, ← Int.sub_emod]

theorem error_bound (k n e : Int) :
    (k - n*e).natAbs ≤ k.natAbs + n.natAbs*e.natAbs := by
  rw [← Int.natAbs_mul]
  exact Int.natAbs_sub_le _ _

section Approximation

variable {C L G m q f F ω : Int}

/-- A geometric error bound survives multiplication by any signed harmonic.
The variables can already have been scaled to clear rational denominators. -/
theorem near_integer {ε : Nat} (h : (C*L - G*m).natAbs ≤ ε) (k : Int) :
    (k*C*L - k*G*m).natAbs ≤ k.natAbs*ε := by
  rw [Int.mul_assoc, Int.mul_assoc k G, ← Int.mul_sub, Int.natAbs_mul]
  exact Nat.mul_le_mul_left _ h

/-- Subtracting the centre and then restoring it isolates the branch error. -/
theorem frequency_identity (n k : Int)
    (hq : q = F*C) (hf : f = F*G) (hω : ω = k*q) :
    (ω - n*f)*L + n*f*L - k*f*m = F*k*(C*L - G*m) := by
  rw [Int.sub_mul, Int.sub_add_cancel, hω, hq, hf,
    Int.mul_left_comm k F, Int.mul_left_comm k F,
    ← Int.mul_assoc F k C, ← Int.mul_assoc F k G,
    Int.mul_assoc (F*k) C, Int.mul_assoc (F*k) G, ← Int.mul_sub]

theorem frequency_bound {ε : Nat} (h : (C*L - G*m).natAbs ≤ ε) (n k : Int)
    (hq : q = F*C) (hf : f = F*G) (hω : ω = k*q) :
    ((ω - n*f)*L + n*f*L - k*f*m).natAbs ≤ F.natAbs*k.natAbs*ε := by
  rw [frequency_identity n k hq hf hω, Int.natAbs_mul, Int.natAbs_mul]
  exact Nat.mul_le_mul_left _ h

/-- A further integer multiple of the translation scales the bound by |j|. -/
theorem translated_bound {ε : Nat} (h : (C*L - G*m).natAbs ≤ ε) (n k j : Int)
    (hq : q = F*C) (hf : f = F*G) (hω : ω = k*q) :
    (j*((ω - n*f)*L + n*f*L - k*f*m)).natAbs ≤
      j.natAbs*(F.natAbs*k.natAbs*ε) := by
  rw [Int.natAbs_mul]
  exact Nat.mul_le_mul_left _ (frequency_bound h n k hq hf hω)

end Approximation

#print axioms gap_identity
#print axioms common_dvd_gap
#print axioms coprime_modulus
#print axioms coprime_of_lt
#print axioms pairwise_coprime
#print axioms distinct_divisor
#print axioms base_positive
#print axioms base_even
#print axioms base_covers
#print axioms scaled_covers
#print axioms half_turn
#print axioms branch_residue
#print axioms offset_residue
#print axioms error_bound
#print axioms near_integer
#print axioms frequency_identity
#print axioms frequency_bound
#print axioms translated_bound

end PrimeSieve.ActualFrequency
