import Init

namespace PrimeSieve.WordOpening

/-! Section 6.12. Exact rational model for repeated critical encounters.

Use x = num / den in (0,1) for the initial magnitude and t = p / q for
the parameter change. The first 2k+1 maps are f_1(z) = 1-z^2. The last
is f_(1+t). All comparisons below are made after clearing denominators.
The real-variable passage from the bounds to a power law is in the text. -/

structure Radius where
  num : Nat
  den : Nat

def Inside (x : Radius) : Prop := 0 < x.num ∧ x.num < x.den

def step (x : Radius) : Radius :=
  ⟨x.den^2 - x.num^2, x.den^2⟩

def orbit (x : Radius) : Nat → Radius
  | 0 => x
  | j + 1 => step (orbit x j)

theorem orbit_inside (x : Radius) (hx : Inside x) (j : Nat) :
    Inside (orbit x j) := by
  induction j with
  | zero => exact hx
  | succ j ih =>
    let y := orbit x j
    have hn : 0 < y.num := ih.1
    have hd : y.num < y.den := ih.2
    have hp := Nat.lt_trans hn hd
    have hsq : y.num^2 < y.den^2 := by
      rw [Nat.pow_two, Nat.pow_two]
      exact Nat.mul_lt_mul_of_lt_of_le hd (Nat.le_of_lt hd) hp
    exact ⟨Nat.sub_pos_of_lt hsq, Nat.sub_lt (Nat.pow_pos hp) (Nat.pow_pos hn)⟩

/-- For a = numerator squared and d = denominator squared,
    d² - (d-a)² = da + (d-a)a lies between da and 2da. -/
private theorem pair_bounds (x : Radius) (hx : Inside x) :
    x.den^2 * x.num^2 ≤ (step (step x)).num ∧
    (step (step x)).num ≤ 2 * (x.den^2 * x.num^2) := by
  let a := x.num^2
  let d := x.den^2
  have h : a ≤ d := Nat.pow_le_pow_left (Nat.le_of_lt hx.2) 2
  have split := Nat.sub_add_cancel h
  have eq : (d-a)*(d-a) + (d-a)*a + d*a = d*d := by
    rw [← Nat.mul_add, split, Nat.mul_comm (d-a) d, ← Nat.mul_add, split]
  have le := Nat.mul_le_mul_right a (Nat.sub_le d a)
  change d*a ≤ d^2 - (d-a)^2 ∧ d^2 - (d-a)^2 ≤ 2 * (d*a)
  rw [Nat.pow_two, Nat.pow_two, ← eq, Nat.add_assoc, Nat.add_sub_cancel_left, Nat.two_mul]
  exact ⟨Nat.le_add_left _ _, Nat.add_le_add_right le _⟩

def PowerBounds (x y : Radius) (m : Nat) : Prop :=
  y.den * x.num^m ≤ y.num * x.den^m ∧
  y.num * x.den^m ≤ 2^(m-1) * (y.den * x.num^m)

private theorem double_order (x y : Radius) (hy : Inside y) (m : Nat) (hm : 0 < m)
    (bounds : PowerBounds x y m) : PowerBounds x (step (step y)) (m * 2) := by
  have scale : 2^(m*2-1) = 2 * (2^(m-1))^2 := by
    cases m with
    | zero => exact False.elim (Nat.lt_irrefl 0 hm)
    | succ n =>
      rw [Nat.succ_mul]
      change 2^(n*2+1) = 2 * (2^n)^2
      rw [Nat.pow_succ, Nat.pow_mul, Nat.mul_comm]
  have h := pair_bounds y hy
  have lhs : (step (step y)).den * x.num^(m*2) = y.den^2 * (y.den * x.num^m)^2 := by
    change (y.den^2)^2 * x.num^(m*2) = _
    rw [Nat.pow_mul, Nat.mul_pow, Nat.pow_two (y.den^2)]
    exact Nat.mul_assoc _ _ _
  have rhs : y.den^2 * y.num^2 * x.den^(m*2) = y.den^2 * (y.num * x.den^m)^2 := by
    rw [Nat.pow_mul, Nat.mul_pow, Nat.mul_assoc]
  unfold PowerBounds
  constructor
  · rw [lhs]
    apply Nat.le_trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left bounds.1 2))
    rw [← rhs]
    exact Nat.mul_le_mul_right _ h.1
  · rw [scale, lhs]
    apply Nat.le_trans (Nat.mul_le_mul_right _ h.2)
    rw [Nat.mul_assoc 2, rhs]
    apply Nat.le_trans (Nat.mul_le_mul_left 2
      (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left bounds.2 2)))
    rw [Nat.mul_pow, Nat.mul_left_comm (y.den^2) ((2^(m-1))^2), Nat.mul_assoc 2]
    exact Nat.le_refl _

/-- After k pairs of unperturbed maps, x^(2^k) ≤ F^k(x) ≤
    2^(2^k - 1) x^(2^k), uniformly for all rational magnitudes in (0,1). -/
theorem iterated_power_bounds (x : Radius) (hx : Inside x) (k : Nat) :
    PowerBounds x (orbit x (2*k)) (2^k) := by
  induction k with
  | zero =>
    change PowerBounds x x 1
    simp only [PowerBounds, Nat.pow_one, Nat.sub_self, Nat.pow_zero, Nat.one_mul]
    rw [Nat.mul_comm x.den x.num]
    exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | succ k ih =>
    rw [Nat.mul_succ, Nat.pow_succ]
    exact double_order x _ (orbit_inside x hx (2*k)) _ (Nat.two_pow_pos k) ih

/-- Positive intermediate symbols followed by a strictly negative last symbol. -/
def Opens (x : Radius) (k p q : Nat) : Prop :=
  0 < q ∧
  (∀ j, 0 < j → j < 2*(k+1) → 0 < (orbit x j).num) ∧
  q * (orbit x (2*k+1)).den^2 < (p+q) * (orbit x (2*k+1)).num^2

theorem opens_iff (x : Radius) (hx : Inside x) (k p q : Nat) (hq : 0 < q) :
    Opens x k p q ↔
    (p+q) * (orbit x (2*(k+1))).num < p * (orbit x (2*(k+1))).den := by
  let y := orbit x (2*k+1)
  have hy := orbit_inside x hx (2*k+1)
  have sub : y.num^2 ≤ y.den^2 := Nat.pow_le_pow_left (Nat.le_of_lt hy.2) 2
  have eq : (p+q) * (y.den^2 - y.num^2) + (p+q) * y.num^2 =
      p * y.den^2 + q * y.den^2 := by
    rw [← Nat.mul_add, Nat.sub_add_cancel sub, Nat.add_mul]
  have iff : q * y.den^2 < (p+q) * y.num^2 ↔
      (p+q) * (y.den^2 - y.num^2) < p * y.den^2 := by
    constructor
    · intro h
      apply (Nat.add_lt_add_iff_right (k := (p+q) * y.num^2)).mp
      rw [eq]
      exact Nat.add_lt_add_left h _
    · intro h
      apply (Nat.add_lt_add_iff_left (k := p * y.den^2)).mp
      rw [← eq]
      exact Nat.add_lt_add_right h _
  rw [Nat.mul_succ]
  exact ⟨fun h => iff.mp h.2.2, fun h =>
    ⟨hq, fun j _ _ => (orbit_inside x hx j).1, iff.mpr h⟩⟩

private theorem cancel_factor {a b c : Nat} (h : c * a < c * b) : a < b :=
  Nat.lt_of_not_ge fun hn => Nat.not_le_of_gt h (Nat.mul_le_mul_left c hn)

/-- A sufficient and a necessary inequality for the whole positive-prefix
    word. Here m = 2^(k+1), so the fourth-power threshold occurs at k = 1. -/
theorem opening_sandwich (x : Radius) (hx : Inside x) (k p q : Nat) (hq : 0 < q) :
    let m := 2^(k+1)
    ((p+q) * (2^(m-1) * x.num^m) < p * x.den^m → Opens x k p q) ∧
    (Opens x k p q → (p+q) * x.num^m < p * x.den^m) := by
  let y := orbit x (2*(k+1))
  let m := 2^(k+1)
  have hy : Inside y := orbit_inside x hx _
  have pos := Nat.lt_trans hx.1 hx.2
  have ypos := Nat.lt_trans hy.1 hy.2
  have bounds : PowerBounds x y m := iterated_power_bounds x hx (k+1)
  constructor
  · intro h
    apply (opens_iff x hx k p q hq).mpr
    change (p+q)*y.num < p*y.den
    apply cancel_factor (c := x.den^m)
    rw [Nat.mul_left_comm, Nat.mul_comm (x.den^m) y.num]
    apply Nat.lt_of_le_of_lt (Nat.mul_le_mul_left _ bounds.2)
    have scaled := Nat.mul_lt_mul_of_pos_left h ypos
    rw [Nat.mul_left_comm y.den (p+q), Nat.mul_left_comm y.den (2^(m-1)),
        Nat.mul_left_comm y.den p, Nat.mul_comm y.den (x.den^m)] at scaled
    rw [Nat.mul_left_comm (x.den^m) p]
    exact scaled
  · intro h
    have opened : (p+q)*y.num < p*y.den := (opens_iff x hx k p q hq).mp h
    apply cancel_factor (c := y.den)
    rw [Nat.mul_left_comm y.den (p+q)]
    apply Nat.lt_of_le_of_lt (Nat.mul_le_mul_left _ bounds.1)
    have scaled := Nat.mul_lt_mul_of_pos_left opened (Nat.pow_pos (n := m) pos)
    rw [Nat.mul_left_comm (x.den^m) (p+q), Nat.mul_comm (x.den^m) y.num,
        Nat.mul_left_comm (x.den^m) p, Nat.mul_comm (x.den^m) y.den] at scaled
    rw [Nat.mul_left_comm y.den p]
    exact scaled

/-- The word is forbidden at t = 0 and is realized for every positive
    rational t. One explicit starting radius works for all word lengths. -/
theorem exists_open_iff (k p q : Nat) (hq : 0 < q) :
    (∃ x : Radius, Inside x ∧ Opens x k p q) ↔ 0 < p := by
  constructor
  · rintro ⟨x, hx, h⟩
    have upper := (opening_sandwich x hx k p q hq).2 h
    cases p with
    | zero =>
      rw [Nat.zero_mul] at upper
      exact False.elim (Nat.not_lt_zero _ upper)
    | succ p => exact Nat.succ_pos _
  · intro hp
    have ht := Nat.lt_of_lt_of_le hp (Nat.le_add_right p q)
    let x : Radius := ⟨1, (p+q)*2⟩
    have hx : Inside x :=
      ⟨Nat.succ_pos 0, Nat.lt_of_lt_of_le (by decide : 1 < 2) (Nat.le_mul_of_pos_left 2 ht)⟩
    refine ⟨x, hx, (opening_sandwich x hx k p q hq).1 ?_⟩
    let m := 2^(k+1)
    have hm : 0 < m := Nat.two_pow_pos _
    have mono : p+q ≤ (p+q)^m := by
      have h := Nat.pow_le_pow_right ht (show 1 ≤ m from hm)
      rw [Nat.pow_one] at h
      exact h
    have growth : 2^(m-1) < 2^m :=
      Nat.pow_lt_pow_of_lt (by decide : 1 < 2) (Nat.sub_lt hm (Nat.succ_pos 0))
    change (p+q) * (2^(m-1) * 1^m) < p * ((p+q)*2)^m
    rw [Nat.one_pow, Nat.mul_one, Nat.mul_pow]
    exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left growth ht)
      (Nat.le_trans (Nat.mul_le_mul_right _ mono) (Nat.le_mul_of_pos_left _ hp))

#print axioms orbit_inside
#print axioms iterated_power_bounds
#print axioms opens_iff
#print axioms opening_sandwich
#print axioms exists_open_iff

section Readout

variable {I A : Type} (Old : (I → A) → Prop) (target : I → A)

/-- A readout distinguishes the target from each old word at a selected position. -/
def Separates (S : I → Prop) : Prop :=
  ∀ w, Old w → ∃ i, S i ∧ w i ≠ target i

/-- An old word has exactly one mismatch, at position i. -/
def Mandatory (i : I) : Prop :=
  ∃ w, Old w ∧ w i ≠ target i ∧ ∀ j, w j ≠ target j → j = i

/-- Necessity holds even if the mandatory positions alone do not separate. -/
theorem mandatory_required (S : I → Prop) (h : Separates Old target S) :
    ∀ i, Mandatory Old target i → S i := by
  rintro i ⟨w, old, _, only⟩
  obtain ⟨j, selected, mismatch⟩ := h w old
  exact (only j mismatch) ▸ selected

/-- If the mandatory positions suffice, they are the unique least readout. -/
theorem separates_iff_contains_mandatory
    (enough : Separates Old target (Mandatory Old target)) (S : I → Prop) :
    Separates Old target S ↔ ∀ i, Mandatory Old target i → S i := by
  refine ⟨mandatory_required Old target S, ?_⟩
  intro contains w old
  obtain ⟨i, required, mismatch⟩ := enough w old
  exact ⟨i, contains i required, mismatch⟩

#print axioms mandatory_required
#print axioms separates_iff_contains_mandatory

end Readout

end PrimeSieve.WordOpening
