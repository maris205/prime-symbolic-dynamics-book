import Init

namespace PrimeSieve.RefillAutocorrelation

/-- The finite dot product truncates at the shorter of the input lists. -/
def pairing : List Nat → List Nat → Nat
  | a :: as, b :: bs => a * b + pairing as bs
  | _, _ => 0

private theorem pairing_even (xs ys : List Nat)
    (even : ∀ x ∈ xs, x % 2 = 0) : pairing xs ys % 2 = 0 := by
  induction xs generalizing ys with
  | nil => rfl
  | cons x rest ih =>
    cases ys with
    | nil => rfl
    | cons y tail =>
      have head : x % 2 = 0 := even x (by simp)
      have restEven : ∀ a ∈ rest, a % 2 = 0 := fun a ha => even a (by simp [ha])
      simp only [pairing]
      rw [Nat.add_mod, Nat.mul_mod, head, ih tail restEven]
      simp

/-- At a positive lag the shifted coefficient list is even, and the
    unshifted list has just one odd coefficient, at index zero.
    The parity of the linear correction is therefore just the correction
    bit at the lag, irrespective of the other corrections. -/
theorem correction_bit (head bit : Nat) (tail shifted correction rest : List Nat)
    (odd : head % 2 = 1)
    (tailEven : ∀ a ∈ tail, a % 2 = 0)
    (shiftedEven : ∀ a ∈ shifted, a % 2 = 0) :
    (pairing shifted correction + pairing (head :: tail) (bit :: rest)) % 2 =
      bit % 2 := by
  have first := pairing_even shifted correction shiftedEven
  have lower := pairing_even tail rest tailEven
  rw [Nat.add_mod, first, Nat.zero_add, Nat.mod_mod]
  simp only [pairing]
  rw [Nat.add_mod, Nat.mul_mod, odd, lower]
  simp

#print axioms correction_bit

end PrimeSieve.RefillAutocorrelation
