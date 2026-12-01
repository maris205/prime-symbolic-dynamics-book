import Init

/-! The list entries are indexed by hole residue, in order. Each entry of the
input profile counts the old survivors in that class. -/
namespace PrimeSieve.CountInformation

def total : List Nat → Nat
  | [] => 0
  | x :: xs => x + total xs

/-- All the new survivor counts, one for each possible hole. -/
def labelledResponse (profile : List Nat) : List Nat :=
  profile.map (fun x => total profile - x)

private theorem complement_balance (budget : Nat) (xs : List Nat)
    (bound : total xs ≤ budget) :
    total (xs.map (fun x => budget - x)) + total xs = xs.length * budget := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    simp only [total] at bound
    have tailBound : total xs ≤ budget := by omega
    have tailEq := ih tailBound
    simp only [List.map_cons, List.length_cons, total, Nat.succ_mul]
    omega

/-- Summing over labelled holes counts every old survivor at exactly q-1 holes. -/
theorem total_response (profile : List Nat) :
    total (labelledResponse profile) = (profile.length - 1) * total profile := by
  cases profile with
  | nil => rfl
  | cons x xs =>
    have h := complement_balance (total (x :: xs)) (x :: xs) (Nat.le_refl _)
    change total (labelledResponse (x :: xs)) + total (x :: xs) =
      (xs.length + 1) * total (x :: xs) at h
    rw [Nat.succ_mul] at h
    simpa only [List.length_cons, Nat.succ_sub_one] using Nat.add_right_cancel h

private theorem complement_twice (budget : Nat) (xs : List Nat)
    (bound : total xs ≤ budget) :
    (xs.map (fun x => budget - x)).map (fun y => budget - y) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [total] at bound
    have tailBound : total xs ≤ budget := by omega
    have hx : budget - (budget - x) = x := by omega
    simp only [List.map_cons, hx, ih tailBound]

/-- The denominator is positive for two or more labelled holes. -/
def recoverTotal (answers : List Nat) : Nat :=
  total answers / (answers.length - 1)

theorem recover_total (profile : List Nat) (hq : 2 ≤ profile.length) :
    recoverTotal (labelledResponse profile) = total profile := by
  have hlen : (labelledResponse profile).length = profile.length :=
    List.length_map _ _
  have positive : 0 < profile.length - 1 := by omega
  simp only [recoverTotal, hlen, total_response, Nat.mul_div_cancel_left _ positive]

/-- Decoding the labels reconstructs every class size, even if the old total
was not supplied to the observer. -/
def recoverProfile (answers : List Nat) : List Nat :=
  answers.map (fun y => recoverTotal answers - y)

theorem recover_profile (profile : List Nat) (hq : 2 ≤ profile.length) :
    recoverProfile (labelledResponse profile) = profile := by
  rw [recoverProfile, recover_total profile hq]
  exact complement_twice (total profile) profile (Nat.le_refl _)

/-- Two actual length-11 windows, listed in hole order a=0,...,4. Starting
at c+6t preserves the old phase. Since 6 ≡ 1 (mod 5), choosing
t ≡ -(c+a) (mod 5) makes the new hole occur at offsets j ≡ a (mod 5).
The two response vectors have the same multiset of entries. -/
theorem wheel_label_collision :
    let start := fun (c a : Nat) => c + 6 * ((5 - (c + a) % 5) % 5)
    let count := fun n₀ => ((List.range 11).filter (fun j =>
      Nat.gcd (n₀ + j) 30 == 1)).length
    (List.range 5).map (fun a => count (start 3 a)) = [3, 4, 3, 3, 3] ∧
    (List.range 5).map (fun a => count (start 4 a)) = [4, 3, 3, 3, 3] := by
  decide

#print axioms total_response
#print axioms recover_total
#print axioms recover_profile
#print axioms wheel_label_collision

end PrimeSieve.CountInformation
