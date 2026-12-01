import Init

/-! Sliding a half-open window of candidate starting positions. -/
namespace PrimeSieve.ShiftedHalfWheel

/-- Sum on the natural-number interval [start, start + length). -/
def windowSum (f : Nat → Int) (start : Nat) : Nat → Int
  | 0 => 0
  | length + 1 => windowSum f start length + f (start + length)

private theorem split_window (f : Nat → Int) (x a b : Nat) :
    windowSum f x (a + b) = windowSum f x a + windowSum f (x + a) b := by
  induction b with
  | zero => simp [windowSum]
  | succ b ih =>
    change windowSum f x (a + b) + f (x + (a + b)) =
      windowSum f x a + (windowSum f (x + a) b + f ((x + a) + b))
    rw [ih, Int.add_assoc, Nat.add_assoc]

/-- Sliding by any distance gives the entering boundary minus the exiting one,
including when the original and shifted windows are disjoint. -/
theorem sliding_sum (f : Nat → Int) (x H a : Nat) :
    windowSum f (x + a) H - windowSum f x H =
      windowSum f (x + H) a - windowSum f x a := by
  have left := split_window f x a H
  have right := split_window f x H a
  rw [Nat.add_comm H a] at right
  omega

/-- The same boundary change, with the entering and exiting terms paired at
each individual shift. -/
theorem sliding_steps (f : Nat → Int) (x H a : Nat) :
    windowSum f (x + a) H - windowSum f x H =
      windowSum (fun n => f (n + H) - f n) x a := by
  rw [sliding_sum]
  induction a with
  | zero => simp [windowSum]
  | succ a ih =>
    simp only [windowSum]
    have endpoint : x + H + a = x + a + H := by omega
    rw [endpoint]
    omega

def IsTwoPower (n : Nat) : Prop := ∃ a : Nat, n = 2 ^ a

private theorem two_power_classes (a : Nat) :
    2 ^ a = 1 ∨ 2 ^ a = 2 ∨ 4 ∣ 2 ^ a := by
  cases a with
  | zero => simp
  | succ a =>
    cases a with
    | zero => decide
    | succ a =>
      right; right
      refine ⟨2 ^ a, ?_⟩
      simp only [Nat.pow_succ]
      omega

/-- At either lag, the only pair consisting entirely of positive powers
of two (including 2^0) starts at 2. -/
theorem two_power_pairs (n h : Nat) (gap : h = 2 ∨ h = 6) :
    (IsTwoPower n ∧ IsTwoPower (n + h)) ↔ n = 2 := by
  constructor
  · rintro ⟨⟨a, ha⟩, ⟨b, hb⟩⟩
    have positive : 0 < 2 ^ a := Nat.pow_pos (by decide)
    have left := two_power_classes a
    have right := two_power_classes b
    omega
  · rintro rfl
    constructor
    · exact ⟨1, rfl⟩
    · rcases gap with rfl | rfl
      · exact ⟨2, rfl⟩
      · exact ⟨3, rfl⟩

/-- A starting position contributes at lag h only if both endpoints are units. -/
def point (M n h : Nat) : Int :=
  if Nat.gcd n M == 1 && Nat.gcd (n + h) M == 1 then 1 else 0

def score (M n : Nat) : Int := point M n 6 - 2 * point M n 2

def halfContrast (M a : Nat) : Int := windowSum (score M) a (M / 2)

/-- An exact executable count using the same two boundary strips at every shift. -/
def fromBoundary (M a : Nat) : Int :=
  halfContrast M 0 +
    windowSum (fun n => score M (n + M / 2) - score M n) 0 a

theorem fromBoundary_eq (M a : Nat) : fromBoundary M a = halfContrast M a := by
  have hs := sliding_steps (score M) 0 (M / 2) a
  simp only [Nat.zero_add] at hs
  unfold fromBoundary halfContrast
  omega

set_option maxRecDepth 8192 in
/-- Shifts 0 through 12 for the wheel on 2,3,5,7; shifts count starting
positions and allow the right endpoint of a pair to cross the window edge. -/
theorem wheel210_plateau :
    (List.range 13).map (halfContrast 210) =
      [2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2] := by
  have same : fromBoundary 210 = halfContrast 210 := funext (fromBoundary_eq 210)
  rw [← same]
  decide

set_option maxRecDepth 16384 in
/-- For 2310 the plateau through shift 13 ends with a downward step. -/
theorem wheel2310_plateau :
    (List.range 15).map (halfContrast 2310) =
      [2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0] := by
  have base : halfContrast 2310 0 = 2 := by decide
  have values : halfContrast 2310 = fun a =>
      2 + windowSum (fun n => score 2310 (n + 2310 / 2) - score 2310 n) 0 a := by
    funext a
    rw [← fromBoundary_eq, fromBoundary, base]
  rw [values]
  decide

/-- A reading records the lag-2 and lag-6 hits at the same starting position.
The odd-position boundary increment is twice the first bit minus the second. -/
def oddStep (reading : Bool × Bool) : Int :=
  (if reading.1 then 2 else 0) - (if reading.2 then 1 else 0)

/-- Decode the two hit bits at a single starting position. -/
def decodeStep (j : Int) : Bool × Bool :=
  (j == 1 || j == 2, j == -1 || j == 1)

theorem decode_oddStep (reading : Bool × Bool) :
    decodeStep (oddStep reading) = reading := by
  obtain ⟨b₂, b₆⟩ := reading
  cases b₂ <;> cases b₆ <;> decide

/-- Number of readings giving increment j. -/
def bin (j : Int) (readings : List (Bool × Bool)) : Nat :=
  (readings.filter fun reading => oddStep reading == j).length

/-- The counts at the two gaps and their joint count can all be recovered
from the histogram of increments. No independence assumption is involved. -/
theorem recover_counts (readings : List (Bool × Bool)) :
    (readings.filter Prod.fst).length = bin 1 readings + bin 2 readings ∧
    (readings.filter Prod.snd).length = bin (-1) readings + bin 1 readings ∧
    (readings.filter fun b => b.1 && b.2).length = bin 1 readings := by
  induction readings with
  | nil => decide
  | cons head tail ih =>
    obtain ⟨h₂, h₆, hBoth⟩ := ih
    obtain ⟨b₂, b₆⟩ := head
    cases b₂ <;> cases b₆ <;>
      simp [bin, oddStep, List.filter_cons] at * <;> omega

#print axioms sliding_sum
#print axioms sliding_steps
#print axioms two_power_pairs
#print axioms fromBoundary_eq
#print axioms wheel210_plateau
#print axioms wheel2310_plateau
#print axioms decode_oddStep
#print axioms recover_counts

end PrimeSieve.ShiftedHalfWheel

