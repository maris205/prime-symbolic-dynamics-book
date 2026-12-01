import Init

namespace PrimeSieve.RefreshFrequency

/-- Preserve original positions and order when removing one residue class. -/
def sieve (r a : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => if x % r = a then sieve r a xs else x :: sieve r a xs

/-- Empty, or the singleton containing the earliest position outside a. -/
private def firstAway (r a : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => if x % r = a then firstAway r a xs else [x]

/-- Keep the first tail point and, if present, its earliest different residue. -/
def tailRecord (r : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => x :: firstAway r (x % r) xs

private theorem firstAway_length (r a : Nat) (xs : List Nat) :
    (firstAway r a xs).length ≤ 1 := by
  induction xs with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    by_cases hit : x % r = a <;> simp [firstAway, hit, ih]

theorem tailRecord_length (r : Nat) (xs : List Nat) :
    (tailRecord r xs).length ≤ 2 := by
  cases xs with
  | nil => exact Nat.zero_le _
  | cons x xs => exact Nat.succ_le_succ (firstAway_length r (x % r) xs)

private theorem firstAway_read (r a : Nat) (xs : List Nat) :
    (sieve r a (firstAway r a xs)).take 1 = (sieve r a xs).take 1 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    by_cases hit : x % r = a
    · simpa [sieve, firstAway, hit] using ih
    · simp [sieve, firstAway, hit, List.take]

theorem tailRecord_first (r a : Nat) (xs : List Nat) :
    (sieve r a (tailRecord r xs)).take 1 = (sieve r a xs).take 1 := by
  cases xs with
  | nil => rfl
  | cons x xs =>
    by_cases hit : x % r = a
    · simpa [tailRecord, sieve, hit] using firstAway_read r a xs
    · simp [tailRecord, sieve, hit, List.take]

/-- If the first three intermediate positions have pairwise distinct residues,
the same at-most-two original tail positions suffice for every second hole. -/
theorem distinct_first_three (r x y z : Nat) (xs : List Nat)
    (xy : x % r ≠ y % r) (xz : x % r ≠ z % r) (yz : y % r ≠ z % r) (a : Nat) :
    (sieve r a (x :: y :: z :: tailRecord r xs)).take 3 =
    (sieve r a (x :: y :: z :: xs)).take 3 := by
  by_cases hx : x % r = a <;> by_cases hy : y % r = a <;> by_cases hz : z % r = a
  all_goals first | (exfalso; omega) | simp [sieve, hx, hy, hz, List.take, tailRecord_first]

/-- If even the fourth residue is new, no second tail point is needed. -/
theorem distinct_first_four (r x y z t : Nat) (xs : List Nat)
    (xy : x % r ≠ y % r) (xz : x % r ≠ z % r) (yz : y % r ≠ z % r)
    (xt : x % r ≠ t % r) (yt : y % r ≠ t % r) (zt : z % r ≠ t % r) (a : Nat) :
    (sieve r a [x,y,z,t]).take 3 = (sieve r a (x :: y :: z :: t :: xs)).take 3 := by
  by_cases hx : x % r = a <;> by_cases hy : y % r = a <;>
    by_cases hz : z % r = a <;> by_cases ht : t % r = a
  all_goals first | (exfalso; omega) | simp [sieve, hx, hy, hz, ht, List.take]

#print axioms tailRecord_length
#print axioms distinct_first_three
#print axioms distinct_first_four

end PrimeSieve.RefreshFrequency
