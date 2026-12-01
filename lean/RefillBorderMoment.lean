import Init

namespace PrimeSieve.RefillBorderMoment

def squaredLength : List Nat → Nat
  | [] => 0
  | x :: tail => x * x + squaredLength tail

/-- Sum squared matrix entries, using the list of rows. -/
def squaredEntries : List (List Nat) → Nat
  | [] => 0
  | row :: rows => squaredLength row + squaredEntries rows

/-- Append one entry to each row. The second list contains the new column. -/
def appendColumn : List (List Nat) → List Nat → List (List Nat)
  | row :: rows, x :: tail => (row ++ [x]) :: appendColumn rows tail
  | rows, [] => rows
  | [], _ :: _ => []

private theorem append_entry (row : List Nat) (x : Nat) :
    squaredLength (row ++ [x]) = squaredLength row + x * x := by
  induction row with
  | nil => simp [squaredLength]
  | cons a tail ih => simp [squaredLength, ih, Nat.add_assoc]

private theorem append_column (rows : List (List Nat)) (column : List Nat)
    (size : rows.length = column.length) :
    squaredEntries (appendColumn rows column) =
      squaredEntries rows + squaredLength column := by
  induction rows generalizing column with
  | nil =>
    cases column with
    | nil => rfl
    | cons x tail => simp at size
  | cons row tail ih =>
    cases column with
    | nil => simp at size
    | cons x rest =>
      simp only [List.length_cons, Nat.succ.injEq] at size
      simp only [appendColumn, squaredEntries, append_entry, ih rest size, squaredLength]
      omega

private theorem append_row (rows : List (List Nat)) (row : List Nat) :
    squaredEntries (rows ++ [row]) = squaredEntries rows + squaredLength row := by
  induction rows with
  | nil => simp [squaredEntries]
  | cons a tail ih => simp [squaredEntries, ih, Nat.add_assoc]

/-- The same border appears in the added row and in the added column.
    For symmetric matrices squaredEntries equals the second spectral moment. -/
theorem border_moment (rows : List (List Nat)) (column : List Nat)
    (c0 : Nat) (size : rows.length = column.length) :
    squaredEntries (appendColumn rows column ++ [column ++ [c0]]) =
      squaredEntries rows + c0 * c0 + 2 * squaredLength column := by
  rw [append_row, append_column rows column size, append_entry]
  omega

/-- If only the corner of the border is unknown, subtract the terms
    contributed by the original block and the known border entries. -/
theorem isolate_corner (rows : List (List Nat)) (known : List Nat)
    (c0 corner : Nat) (size : rows.length = (corner :: known).length) :
    (squaredEntries (appendColumn rows (corner :: known) ++
        [(corner :: known) ++ [c0]]) -
      (squaredEntries rows + c0 * c0 + 2 * squaredLength known)) / 2 =
        corner * corner := by
  rw [border_moment rows (corner :: known) c0 size]
  simp only [squaredLength]
  have nonnegative : (0 : Int) ≤ (corner : Int) * (corner : Int) :=
    Int.mul_nonneg (by omega) (by omega)
  omega

/-- In row 2d only the last surviving column can reach a group at
    index at most d+1. The result remains valid when that group is empty. -/
theorem projected_row (weights : Nat → Nat) (d i : Nat)
    (column : i ≤ d) (support : ∀ j, d + 1 < j → weights j = 0) :
    weights (2 * d + 1 - i) =
      (if i = d then weights (d + 1) else 0) := by
  by_cases last : i = d
  · rw [if_pos last]
    congr 1
    omega
  · rw [if_neg last]
    exact support _ (by omega)

#print axioms border_moment
#print axioms isolate_corner
#print axioms projected_row

end PrimeSieve.RefillBorderMoment
