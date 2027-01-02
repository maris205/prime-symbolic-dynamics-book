import Init

/-!
Finite arithmetic for integer receivers and a common angular grid.
The rotation lemma uses explicit algebraic hypotheses, so no library
of complex numbers is needed. The mass, length and energy estimates are
inputs to the last lemma, which clears their denominators.
-/

namespace PrimeSieve.IntegerGrowth

/-- Write the common denominator K as a*L. The displacement v can
be on either side of the harmonic n*K. -/
theorem offset_iff (a L n v : Int) :
    L ∣ n * (a * L) + v ↔ L ∣ v := by
  have h : L ∣ n * (a * L) := by
    rw [← Int.mul_assoc]
    exact Int.dvd_mul_left _ _
  constructor
  · intro hs
    have hh := Int.dvd_sub hs h
    rw [show n * (a * L) + v - n * (a * L) = v by omega] at hh
    exact hh
  · exact Int.dvd_add h

/-- For an admissible offset the physical index is forced. -/
theorem hit_iff (a L n w k : Int) (hL : L ≠ 0) :
    L * k = n * (a * L) + L * w ↔ k = n * a + w := by
  rw [← Int.mul_assoc, Int.mul_comm (n*a) L, ← Int.mul_add]
  exact Int.mul_eq_mul_left_iff hL

/-- Passing two successive divisibility tests is equivalent to
passing the test on the composite grid, including the recovered index. -/
theorem two_stages (L T v : Int) :
    (∃ w : Int, v = L * w ∧ T ∣ w) ↔ L * T ∣ v := by
  constructor
  · rintro ⟨w, h, u, hu⟩
    exact ⟨u, by rw [h, hu, Int.mul_assoc]⟩
  · rintro ⟨u, hu⟩
    exact ⟨T * u, by rw [hu, Int.mul_assoc], u, rfl⟩

section Roots

variable {A : Type} [OfNat A 0] [Add A]

/-- The elementary properties of rotation by s/L turns used below.
For a complex amplitude this is multiplication by exp(2π i s/L). -/
structure Rotation (A : Type) [OfNat A 0] [Add A] (L : Nat) where
  positive : 0 < L
  assoc : ∀ x y z : A, x + y + z = x + (y + z)
  comm : ∀ x y : A, x + y = y + x
  zero_add : ∀ x : A, 0 + x = x
  add_zero : ∀ x : A, x + 0 = x
  cancel : ∀ x y z : A, x + y = x + z → y = z
  turn : Int → A → A
  turn_zero : ∀ s, turn s 0 = 0
  linear : ∀ s x y, turn s (x + y) = turn s x + turn s y
  compose : ∀ s t x, turn (s+t) x = turn s (turn t x)
  period : ∀ s x, (L : Int) ∣ s → turn s x = x
  fixed : ∀ s x, ¬ (L : Int) ∣ s → turn s x = x → x = 0

def total (f : Nat → A) : Nat → A
  | 0 => 0
  | m + 1 => total f m + f m

namespace Rotation

variable {L : Nat} (R : Rotation A L)

def sample (s : Int) (x : A) (i : Nat) := R.turn (s * i) x

/-- Shift a partial orbit sum by one root. The two boundary terms
are retained so no subtraction or division is needed. -/
theorem shift (s : Int) (x : A) (m : Nat) :
    total (R.sample s x) m + R.sample s x m =
      x + R.turn s (total (R.sample s x) m) := by
  induction m with
  | zero =>
    rw [total, R.turn_zero, R.zero_add, R.add_zero]
    unfold sample
    rw [show ((0:Nat) : Int) = 0 by rfl, Int.mul_zero]
    exact R.period _ _ (Int.dvd_zero _)
  | succ m ih =>
    have step : R.sample s x (m+1) = R.turn s (R.sample s x m) := by
      unfold sample
      rw [Int.ofNat_succ, Int.mul_add, Int.mul_one, Int.add_comm, R.compose]
    rw [total, R.linear, ih, step, R.assoc]

/-- The unnormalised sum over all L roots vanishes off the grid. -/
theorem off_grid (s : Int) (x : A) (h : ¬ (L : Int) ∣ s) :
    total (R.sample s x) L = 0 := by
  have last : R.sample s x L = x := R.period _ _ (Int.dvd_mul_left _ _)
  have hshift := R.shift s x L
  rw [last] at hshift
  apply R.fixed s _ h
  rw [R.comm _ x] at hshift
  exact R.cancel _ _ _ hshift.symm

/-- The exact root selector at any signed displacement v. -/
theorem selector (a n v : Int) (x : A) :
    total (R.sample (n * (a * L) + v) x) L =
      if (L : Int) ∣ v then total (fun _ => x) L else 0 := by
  by_cases h : (L : Int) ∣ v
  · rw [if_pos h]
    have hs := (offset_iff a L n v).mpr h
    have he : R.sample (n * (a * L) + v) x = fun _ => x := by
      funext i
      exact R.period _ _ (Int.dvd_trans hs (Int.dvd_mul_right _ _))
    rw [he]
  · rw [if_neg h]
    exact R.off_grid _ x (fun h' => h ((offset_iff a L n v).mp h'))

end Rotation
end Roots

/-- d,D,X,L,k,E can all be numerators with a common denominator.
X bounds the Cauchy term, D the diffuse contribution, and L the
length of the selected arcs. C is a natural upper bound on the constant. -/
theorem cubic_cost {d D X L k E C : Nat}
    (h : d ≤ D + X) (hD : 2 * D ≤ d)
    (hX : X^2 ≤ L * E) (hL : L * d ≤ C * k^2) :
    d^3 ≤ 4 * C * k^2 * E := by
  have hd : d ≤ 2 * X := by omega
  have hs : d^2 ≤ 4 * (L * E) := by
    have ht := Nat.mul_le_mul hd hd
    rw [← Nat.pow_two, ← Nat.pow_two, Nat.mul_pow, show 2^2 = 4 by rfl] at ht
    exact Nat.le_trans ht (Nat.mul_le_mul_left _ hX)
  rw [show d^3 = d^2 * d by rfl]
  apply Nat.le_trans (Nat.mul_le_mul_right d hs)
  rw [Nat.mul_assoc 4 (L*E) d, Nat.mul_right_comm L E d,
      Nat.mul_assoc 4 C (k^2), Nat.mul_assoc 4 (C*k^2) E]
  exact Nat.mul_le_mul_left 4 (Nat.mul_le_mul_right E hL)

#print axioms offset_iff
#print axioms hit_iff
#print axioms two_stages
#print axioms Rotation.shift
#print axioms Rotation.off_grid
#print axioms Rotation.selector
#print axioms cubic_cost

end PrimeSieve.IntegerGrowth
