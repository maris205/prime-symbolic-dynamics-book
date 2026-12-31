import Init

/-!
Integer separation of the moving bands d/M and e/N.  The quantity
'gap (d*N) (e*M)' is their distance multiplied by M*N when M,N > 0.
Only the discrete index and address claims are checked here.  Bounds
for oscillatory integrals are proved in the text.
-/

namespace PrimeSieve.MobilePeriod

/-- Absolute difference, using natural subtraction in each direction. -/
def gap (x y : Nat) : Nat := x - y + (y - x)

theorem cross_gap {d e M N : Nat} (h : d*N ≠ e*M) :
    1 ≤ gap (d*N) (e*M) := by
  unfold gap
  omega

/-- Inside one level, distinct indices are at least 1/M apart. -/
theorem same_period_gap {d e : Nat} (M : Nat) (h : d ≠ e) :
    M ≤ gap (d*M) (e*M) := by
  unfold gap
  rcases Nat.lt_or_ge d e with hlt | hge
  · have step := Nat.mul_le_mul_right M (show d.succ ≤ e by omega)
    rw [Nat.succ_mul] at step
    omega
  · have step := Nat.mul_le_mul_right M (show e.succ ≤ d by omega)
    rw [Nat.succ_mul] at step
    omega

/-- For a fixed cutoff D, an upward change of less than M/D
separates d/M from *every* e/N, provided 1 ≤ d ≤ D. -/
theorem increasing_periods {d e M N D : Nat}
    (hd : 0 < d) (hD : d ≤ D) (hMN : M < N) (hstep : D*(N-M) < M) :
    d*N ≠ e*M := by
  have lower := Nat.mul_lt_mul_of_pos_left hMN hd
  have upper := Nat.mul_le_mul_right (N-M) hD
  rw [Nat.mul_sub_left_distrib d N M] at upper
  rcases Nat.lt_or_ge d e with hlt | hge
  · have step := Nat.mul_le_mul_right M (show d.succ ≤ e by omega)
    rw [Nat.succ_mul] at step
    omega
  · have step := Nat.mul_le_mul_right M hge
    omega

theorem nearby_period_gap {d e M N D : Nat}
    (hd : 0 < d) (he : 0 < e) (hdD : d ≤ D) (heD : e ≤ D)
    (hne : M ≠ N) (hstep : D * gap M N < min M N) :
    1 ≤ gap (d*N) (e*M) := by
  apply cross_gap
  rcases Nat.lt_or_ge M N with hlt | hge
  · have eq : gap M N = N-M := by unfold gap; omega
    rw [eq] at hstep
    exact increasing_periods hd hdD hlt (by omega)
  · have eq : gap M N = M-N := by unfold gap; omega
    rw [eq] at hstep
    exact Ne.symm (increasing_periods (M := N) (N := M) he heD (by omega) (by omega))

/-- A collision for coprime denominators has numerator divisible by
the corresponding denominator. -/
theorem collision_dvd {d e M N : Nat} (hc : Nat.gcd M N = 1) (h : d*N = e*M) :
    M ∣ d := by
  have hN : M ∣ d*N := by rw [h]; exact Nat.dvd_mul_left M e
  have both := Nat.dvd_gcd (Nat.dvd_mul_left M d) hN
  rw [Nat.gcd_mul_left, hc, Nat.mul_one] at both
  exact both

theorem coprime_period_gap {d e M N : Nat}
    (hc : Nat.gcd M N = 1) (hnd : ¬ M ∣ d) :
    1 ≤ gap (d*N) (e*M) := by
  exact cross_gap (fun h => hnd (collision_dvd hc h))

/-- Elementary prime predicate, avoiding a library primality import. -/
def PrimePeriod (p : Nat) : Prop :=
  1 < p ∧ ∀ a : Nat, a ∣ p → a = 1 ∨ a = p

theorem distinct_prime_gcd {M N : Nat} (hM : PrimePeriod M) (hN : PrimePeriod N)
    (hne : M ≠ N) : Nat.gcd M N = 1 := by
  rcases hM.2 _ (Nat.gcd_dvd_left M N) with h | h
  · exact h
  rcases hN.2 _ (Nat.gcd_dvd_right M N) with h' | h'
  · exact h'
  · exact False.elim (hne (h.symm.trans h'))

/-- No size restrictions on the two band indices. Only the target
numerator must be a nonmultiple of its prime period. -/
theorem prime_nonmultiple_gap {d e M N : Nat}
    (hM : PrimePeriod M) (hN : PrimePeriod N) (hne : M ≠ N)
    (hnd : ¬ M ∣ d) :
    1 ≤ gap (d*N) (e*M) := by
  exact coprime_period_gap (distinct_prime_gcd hM hN hne) hnd

/-- For small target indices the nonmultiple condition is automatic. -/
theorem prime_period_gap {d e M N : Nat}
    (hM : PrimePeriod M) (hN : PrimePeriod N) (hne : M ≠ N)
    (hd : 0 < d) (hsmall : d < M) :
    1 ≤ gap (d*N) (e*M) := by
  apply prime_nonmultiple_gap hM hN hne
  intro h
  have := Nat.le_of_dvd hd h
  omega

/-- If x is in [X,2X), the address x/j falls strictly below X for
every j ≥ 2.  All coordinates may be scaled by a common denominator. -/
theorem address_separation {x X j : Nat}
    (hx : X ≤ x ∧ x < 2*X) (hj : 2 ≤ j) : x < j*X := by
  exact Nat.lt_of_lt_of_le hx.2 (Nat.mul_le_mul_right X hj)

/-- At the band 4k, keeping x and 2x/j in the same dyadic level
restricts the candidate index to the open interval (1,4). -/
theorem double_address_range {x X j : Nat}
    (hx : X ≤ x ∧ x < 2*X) (hj : 1 ≤ j)
    (hr : X*j ≤ 2*x ∧ 2*x < 2*X*j) : 1 < j ∧ j < 4 := by
  constructor
  · rcases Nat.eq_or_lt_of_le hj with h | h
    · subst j
      rw [Nat.mul_one, Nat.mul_one] at hr
      omega
    · exact h
  · rcases Nat.lt_or_ge j 4 with h | h
    · exact h
    · have hbound := Nat.mul_le_mul_left X h
      omega

/-- If 3 does not divide k, only index 2 can divide 4k in (1,4). -/
theorem fourfold_divisor {j k : Nat}
    (hdiv : j ∣ 4*k) (hr : 1 < j ∧ j < 4) (hk : ¬ 3 ∣ k) : j = 2 := by
  rcases (show j = 2 ∨ j = 3 by omega) with h | h
  · exact h
  · subst j
    obtain ⟨q, hq⟩ := hdiv
    apply False.elim
    apply hk
    exact ⟨q-k, by omega⟩

#print axioms cross_gap
#print axioms same_period_gap
#print axioms increasing_periods
#print axioms nearby_period_gap
#print axioms collision_dvd
#print axioms coprime_period_gap
#print axioms distinct_prime_gcd
#print axioms prime_nonmultiple_gap
#print axioms prime_period_gap
#print axioms address_separation
#print axioms double_address_range
#print axioms fourfold_divisor

end PrimeSieve.MobilePeriod
