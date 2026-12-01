import Init

/-! Pointwise finite sieves. True encodes L (survival), false encodes R. -/
namespace PrimeSieve

def survives : List Nat → Nat → Bool
  | [], _ => true
  | q :: qs, n => decide (¬ q ∣ n) && survives qs n

/-- Arithmetic interpretation, independent of order or duplicates. -/
theorem survives_iff (qs : List Nat) (n : Nat) :
    survives qs n = true ↔ ∀ q, q ∈ qs → ¬ q ∣ n := by
  induction qs with
  | nil => simp [survives]
  | cons q qs ih => simp [survives, ih]

/-- Concatenating schedules takes the pointwise Boolean AND of the masks. -/
theorem survives_append (as bs : List Nat) (n : Nat) :
    survives (as ++ bs) n = (survives as n && survives bs n) := by
  induction as with
  | nil => simp [survives]
  | cons q qs ih => simp [survives, ih, Bool.and_assoc]

/-- A permutation or repetitions with the same active holes give the same word. -/
theorem survives_same_holes {as bs : List Nat}
    (h : ∀ q, q ∈ as ↔ q ∈ bs) (n : Nat) :
    survives as n = survives bs n := by
  have htrue : survives as n = true ↔ survives bs n = true := by
    rw [survives_iff, survives_iff]
    exact ⟨fun ha q hq => ha q ((h q).mpr hq),
           fun hb q hq => hb q ((h q).mp hq)⟩
  cases h₁ : survives as n <;> cases h₂ : survives bs n <;>
    simp_all

example : (List.range 10).map (survives [2, 3]) =
    [false, true, false, false, false, true, false, true, false, false] := by
  decide

/-- At cutoff 7, the shift by 22 has an equal nine-letter prefix, containing
    seven R's. The next letters of the original and shifted words are R and L. -/
theorem cutoff_seven_shift_twenty_two :
    (List.range 9).map (survives [2, 3, 5]) =
      (List.range 9).map (fun i => survives [2, 3, 5] (22 + i)) ∧
    ((List.range 9).filter (fun i => !(survives [2, 3, 5] i))).length = 7 ∧
    survives [2, 3, 5] 9 = false ∧ survives [2, 3, 5] 31 = true := by
  decide

/-- Count starting classes with both endpoints alive in the wheel of period 30. -/
def wheel30PairCount (h : Nat) : Nat :=
  ((List.range 30).filter fun n =>
    survives [2, 3, 5] n && survives [2, 3, 5] (n + h)).length

theorem wheel30_pair_counts :
    [1, 2, 3, 4, 6, 8, 10, 12, 30].map wheel30PairCount =
    [0, 3, 0, 3, 6, 3, 4, 6, 8] := by
  decide

#print axioms survives_iff
#print axioms survives_append
#print axioms survives_same_holes
#print axioms cutoff_seven_shift_twenty_two
#print axioms wheel30_pair_counts

end PrimeSieve
