import Init

/-! Finite bounds and a shared-hole example for the contrast N₆ − 2 N₂. -/
namespace PrimeSieve.PairContrast

/-- Two differences of class counts, when every class count is b or b+1. -/
theorem four_class_bound (b a₁ a₂ c₁ c₂ : Int)
    (ha₁ : b ≤ a₁ ∧ a₁ ≤ b + 1) (ha₂ : b ≤ a₂ ∧ a₂ ≤ b + 1)
    (hc₁ : b ≤ c₁ ∧ c₁ ≤ b + 1) (hc₂ : b ≤ c₂ ∧ c₂ ≤ b + 1) :
    -2 ≤ a₁ + a₂ - c₁ - c₂ ∧ a₁ + a₂ - c₁ - c₂ ≤ 2 := by
  omega

/-- If one positive and one negative class coincide, their shared count cancels. -/
theorem shared_class_bound (b shared a c : Int)
    (ha : b ≤ a ∧ a ≤ b + 1) (hc : b ≤ c ∧ c ≤ b + 1) :
    -1 ≤ shared + a - shared - c ∧ shared + a - shared - c ≤ 1 := by
  omega

/-- Keep the old 2,3-sieve fixed and delete a single specified residue mod 5. -/
def survives (hole n : Nat) : Bool :=
  (n % 2 != 0) && (n % 3 != 0) && (n % 5 != hole)

/-- Both endpoints must survive, with the same new hole and n in [0,6). -/
def pairCount (hole h : Nat) : Nat :=
  ((List.range 6).filter fun n => survives hole n && survives hole (n + h)).length

def contrast (hole : Nat) : Int :=
  (pairCount hole 6 : Int) - 2 * (pairCount hole 2 : Int)

theorem five_shared_holes :
    (List.range 5).map contrast = [1, -2, 1, 0, 0] := by
  decide

/-- Count by the starting position, including pairs that cross the window end. -/
def halfWheelPairs (modulus start h : Nat) : Nat :=
  ((List.range (modulus / 2)).filter fun i =>
    Nat.gcd (start + i) modulus == 1 &&
    Nat.gcd (start + i + h) modulus == 1).length

/-- For each half, return the counts at gaps 2 and 6, in that order. -/
def halfWheelCounts (modulus : Nat) : List (Nat × Nat) :=
  [0, modulus / 2].map fun start =>
    (halfWheelPairs modulus start 2, halfWheelPairs modulus start 6)

theorem half_wheel_examples :
    halfWheelCounts 30 = [(1, 4), (2, 2)] ∧
    halfWheelCounts 210 = [(7, 16), (8, 14)] := by
  decide

#print axioms four_class_bound
#print axioms shared_class_bound
#print axioms five_shared_holes
#print axioms half_wheel_examples

end PrimeSieve.PairContrast

