import Init

namespace PrimeSieve.RefillWeightedReadout

/-- Store the first group in the least significant digit. -/
def pack (base : Nat) : List Nat → Nat
  | [] => 0
  | digit :: rest => digit + base * pack base rest

/-- A finite sequence of bounded group lengths can be decoded by division
    and remainder after the positive square root is taken. -/
theorem peel (base digit : Nat) (rest : List Nat)
    (positive : 0 < base) (fits : digit < base) :
    pack base (digit :: rest) % base = digit ∧
      pack base (digit :: rest) / base = pack base rest := by
  simp only [pack]
  constructor
  · rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt fits]
  · rw [Nat.add_mul_div_left _ _ positive]
    simp [Nat.div_eq_of_lt fits]

/-- An isolated adjacent swap with matching boundary groups preserves
    the first-lag contribution of that block. -/
theorem swap_first_lag (anchor x y : Nat) :
    anchor * x + x * y + y * anchor = anchor * y + y * x + x * anchor := by
  rw [Nat.mul_comm x y, Nat.mul_comm y anchor, Nat.mul_comm x anchor]
  omega

#print axioms peel
#print axioms swap_first_lag

end PrimeSieve.RefillWeightedReadout
