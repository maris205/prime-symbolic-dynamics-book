import Init

namespace PrimeSieve.RefillRank

/-- Read the first k positions after striking out residue h. -/
def answer (r h k : Nat) (xs : List Nat) : List Nat :=
  (xs.filter (fun y => decide (y % r ≠ h))).take k

/-- The number of earlier positions removed by h. -/
def hitCount (r h : Nat) : List Nat → Nat
  | [] => 0
  | y :: ys => if y % r = h then hitCount r h ys + 1 else hitCount r h ys

private theorem count_le_length (r h : Nat) (xs : List Nat) :
    hitCount r h xs ≤ xs.length := by
  induction xs with
  | nil => simp [hitCount]
  | cons z zs ih =>
    simp only [hitCount, List.length_cons]
    split <;> omega

private theorem mem_of_take {x : Nat} (xs : List Nat) (k : Nat) :
    x ∈ xs.take k → x ∈ xs := by
  induction xs generalizing k with
  | nil => simp
  | cons y ys ih =>
    cases k with
    | zero => simp
    | succ k =>
      simp only [List.take, List.mem_cons]
      exact Or.imp id (ih k)

/-- An entry occurs in the readout precisely when it survives and strictly
    fewer than k earlier entries survive. The count is written additively
    to avoid truncated subtraction. Offsets in genuine windows are distinct;
    it suffices here that x has not already appeared in pre. -/
theorem answer_rank_iff (r h k x : Nat) (pre tail : List Nat) (fresh : x ∉ pre) :
    x ∈ answer r h k (pre ++ x :: tail) ↔
      x % r ≠ h ∧ pre.length < k + hitCount r h pre := by
  by_cases xHit : x % r = h
  · simp only [xHit, ne_self_iff_false, false_and, iff_false]
    intro hx
    have hx' := (List.mem_filter.mp (mem_of_take _ k hx)).2
    simp [xHit] at hx'
  · rw [and_iff_right xHit]
    induction pre generalizing k with
    | nil =>
      cases k <;> simp [answer, hitCount, List.take, xHit]
    | cons y ys ih =>
      have neXY : x ≠ y := fun hxy => fresh (List.mem_cons.mpr (Or.inl hxy))
      have freshYs : x ∉ ys := fun hx => fresh (List.mem_cons.mpr (Or.inr hx))
      by_cases yHit : y % r = h
      · have arith : ys.length + 1 < k + (hitCount r h ys + 1) ↔
            ys.length < k + hitCount r h ys := by omega
        simpa [answer, hitCount, yHit, arith] using ih k freshYs
      · cases k with
        | zero =>
          have bound := count_le_length r h ys
          simp [answer, hitCount, yHit, List.take]
          omega
        | succ k =>
          have arith : ys.length + 1 < k + hitCount r h ys + 1 ↔
              ys.length < k + hitCount r h ys := by omega
          simpa [answer, hitCount, yHit, neXY, Nat.succ_add, List.take, arith] using ih k freshYs

/-- Membership in the union over the legal holes, for any requested length. -/
theorem required_iff (r k x : Nat) (pre tail : List Nat) (fresh : x ∉ pre) :
    (∃ h, h < r ∧ x ∈ answer r h k (pre ++ x :: tail)) ↔
    ∃ h, h < r ∧ x % r ≠ h ∧ pre.length < k + hitCount r h pre := by
  constructor
  · rintro ⟨h, legal, hx⟩
    exact ⟨h, legal, (answer_rank_iff _ _ _ _ _ _ fresh).mp hx⟩
  · rintro ⟨h, legal, cond⟩
    exact ⟨h, legal, (answer_rank_iff _ _ _ _ _ _ fresh).mpr cond⟩

/-- Scan the legal hole labels 0,...,n-1, omitting the entry's own label. -/
def largestOther (r own : Nat) (pre : List Nat) : Nat → Nat
  | 0 => 0
  | n + 1 =>
    if n = own then largestOther r own pre n
    else max (largestOther r own pre n) (hitCount r n pre)

private theorem within_max (r own k j : Nat) (pre : List Nat) (n : Nat) :
    j < k + largestOther r own pre n ↔
      j < k ∨ ∃ h, h < n ∧ own ≠ h ∧ j < k + hitCount r h pre := by
  induction n with
  | zero => simp [largestOther, Nat.not_lt_zero]
  | succ n ih =>
    by_cases self : n = own
    · rw [largestOther, if_pos self, ih]
      constructor
      · exact Or.imp_right (fun ⟨h, lt, diff, ok⟩ => ⟨h, by omega, diff, ok⟩)
      · exact Or.imp_right (fun ⟨h, lt, diff, ok⟩ => ⟨h, by omega, diff, ok⟩)
    · rw [largestOther, if_neg self]
      have max_iff : j < k + max (largestOther r own pre n) (hitCount r n pre) ↔
          j < k + largestOther r own pre n ∨ j < k + hitCount r n pre := by omega
      rw [max_iff, ih]
      constructor
      · rintro ((short | ⟨h, lt, diff, ok⟩) | ok)
        · exact Or.inl short
        · exact Or.inr ⟨h, by omega, diff, ok⟩
        · exact Or.inr ⟨n, by omega, Ne.symm self, ok⟩
      · rintro (short | ⟨h, lt, diff, ok⟩)
        · exact Or.inl (Or.inl short)
        · by_cases last : h = n
          · exact Or.inr (last ▸ ok)
          · exact Or.inl (Or.inr ⟨h, by omega, diff, ok⟩)

/-- A single numerical test, including for the initial k positions. At least
    two labels are required so that there is a hole missing the target. -/
theorem required_iff_rank_bound (r k x : Nat) (pre tail : List Nat)
    (hr : 2 ≤ r) (fresh : x ∉ pre) :
    (∃ h, h < r ∧ x ∈ answer r h k (pre ++ x :: tail)) ↔
      pre.length < k + largestOther r (x % r) pre r := by
  rw [required_iff _ _ _ _ _ fresh, within_max]
  constructor
  · exact Or.inr
  · rintro (short | witness)
    · by_cases zero : x % r = 0
      · exact ⟨1, by omega, by omega, by omega⟩
      · exact ⟨0, by omega, zero, by omega⟩
    · exact witness

#print axioms required_iff
#print axioms required_iff_rank_bound

/-- A reordered prime sieve reaches the full three-position refill. The old
    wheel omits 5 and 7 but already screens 2, 3, 11, 13, 17, 19, and 23. -/
theorem three_refills_on_reordered_wheel :
    let start := 233357
    let wheel := 2 * 3 * 11 * 13 * 17 * 19 * 23
    let offsets := fun (m : Nat) => (List.range 45).filter (fun j =>
      Nat.gcd (start + j) m == 1)
    let record := fun (s : List Nat) (p : Nat) => s.filter (fun j =>
      (List.range p).any (fun h => (answer p h 3 s).contains j))
    let old := offsets wheel
    let mid := offsets (wheel * 5)
    let hole := (5 - start % 5) % 5
    let carry := (record old 5).filter (fun j => j % 5 != hole)
    -- Compare the increasing schedule on this same window and final wheel.
    let usualOld := offsets 510510
    let usualMid := offsets (510510 * 19)
    let usualCarry := (record usualOld 19).filter (fun j => (start + j) % 19 != 0)
    wheel = 6374082 ∧ hole = 3 ∧
    old = [0,12,14,18,26,38,42,44] ∧ record old 5 = [0,12,14,18] ∧
    mid = [0,12,14,26,42,44] ∧
    old.filter (fun j => j % 5 != hole) = mid ∧ carry = [0,12,14] ∧
    answer 7 0 3 mid = [12,26,44] ∧ answer 7 5 3 mid = [0,14,42] ∧
    (record mid 7).filter (fun j => !carry.contains j) = [26,42,44] ∧
    usualCarry = [0,12,14] ∧
    (record usualMid 23).filter (fun j => !usualCarry.contains j) = [24] ∧
    mid.filter (fun j => (start + j) % 7 != 0) = [0,12,14,26,42] ∧
    usualMid.filter (fun j => (start + j) % 23 != 0) = [0,12,14,26,42] := by
  decide

#print axioms three_refills_on_reordered_wheel

/-- On consecutive primorial stages 43 -> 47, the first and third new
    positions already coincide mod 47. One hole needs both missing tail points. -/
theorem two_refills_one_hole_43_47 :
    let start := 2424987360160302
    let wheel := 304250263527210
    let offsets := fun (m : Nat) => (List.range 102).filter (fun j =>
      Nat.gcd (start + j) m == 1)
    let record := fun (s : List Nat) (p : Nat) => s.filter (fun j =>
      (List.range p).any (fun h => (answer p h 3 s).contains j))
    let old := offsets wheel
    let mid := offsets (wheel * 43)
    let hole := (43 - start % 43) % 43
    let carry := (record old 43).filter (fun j => j % 43 != hole)
    hole = 5 ∧ old = [1, 5, 47, 95, 97, 101] ∧
    record old 43 = [1, 5, 47, 95] ∧
    mid = [1, 47, 95, 97, 101] ∧ old.filter (fun j => j % 43 != hole) = mid ∧
    carry = [1, 47, 95] ∧ answer 47 1 3 mid = [47, 97, 101] ∧
    (record mid 47).filter (fun j => !carry.contains j) = [97, 101] := by
  decide

#print axioms two_refills_one_hole_43_47

end PrimeSieve.RefillRank
