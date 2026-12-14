import Init

/-!
Finite phase strings. False encodes +1, true encodes -1.
In a list of transitions, true denotes a reversal of orientation.
The same algebra applies to consecutive sieve levels and to a relative
phase sampled along a spatial window. No probability law is assumed.
-/
namespace PrimeSieve.PhaseSemigroup

def sign (s : Bool) : Int := if s then -1 else 1

theorem sign_xor (s t : Bool) : sign (s.xor t) = sign s * sign t := by
  cases s <;> cases t <;> rfl

private theorem cancel (s t : Bool) : s.xor (s.xor t) = t := by
  cases s <;> cases t <;> rfl

/-- The states *after* each transition. The initial state is supplied separately. -/
def states (s : Bool) : List Bool → List Bool
  | [] => []
  | r :: rs => s.xor r :: states (s.xor r) rs

/-- The first relative sign compares the first listed state to the entrance. -/
def steps (s : Bool) : List Bool → List Bool
  | [] => []
  | t :: ts => s.xor t :: steps t ts

theorem states_length (s : Bool) (rs : List Bool) :
    (states s rs).length = rs.length := by
  induction rs generalizing s with
  | nil => rfl
  | cons r rs ih => rw [states, List.length_cons, ih, List.length_cons]

theorem steps_states (s : Bool) (rs : List Bool) : steps s (states s rs) = rs := by
  induction rs generalizing s with
  | nil => rfl
  | cons r rs ih => rw [states, steps, cancel, ih]

theorem states_steps (s : Bool) (ts : List Bool) : states s (steps s ts) = ts := by
  induction ts generalizing s with
  | nil => rfl
  | cons t ts ih => rw [steps, states, cancel, ih]

theorem recover_iff (s : Bool) (ts rs : List Bool) :
    steps s ts = rs ↔ ts = states s rs := by
  constructor
  · intro h
    rw [← h, states_steps]
  · intro h
    rw [h, steps_states]

/-- With a virtual initial +1, the first output is the first absolute sign.
    Each subsequent output is the product of the two adjacent signs. -/
def adjacent (s : Bool) : List Bool → List Int
  | [] => []
  | t :: ts => sign s * sign t :: adjacent t ts

theorem steps_as_products (s : Bool) (ts : List Bool) :
    (steps s ts).map sign = adjacent s ts := by
  induction ts generalizing s with
  | nil => rfl
  | cons t ts ih => rw [steps, List.map_cons, sign_xor, ih, adjacent]

def advance (s : Bool) : List Bool → Bool
  | [] => s
  | r :: rs => advance (s.xor r) rs

theorem advance_append (s : Bool) (xs ys : List Bool) :
    advance s (xs ++ ys) = advance (advance s xs) ys := by
  induction xs generalizing s with
  | nil => rfl
  | cons r _ ih => exact ih (s.xor r)

theorem states_append (s : Bool) (xs ys : List Bool) :
    states s (xs ++ ys) = states s xs ++ states (advance s xs) ys := by
  induction xs generalizing s with
  | nil => rfl
  | cons r _ ih => exact congrArg (List.cons (s.xor r)) (ih (s.xor r))

def product : List Bool → Int
  | [] => 1
  | t :: ts => sign t * product ts

theorem advance_sign (s : Bool) (xs : List Bool) :
    sign (advance s xs) = sign s * product xs := by
  induction xs generalizing s with
  | nil => exact (Int.mul_one _).symm
  | cons r rs ih => rw [advance, ih, sign_xor, Int.mul_assoc, product]

theorem pair_product (s : Bool) (xs : List Bool) :
    sign s * sign (advance s xs) = product xs := by
  have unit : sign s * sign s = 1 := by cases s <;> rfl
  rw [advance_sign, ← Int.mul_assoc, unit, Int.one_mul]

/-- Each pair consists of deletion flags on two half-open intervals.
    First read from the previous endpoint to x_(2j-1), then to x_(2j).
    Each list may be empty. -/
abbrev Intervals := List (List Bool × List Bool)

def samples (s : Bool) : Intervals → List Bool
  | [] => []
  | (before, inside) :: rest =>
    let a := advance s before
    let b := advance a inside
    a :: b :: samples b rest

/-- Multiply only the deletion signs in the intervals [x_(2j-1), x_(2j)). -/
def alternating : Intervals → Int
  | [] => 1
  | (_, inside) :: rest => product inside * alternating rest

theorem even_product (s : Bool) (blocks : Intervals) :
    product (samples s blocks) = alternating blocks := by
  induction blocks generalizing s with
  | nil => rfl
  | cons block rest ih =>
    cases block with
    | mk before inside =>
      rw [samples, product, product, ← Int.mul_assoc, pair_product, ih, alternating]

/-- For odd order take the first sample as the initial phase.
    The two equally weighted choices sum to zero before normalization. -/
theorem odd_cancel (blocks : Intervals) :
    product (false :: samples false blocks) + product (true :: samples true blocks) = 0 := by
  rw [product, product, even_product, even_product]
  change (1 : Int) * alternating blocks + (-1 : Int) * alternating blocks = 0
  rw [Int.neg_mul, Int.one_mul, Int.add_right_neg]

#print axioms sign_xor
#print axioms states_length
#print axioms steps_states
#print axioms states_steps
#print axioms recover_iff
#print axioms steps_as_products
#print axioms advance_append
#print axioms states_append
#print axioms advance_sign
#print axioms pair_product
#print axioms even_product
#print axioms odd_cancel

end PrimeSieve.PhaseSemigroup
