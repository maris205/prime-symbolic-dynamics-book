import Init

namespace PrimeSieve.RefillTwoColumn

/-- A free adjacent pair in the quadratic sum. -/
theorem pair_energy (x y : Int) :
    (x + y) * (x + y) + (x - y) * (x - y) = 2 * (x * x + y * y) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  omega

/-- The two exterior neighbours of the pair enter only through linear terms. -/
theorem pair_lag (x y l r : Int) :
    (x + y) * (x + y) - (x - y) * (x - y) +
      2 * ((l + r) * (x + y)) + 2 * ((l - r) * (x - y)) =
      4 * (x * y + l * x + r * y) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  rw [Int.mul_comm y x]
  omega

/-- For four free coordinates, the first-lag equation factors once the sum
    of the odd-indexed coordinates is fixed. -/
theorem four_group_product (n x₁ x₂ x₃ x₄ : Int) :
    (n * x₁ + x₁ * x₂ + x₂ * x₃ + x₃ * x₄) -
      (x₁ + x₃) * (x₂ + x₄) = x₁ * (n - x₄) := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub]
  rw [Int.mul_comm x₂ x₃, Int.mul_comm n x₁]
  omega

#print axioms pair_energy
#print axioms pair_lag
#print axioms four_group_product

end PrimeSieve.RefillTwoColumn
