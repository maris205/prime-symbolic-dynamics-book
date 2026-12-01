import Init

namespace PrimeSieve.InteriorRefresh

/-- Survivor offsets in the half-open window [start, start + width). -/
private def offsets (start width wheel : Nat) : List Nat :=
  (List.range width).filter (fun j => Nat.gcd (start + j) wheel == 1)

private def sift (xs : List Nat) (p hole : Nat) : List Nat :=
  xs.filter (fun j => j % p != hole)

/-- The union of all first-three answers, in the original order. -/
private def record (xs : List Nat) (p : Nat) : List Nat :=
  xs.filter (fun j => (List.range p).any (fun a => ((sift xs p a).take 3).contains j))

/-- In this interior length-67 window, the actual hole for 29 clears offset
30. The prospective holes 12 and 0 for 31 require two different additions. -/
theorem two_interior_refills :
    let start := 185762051
    let old := offsets start 67 223092870
    let mid := offsets start 67 6469693230
    let firstHole := (29 - start % 29) % 29
    let carry := sift (record old 29) 29 firstHole
    firstHole = 1 ∧
    old = [0, 12, 30, 38, 62, 66] ∧ record old 29 = [0, 12, 30, 38] ∧
    mid = [0, 12, 38, 62, 66] ∧ sift old 29 firstHole = mid ∧
    carry = [0, 12, 38] ∧
    (sift mid 31 12).take 3 = [0, 38, 62] ∧
    (sift mid 31 0).take 3 = [12, 38, 66] ∧
    (record mid 31).filter (fun j => !carry.contains j) = [62, 66] := by
  decide

#print axioms two_interior_refills

end PrimeSieve.InteriorRefresh
