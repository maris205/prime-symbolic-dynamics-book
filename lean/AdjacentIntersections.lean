import Init

/-!
Finite comparisons for adjacent position blocks at a common angular parent.
Rows 0,1 form the first family and rows 2,3 the second. True represents +1.
All data are integers, including rational data in a common unit.

The comparison fixes the four rows before the new sign is exposed. A
shared sum has two equally weighted terms, an independent sum has four.
The next-level terms below are the two diagonal costs. Any further sharing
of their signs contributes a new cross term at that level.
-/

namespace PrimeSieve.AdjacentIntersections

def sign (b : Bool) : Int := if b then 1 else -1
def second (rho x : Bool) : Bool := if rho then x else !x
def sq (n : Int) : Int := n*n

theorem relative_sign (rho x : Bool) :
    sign (second rho x) = sign rho * sign x := by
  cases rho <;> cases x <;> rfl

structure Weights where
  w02 : Int
  w03 : Int
  w12 : Int
  w13 : Int

def parallel (w : Weights) := w.w02 + w.w13
def crossed (w : Weights) := w.w03 + w.w12
def delta (w : Weights) := parallel w - crossed w

/-- x and y indicate whether the first row of each family goes left. -/
def left (w : Weights) (x y : Bool) :=
  if x then (if y then w.w02 else w.w03)
  else (if y then w.w12 else w.w13)

def right (w : Weights) (x y : Bool) := left w (!x) (!y)

theorem routing (w : Weights) (rho x : Bool) :
    left w x (second rho x) + right w x (second rho x) =
      if rho then parallel w else crossed w := by
  cases rho <;> cases x <;>
    simp [left, right, second, parallel, crossed, Int.add_comm]

def shared (rho : Bool) (f : Bool → Bool → Int) : Int :=
  f true (second rho true) + f false (second rho false)

def independent (f : Bool → Bool → Int) : Int :=
  f true true + f true false + f false true + f false false

/-- Four times the change in the conditional expectation. -/
def change (rho : Bool) (f : Bool → Bool → Int) :=
  2 * shared rho f - independent f

theorem change_add (rho : Bool) (f g : Bool → Bool → Int) :
    change rho (fun x y => f x y + g x y) = change rho f + change rho g := by
  simp only [change, shared, independent]
  omega

theorem next_pairs (w : Weights) (rho : Bool) :
    shared rho (left w) = (if rho then parallel w else crossed w) ∧
    shared rho (right w) = shared rho (left w) ∧
    independent (left w) = parallel w + crossed w ∧
    independent (right w) = independent (left w) := by
  cases rho <;>
    simp [shared, independent, left, right, second, parallel, crossed] <;> omega

theorem next_change (w : Weights) (rho : Bool) :
    change rho (left w) = sign rho * delta w ∧
    change rho (right w) = sign rho * delta w := by
  have h := next_pairs w rho
  unfold change delta
  cases rho <;> simp [sign, Int.neg_mul] at * <;> omega

def distances (a b c d : Int) : Weights :=
  ⟨sq (a-c), sq (a-d), sq (b-c), sq (b-d)⟩

theorem polarization (a b c d : Int) :
    delta (distances a b c d) = -2*((a-b)*(c-d)) := by
  simp only [delta, parallel, crossed, distances, sq, Int.sub_mul, Int.mul_sub]
  rw [Int.mul_comm c a, Int.mul_comm c b, Int.mul_comm d a, Int.mul_comm d b]
  omega

def increment (a b c d : Int) (x y : Bool) :=
  sign x * (a-b) + sign y * (c-d)

def current (a b c d : Int) (x y : Bool) := sq (increment a b c d x y)

theorem fair_increment (a b c d : Int) (rho : Bool) :
    shared rho (increment a b c d) = 0 ∧ independent (increment a b c d) = 0 := by
  cases rho <;> simp [shared, independent, increment, second, sign, Int.neg_mul] <;> omega

private theorem square_sums (u v : Int) :
    sq (u+v) = sq u + sq v + 2*(u*v) ∧
    sq (u-v) = sq u + sq v - 2*(u*v) := by
  unfold sq
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub,
      Int.mul_comm v u]
  omega

theorem current_moments (a b c d : Int) (rho : Bool) :
    shared rho (current a b c d) =
      2 * sq ((a-b) + sign rho * (c-d)) ∧
    independent (current a b c d) = 4 * (sq (a-b) + sq (c-d)) := by
  have neg (u : Int) : sq (-u) = sq u := Int.neg_mul_neg _ _
  have hs := square_sums (a-b) (c-d)
  have hm : -(a-b)+(c-d) = -((a-b)-(c-d)) := by omega
  have hp : -(a-b)+ -(c-d) = -((a-b)+(c-d)) := by omega
  have hd : (a-b)+ -(c-d) = (a-b)-(c-d) := by omega
  cases rho <;>
    simp only [shared, independent, current, increment, second, sign, Bool.not_false,
      Bool.not_true, Bool.false_eq_true, if_false, if_true, Int.neg_mul, Int.one_mul,
      hm, hp, hd, neg] <;> omega

theorem current_change (a b c d : Int) (rho : Bool) :
    change rho (current a b c d) = -4 * (sign rho * delta (distances a b c d)) := by
  have h := current_moments a b c d rho
  have hs := square_sums (a-b) (c-d)
  unfold change
  rw [h.1, h.2, polarization]
  have hd : (a-b)+ -(c-d) = (a-b)-(c-d) := by omega
  cases rho <;> simp [sign, Int.neg_mul, hd] <;> omega

/-- One shared sign changes both the immediate square and the next
    diagonal costs. The two child tables may differ. -/
theorem two_layer_change (a b c d : Int) (l r : Weights) (rho : Bool) :
    change rho (fun x y => current a b c d x y + left l x y + right r x y) =
      sign rho * (-4 * delta (distances a b c d) + delta l + delta r) := by
  rw [change_add, change_add, current_change, (next_change l rho).1,
      (next_change r rho).2]
  cases rho <;> simp [sign, Int.neg_mul] <;> omega

/-- For a common distance table at the two children, let the next cost
    be scaled by r/q. In units of 8q per family, the current change
    contributes -4q times the signed contrast. The children add 2r times
    the same contrast. This is an algebraic identity with denominators
    cleared and requires no analytic assumption on the weights. -/
theorem combined_factor (w : Weights) (rho : Bool) (q r : Int) :
    q * (-4 * (sign rho * delta w)) +
      r * (change rho (left w) + change rho (right w)) =
        2 * ((r - 2*q) * (sign rho * delta w)) := by
  rw [(next_change w rho).1, (next_change w rho).2, Int.mul_add, Int.sub_mul,
      ← Int.mul_assoc q, Int.mul_comm q (-4), Int.mul_assoc (-4), Int.mul_assoc 2 q]
  omega

/-- If r/q is positive and at most one, the sign of the current
    benefit persists after accounting for the next diagonal term. -/
theorem strict_gain (w : Weights) (rho : Bool) {q r : Int}
    (hr : 0 < r) (hq : r ≤ q) :
    q * (-4 * (sign rho * delta w)) +
      r * (change rho (left w) + change rho (right w)) < 0 ↔
      0 < sign rho * delta w := by
  rw [combined_factor]
  have h : 0 < 2*q-r := by omega
  rw [show r - 2*q = -(2*q-r) by omega, Int.neg_mul]
  constructor
  · intro hneg
    by_cases hs : 0 < sign rho * delta w
    · exact hs
    · have hm := Int.mul_nonneg (Int.le_of_lt h)
        (show 0 ≤ -(sign rho * delta w) by omega)
      rw [Int.mul_neg] at hm
      omega
  · intro hs
    have hp := Int.mul_pos h hs
    omega

/-- Consecutive gaps between ordered rows are x, y and z. -/
def gapWeights (f : Nat → Int) (x y z : Nat) : Weights :=
  ⟨f (y+x), f (y+z+x), f y, f (y+z)⟩

theorem concave_delta (f : Nat → Int)
    (hf : ∀ i j : Nat, i < j → f (j+1) - f j < f (i+1) - f i)
    (x y z : Nat) :
    0 < delta (gapWeights f (x+1) y (z+1)) := by
  simp only [delta, parallel, crossed, gapWeights]
  induction x with
  | zero =>
    have h := hf y (y+(z+1)) (by omega)
    rw [Nat.zero_add]
    omega
  | succ x ih =>
    have h := hf (y+(x+1)) (y+(z+1)+(x+1)) (by omega)
    rw [← Nat.add_assoc y, ← Nat.add_assoc (y+(z+1))]
    omega

theorem convex_delta (f : Nat → Int)
    (hf : ∀ i j : Nat, i < j → f (i+1) - f i < f (j+1) - f j)
    (x y z : Nat) :
    delta (gapWeights f (x+1) y (z+1)) < 0 := by
  have h := concave_delta (fun n => -f n)
    (by
      intro i j hlt
      have h := hf i j hlt
      dsimp only
      omega) x y z
  simp only [delta, parallel, crossed, gapWeights] at h ⊢
  omega

#print axioms relative_sign
#print axioms routing
#print axioms change_add
#print axioms next_pairs
#print axioms next_change
#print axioms polarization
#print axioms fair_increment
#print axioms current_moments
#print axioms current_change
#print axioms two_layer_change
#print axioms combined_factor
#print axioms strict_gain
#print axioms concave_delta
#print axioms convex_delta

end PrimeSieve.AdjacentIntersections
