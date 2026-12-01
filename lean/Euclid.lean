import Init

/-! Elementary prime sieves with a strict cutoff. No external library is needed. -/
namespace PrimeSieve

/-- The elementary no-proper-divisor definition of a natural prime. -/
def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d, 2 ≤ d → d < p → ¬ d ∣ p

/-- At the strict cutoff b, exactly prime holes q < b are active. -/
def Stage (b n : Nat) : Prop :=
  ∀ q, IsPrime q → q < b → ¬ q ∣ n

theorem prime_divisor (n : Nat) (hn : 2 ≤ n) :
    ∃ p, IsPrime p ∧ p ∣ n := by
  induction n using Nat.strongInductionOn
  rename_i n ih
  by_cases h : ∃ d, 2 ≤ d ∧ d < n ∧ d ∣ n
  · obtain ⟨d, hd, hlt, hdvd⟩ := h
    obtain ⟨p, hp, hpd⟩ := ih d hlt hd
    exact ⟨p, hp, Nat.dvd_trans hpd hdvd⟩
  · exact ⟨n, ⟨hn, fun d hd hlt hdvd => h ⟨d, hd, hlt, hdvd⟩⟩,
           Nat.dvd_refl n⟩

private theorem prime_two : IsPrime 2 :=
  ⟨by decide, fun d hd hlt => by omega⟩

/-- For each fixed coordinate n there is a cutoff beyond which its symbol stabilizes. -/
theorem stage_eventually_iff_one (n : Nat) :
    ∃ b, ∀ t, b ≤ t → (Stage t n ↔ n = 1) := by
  by_cases hone : n = 1
  · subst n
    refine ⟨0, fun t _ => ⟨fun _ => rfl, fun _ q hq _ hdiv => ?_⟩⟩
    have heq := Nat.eq_one_of_dvd_one hdiv
    have htwo := hq.1
    omega
  · have factor : ∃ q, IsPrime q ∧ q ∣ n := by
      by_cases hzero : n = 0
      · subst n
        exact ⟨2, prime_two, Nat.dvd_zero 2⟩
      · exact prime_divisor n (by omega)
    obtain ⟨q, hq, hdiv⟩ := factor
    refine ⟨q + 1, fun t ht => ⟨fun survives => ?_, fun h => (hone h).elim⟩⟩
    exact (survives q hq (by omega) hdiv).elim

/-- Every finite prefix has a common stabilization cutoff. -/
theorem prefix_stabilizes (len : Nat) :
    ∃ b, ∀ t, b ≤ t → ∀ n, n < len → (Stage t n ↔ n = 1) := by
  induction len with
  | zero => exact ⟨0, fun _ _ n hn => by omega⟩
  | succ len ih =>
    obtain ⟨b, hb⟩ := ih
    obtain ⟨c, hc⟩ := stage_eventually_iff_one len
    refine ⟨max b c, fun t ht n hn => ?_⟩
    by_cases heq : n = len
    · subst n
      exact hc t (Nat.le_trans (Nat.le_max_right _ _) ht)
    · exact hb t (Nat.le_trans (Nat.le_max_left _ _) ht) n (by omega)

/-- Inside the open upper square endpoint, a surviving integer n ≥ 2 is prime
    and at least the cutoff. The cutoff itself need not be prime. -/
theorem square_window {b n : Nat} (hn : 2 ≤ n) (hwin : n < b * b) :
    Stage b n ↔ IsPrime n ∧ b ≤ n := by
  constructor
  · intro hs
    have prime : IsPrime n := by
      refine ⟨hn, fun d hd hdn hdvd => ?_⟩
      obtain ⟨k, hk⟩ := hdvd
      have hk2 : 2 ≤ k := by
        by_cases h0 : k = 0
        · simp [h0] at hk
          omega
        by_cases h1 : k = 1
        · simp [h1] at hk
          omega
        omega
      have small_factor (a : Nat) (ha : 2 ≤ a) (hab : a < b)
          (han : a ∣ n) : False := by
        obtain ⟨q, hq, hqa⟩ := prime_divisor a ha
        have hle := Nat.le_of_dvd (by omega : 0 < a) hqa
        exact hs q hq (by omega) (Nat.dvd_trans hqa han)
      by_cases hdb : d < b
      · exact small_factor d hd hdb ⟨k, hk⟩
      · have hkb : k < b := by
          by_cases h : b ≤ k
          · have lower : b * b ≤ d * k := Nat.mul_le_mul (by omega) h
            omega
          · omega
        exact small_factor k hk2 hkb ⟨d, by rw [hk, Nat.mul_comm]⟩
    refine ⟨prime, ?_⟩
    by_cases h : n < b
    · exact (hs n prime h (Nat.dvd_refl n)).elim
    · omega
  · intro h q hq hqb hdiv
    exact h.1.2 q hq.1 (Nat.lt_of_lt_of_le hqb h.2) hdiv

/-- Full natural window, including zero and one, for every b ≥ 3. -/
theorem natural_square_window {b n : Nat} (hb : 3 ≤ b) (hwin : n < b * b) :
    Stage b n ↔ n = 1 ∨ (IsPrime n ∧ b ≤ n) := by
  by_cases hz : n = 0
  · subst n
    constructor
    · intro h
      exact (h 2 prime_two (by omega) (Nat.dvd_zero 2)).elim
    · intro h
      rcases h with h | ⟨_, hle⟩ <;> omega
  by_cases hone : n = 1
  · subst n
    refine ⟨fun _ => Or.inl rfl, fun _ q hq _ hdiv => ?_⟩
    have heq := Nat.eq_one_of_dvd_one hdiv
    have hp2 := hq.1
    omega
  simpa [hone] using square_window (by omega : 2 ≤ n) hwin

private def factorial : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * factorial n

private theorem factorial_pos (n : Nat) : 0 < factorial n := by
  induction n with
  | zero => decide
  | succ n ih => exact Nat.mul_pos (Nat.zero_lt_succ n) ih

private theorem dvd_factorial {p n : Nat} (hp : 0 < p) (hn : p ≤ n) :
    p ∣ factorial n := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases heq : p = n + 1
    · subst p
      exact Nat.dvd_mul_right _ _
    · exact Nat.dvd_trans (ih (by omega)) (Nat.dvd_mul_left _ _)

/-- Euclid's factorial-plus-one argument, in the unbounded-prime form. -/
theorem primes_unbounded (n : Nat) : ∃ p, n < p ∧ IsPrime p := by
  have hpos := factorial_pos n
  obtain ⟨p, hp, hdiv⟩ := prime_divisor (factorial n + 1) (by omega)
  refine ⟨p, ?_, hp⟩
  by_cases h : p ≤ n
  · have hp2 := hp.1
    have hfac := dvd_factorial (by omega : 0 < p) h
    have hone : p ∣ 1 := (Nat.dvd_add_iff_right hfac).mpr hdiv
    have heq := Nat.eq_one_of_dvd_one hone
    omega
  · omega

#print axioms prime_divisor
#print axioms stage_eventually_iff_one
#print axioms prefix_stabilizes
#print axioms square_window
#print axioms natural_square_window
#print axioms primes_unbounded

end PrimeSieve
