import Init

namespace PrimeSieve.LocalRefill

/-- Keep the order of all positions outside one residue class. -/
private def sift (r a : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => if x % r = a then sift r a xs else x :: sift r a xs

def answer (r a : Nat) (points : List Nat) : List Nat :=
  (sift r a points).take 3

/-- The fourth position e has the first position's residue, and the fifth f
    escapes that residue. The three front residues are distinct. -/
theorem local_answers (r x y z e f a : Nat) (tail : List Nat)
    (xy : x % r ≠ y % r) (xz : x % r ≠ z % r) (yz : y % r ≠ z % r)
    (ex : e % r = x % r) (fx : f % r ≠ x % r) :
    answer r a (x :: y :: z :: e :: f :: tail) =
      if x % r = a then [y, z, f] else if y % r = a then [x, z, e]
      else if z % r = a then [x, y, e] else [x, y, z] := by
  by_cases hx : x % r = a
  · subst a
    simp [answer, sift, ex, fx, Ne.symm xy, Ne.symm xz, List.take]
  by_cases hy : y % r = a
  · subst a
    simp [answer, sift, ex, xy, Ne.symm yz, List.take]
  by_cases hz : z % r = a
  · subst a
    simp [answer, sift, ex, xz, yz, List.take]
  · simp [answer, sift, hx, hy, hz, List.take]

/-- With a positive modulus, the union of the actual, labelled first-three
    answers is precisely the first five points, regardless of the suffix. -/
theorem required_iff (r x y z e f j : Nat) (tail : List Nat) (hr : 0 < r)
    (xy : x % r ≠ y % r) (xz : x % r ≠ z % r) (yz : y % r ≠ z % r)
    (ex : e % r = x % r) (fx : f % r ≠ x % r) :
    (∃ a, a < r ∧ j ∈ answer r a (x :: y :: z :: e :: f :: tail)) ↔
      j ∈ [x, y, z, e, f] := by
  have ans := fun a => local_answers r x y z e f a tail xy xz yz ex fx
  constructor
  · rintro ⟨a, _, hit⟩
    rw [ans a] at hit
    repeat' first | split at hit
    all_goals
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hit ⊢
      rcases hit with h | h | h <;> simp [h]
  · intro hit
    have cover : j ∈ [y, z, f] ∨ j ∈ [x, z, e] := by
      simp only [List.mem_cons, List.not_mem_nil, or_false] at *
      rcases hit with h | h | h | h | h <;> simp [h]
    rcases cover with h | h
    · exact ⟨x % r, Nat.mod_lt _ hr, by simpa [ans] using h⟩
    · exact ⟨y % r, Nat.mod_lt _ hr, by simpa [ans, xy] using h⟩

#print axioms required_iff

/-- An arithmetic check at a new pair of sieve levels. The actual first
    hole deletes offset 48. Two second-hole queries require 86 and 90. -/
theorem transfer_41_43 :
    let start := 240106215143
    let offsets := fun (wheel : Nat) => (List.range 91).filter
      (fun j => Nat.gcd (start + j) wheel == 1)
    let record := fun (pts : List Nat) (p : Nat) => pts.filter
      (fun j => (List.range p).any (fun a => (answer p a pts).contains j))
    let old := offsets 7420738134810
    let mid := offsets 304250263527210
    let hole := (41 - start % 41) % 41
    let carry := sift 41 hole (record old 41)
    hole = 7 ∧ old = [0, 20, 48, 54, 86, 90] ∧
    record old 41 = [0, 20, 48, 54] ∧
    sift 41 hole old = mid ∧ mid = [0, 20, 54, 86, 90] ∧
    carry = [0, 20, 54] ∧ answer 43 20 mid = [0, 54, 86] ∧
    answer 43 0 mid = [20, 54, 90] ∧ record mid 43 = mid ∧
    (record mid 43).filter (fun j => !carry.contains j) = [86, 90] := by
  decide

#print axioms transfer_41_43

end PrimeSieve.LocalRefill
