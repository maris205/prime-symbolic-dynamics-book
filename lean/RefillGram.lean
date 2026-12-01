import Init

namespace PrimeSieve.RefillGram

/-- Sum a block of coefficients starting at j. In the application the
    coefficients are squared group lengths and vanish past the last group. -/
def block (weight : Nat → Nat) (j : Nat) : Nat → Nat
  | 0 => 0
  | len + 1 => weight j + block weight (j + 1) len

private theorem block_extend (weight : Nat → Nat) (j len : Nat) :
    block weight j (len + 1) = block weight j len + weight (j + len) := by
  induction len generalizing j with
  | zero => simp [block]
  | succ len ih =>
    change weight j + block weight (j + 1) (len + 1) =
      (weight j + block weight (j + 1) len) + weight (j + (len + 1))
    rw [ih (j + 1)]
    have sameIndex : j + 1 + len = j + (len + 1) := by omega
    rw [sameIndex]
    omega

/-- Consecutive rank-axis diagonal entries are overlapping blocks of
    coefficient squares. Their difference recovers the first coefficient
    given the coefficient at the far edge of the second block. -/
theorem recover (weight : Nat → Nat) (j d : Nat) (positive : 0 < d) :
    block weight j d + weight (j + d) - block weight (j + 1) d = weight j := by
  cases d with
  | zero => omega
  | succ len =>
    rw [block, block_extend weight (j + 1) len]
    have sameIndex : j + 1 + len = j + (len + 1) := by omega
    rw [sameIndex]
    omega

#print axioms recover

end PrimeSieve.RefillGram
