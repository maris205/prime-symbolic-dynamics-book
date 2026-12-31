import Init

/-!
Discrete geometry of an isolated repeated sieve layer.
The block index is b, the group count is 2^(b-f b), and the width
is 2^(1+f b). For the floor schedule f b = floor(α b), with
0 < α < 1/5, five steps add at most one. The rational case is
constructed below, including the endpoint α = 1/5.

The phase identities concern sums of equal amplitudes.
Estimates justifying equal leading amplitudes are separate.
-/

namespace PrimeSieve.RepeatedLayer

structure Schedule (f : Nat → Nat) : Prop where
  zero : f 0 = 0
  mono : ∀ {i j}, i ≤ j → f i ≤ f j
  five : ∀ i, f (i+5) ≤ f i + 1

def level (f : Nat → Nat) (b : Nat) := b - f b
def groups (f : Nat → Nat) (b : Nat) := 2 ^ level f b
def width (f : Nat → Nat) (b : Nat) := 2 ^ (1 + f b)
def repeated (f : Nat → Nat) (b : Nat) := level f b = level f (b+1)

private theorem div_mono {n m q : Nat} (hq : 0 < q) (h : n ≤ m) :
    n/q ≤ m/q :=
  (Nat.le_div_iff_mul_le hq).mpr (Nat.le_trans (Nat.div_mul_le_self n q) h)

/-- A rational schedule α = a/q satisfies all three hypotheses. -/
theorem rational_schedule {a q : Nat} (hq : 0 < q) (ha : 5*a ≤ q) :
    Schedule (fun i => i*a/q) where
  zero := by rw [Nat.zero_mul, Nat.zero_div]
  mono := fun h => div_mono hq (Nat.mul_le_mul_right a h)
  five := by
    intro i
    calc
      (i+5)*a/q ≤ (i*a+q)/q := div_mono hq (by rw [Nat.add_mul]; omega)
      _ = i*a/q+1 := Nat.add_div_right _ hq

variable {f : Nat → Nat} {b c : Nat}

private theorem bounded (s : Schedule f) (n : Nat) : f n ≤ n := by
  induction n with
  | zero => rw [s.zero]; exact Nat.le_refl 0
  | succ n ih =>
    have h := s.mono (show n+1 ≤ n+5 by omega)
    have e := s.five n
    omega

/-- Equality of adjacent exponents is precisely a width jump. -/
theorem repeat_iff (s : Schedule f) :
    repeated f b ↔ f (b+1) = f b + 1 := by
  have h := bounded s b
  have k := bounded s (b+1)
  unfold repeated level
  omega

/-- The next width jump starts at least five blocks later. -/
theorem separation (s : Schedule f) (hb : repeated f b) (hc : repeated f c)
    (lt : b < c) : b+5 ≤ c := by
  have a := (repeat_iff s).mp hb
  have d := (repeat_iff s).mp hc
  have mid := s.mono (show b+1 ≤ c by omega)
  apply Nat.le_of_not_lt
  intro h
  have u := s.mono (show c+1 ≤ b+5 by omega)
  have v := s.five b
  omega

/-- Neither four-block construction needs to reuse a physical block. -/
theorem disjoint (s : Schedule f) (hb : repeated f b) (hc : repeated f c)
    (ne : b ≠ c) {i : Nat} (lo : b-1 ≤ i) (hi : i ≤ b+2) :
    ¬ (c-1 ≤ i ∧ i ≤ c+2) := by
  rcases Nat.lt_or_gt_of_ne ne with h | h
  · have gap := separation s hb hc h
    omega
  · have gap := separation s hc hb h
    omega

/-- The two central levels agree, and the outside levels differ by one
from that common level. The exponent on the right increases by one. -/
theorem four_exponents (s : Schedule f) (hb : repeated f b) (lo : 2 ≤ b) :
    f (b-1) = f b ∧ f (b+1) = f b + 1 ∧ f (b+2) = f b + 1 ∧
    level f (b-1) + 1 = level f b ∧ level f (b+1) = level f b ∧
    level f (b+2) = level f b + 1 := by
  have jump := (repeat_iff s).mp hb
  have left := s.mono (show b-1 ≤ b by omega)
  have right := s.mono (show b+1 ≤ b+2 by omega)
  have upper := s.mono (show b+2 ≤ b-1+5 by omega)
  have span := s.five (b-1)
  have lb := bounded s (b-1)
  unfold level
  omega

/-- The exact group counts are (X/2, X, X, 2X).
The exact widths are (h, h, 2h, 2h). -/
theorem four_blocks (s : Schedule f) (hb : repeated f b) (lo : 2 ≤ b) :
    2 * groups f (b-1) = groups f b ∧ groups f (b+1) = groups f b ∧
    groups f (b+2) = 2 * groups f b ∧
    width f (b-1) = width f b ∧ width f (b+1) = 2 * width f b ∧
    width f (b+2) = 2 * width f b := by
  obtain ⟨l, m, r, x, y, z⟩ := four_exponents s hb lo
  unfold groups width
  have twice (n : Nat) : 2^(n+1) = 2*2^n := by
    rw [Nat.pow_succ, Nat.mul_comm]
  constructor
  · rw [← twice, x]
  constructor
  · rw [y]
  constructor
  · rw [z, twice]
  constructor
  · rw [l]
  constructor
  · rw [m, ← Nat.add_assoc, twice]
  · rw [r, ← Nat.add_assoc, twice]

/-- The forward construction uses the repeat and its next two layers. -/
theorem forward_exponents (s : Schedule f) (hb : repeated f b) :
    f (b+1) = f b + 1 ∧ f (b+2) = f b + 1 ∧ f (b+3) = f b + 1 ∧
    level f (b+1) = level f b ∧ level f (b+2) = level f b + 1 ∧
    level f (b+3) = level f b + 2 := by
  have jump := (repeat_iff s).mp hb
  have h₁ := s.mono (show b+1 ≤ b+2 by omega)
  have h₂ := s.mono (show b+2 ≤ b+3 by omega)
  have h₃ := s.mono (show b+3 ≤ b+5 by omega)
  have upper := s.five b
  have lb := bounded s b
  unfold level
  omega

/-- Exact group counts (X,X,2X,4X) and widths (h,2h,2h,2h). -/
theorem forward_blocks (s : Schedule f) (hb : repeated f b) :
    groups f (b+1) = groups f b ∧ groups f (b+2) = 2 * groups f b ∧
    groups f (b+3) = 4 * groups f b ∧
    width f (b+1) = 2 * width f b ∧ width f (b+2) = 2 * width f b ∧
    width f (b+3) = 2 * width f b := by
  obtain ⟨l, m, r, x, y, z⟩ := forward_exponents s hb
  unfold groups width
  have twice (n : Nat) : 2^(n+1) = 2*2^n := by
    rw [Nat.pow_succ, Nat.mul_comm]
  have fourfold (n : Nat) : 2^(n+2) = 4*2^n := by
    rw [Nat.pow_add, show (2 : Nat)^2 = 4 from rfl, Nat.mul_comm]
  rw [x, y, z, l, m, r, ← Nat.add_assoc, fourfold, twice, twice]
  exact ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- Forward blocks of distinct repeats are disjoint. -/
theorem forward_disjoint (s : Schedule f) (hb : repeated f b) (hc : repeated f c)
    (ne : b ≠ c) {i : Nat} (lo : b ≤ i) (hi : i ≤ b+3) :
    ¬ (c ≤ i ∧ i ≤ c+3) := by
  rcases Nat.lt_or_gt_of_ne ne with h | h
  · have gap := separation s hb hc h
    omega
  · have gap := separation s hc hb h
    omega

private theorem even_sign (n : Nat) : (-1 : Int)^(2*n) = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Nat.mul_succ, show 2*n+2 = (2*n+1)+1 from rfl,
      Int.pow_succ, Int.pow_succ, ih]
    decide

/-- A half turn cancels odd orders and doubles even ones. -/
theorem pair_sign (n : Nat) :
    1 + (-1 : Int)^(2*n+1) = 0 ∧ 1 + (-1 : Int)^(2*n) = 2 := by
  rw [Int.pow_succ, even_sign]
  decide

/-- At the aligned orders (j,2j,2j,4j) both outer terms have sign
(-1)^j and both central terms have sign +1. -/
theorem four_sign (n : Nat) :
    2 + 2 * (-1 : Int)^(2*n+1) = 0 ∧ 2 + 2 * (-1 : Int)^(2*n) = 4 := by
  rw [Int.pow_succ, even_sign]
  decide

/-- Coordinates of the unit phase at n quarter turns. -/
def quarter (n : Nat) : Int × Int :=
  match n % 4 with
  | 0 => (1,0)
  | 1 => (0,1)
  | 2 => (-1,0)
  | _ => (0,-1)

def sumFour (w x y z : Int × Int) : Int × Int :=
  (w.1+x.1+y.1+z.1, w.2+x.2+y.2+z.2)

/-- The sum of 1, (-1)^k, i^k, (-i)^k in integer coordinates. -/
theorem quarter_sum (k : Nat) :
    sumFour (quarter 0) (quarter (2*k)) (quarter k) (quarter (3*k)) =
      if k % 4 = 0 then (4,0) else (0,0) := by
  unfold quarter
  rcases (show k%4 = 0 ∨ k%4 = 1 ∨ k%4 = 2 ∨ k%4 = 3 by omega) with h | h | h | h
  · rw [show 2*k%4 = 0 by omega, show 3*k%4 = 0 by omega, h]
    decide
  · rw [show 2*k%4 = 2 by omega, show 3*k%4 = 3 by omega, h]
    decide
  · rw [show 2*k%4 = 0 by omega, show 3*k%4 = 2 by omega, h]
    decide
  · rw [show 2*k%4 = 2 by omega, show 3*k%4 = 1 by omega, h]
    decide

/-- At y = a/q ≤ 1/2, multiply 3y³/8 + y⁵/192 ≤ 289/6144 by
6144 q⁵. The two summands are bounded separately. -/
theorem polynomial_bound {a q : Nat} (h : 2*a ≤ q) :
    2304*a^3*q^2 + 32*a^5 ≤ 289*q^5 := by
  have cubic := Nat.mul_le_mul_right (q^2) (Nat.pow_le_pow_left h 3)
  have fifth := Nat.pow_le_pow_left h 5
  rw [Nat.mul_pow, show 2^3 = 8 from rfl, Nat.mul_assoc, ← Nat.pow_add,
      show 3+2 = 5 from rfl] at cubic
  rw [Nat.mul_pow, show 2^5 = 32 from rfl] at fifth
  rw [Nat.mul_assoc]
  omega

/-- Strict comparison with 1/20 - 1/16000 = 799/16000.
This proves the rational comparison only, not the Bessel estimates. -/
theorem strict_margin {a q : Nat} (hq : 0 < q) (h : 2*a ≤ q) :
    16000*(2304*a^3*q^2 + 32*a^5) < 799*6144*q^5 := by
  have bound := polynomial_bound h
  have pos : 0 < q^5 := Nat.pow_pos hq
  omega

#print axioms rational_schedule
#print axioms repeat_iff
#print axioms separation
#print axioms disjoint
#print axioms four_exponents
#print axioms four_blocks
#print axioms forward_exponents
#print axioms forward_blocks
#print axioms forward_disjoint
#print axioms pair_sign
#print axioms four_sign
#print axioms quarter_sum
#print axioms polynomial_bound
#print axioms strict_margin

end PrimeSieve.RepeatedLayer
