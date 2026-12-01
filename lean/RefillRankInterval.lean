import Init

namespace PrimeSieve.RefillRankInterval

/-- With the short-window residue classes all distinct, the stored list is
    the prefix of length k+1 of the old survivor list. The actual hole
    removes the marked point after the left list, if that point was stored.
    Compare the carried list with the new prefix after the same deletion. -/
def pulse {α : Type} (left right : List α) (mark : α) (k : Nat) : Prop :=
  0 < k ∧ (left ++ right).take (k+1) ≠
    ((left ++ mark :: right).take (k+1)).eraseIdx left.length

private theorem take_grows {α : Type} (xs : List α) (j : Nat) :
    xs.take (j+1) ≠ xs.take j ↔ j < xs.length := by
  induction xs generalizing j with
  | nil => cases j <;> simp [List.take]
  | cons x xs ih =>
    cases j with
    | zero => simp [List.take]
    | succ j => simpa [List.take, Nat.add_lt_add_iff_right] using ih j

private theorem prefix_changes {α : Type} (left right : List α) (mark : α) (m : Nat) :
    (left ++ right).take m ≠
      ((left ++ mark :: right).take m).eraseIdx left.length ↔
    left.length < m ∧ m ≤ left.length + right.length := by
  induction left generalizing m with
  | nil =>
    cases m with
    | zero => simp [List.take, List.eraseIdx]
    | succ j =>
      simpa [List.take, List.eraseIdx] using take_grows right j
  | cons x xs ih =>
    cases m with
    | zero => simp [List.take, List.eraseIdx]
    | succ m =>
      simpa [List.take, List.eraseIdx, Nat.succ_add, Nat.add_lt_add_iff_right] using ih m

/-- The half-open interval uses a strict upper bound to handle an empty
    right list without natural-number subtraction. -/
def fires (L R k : Nat) : Prop := max 1 L ≤ k ∧ k < L + R

theorem pulse_iff {α : Type} (left right : List α) (mark : α) (k : Nat) :
    pulse left right mark k ↔ fires left.length right.length k := by
  rw [pulse, prefix_changes]
  unfold fires
  omega

theorem empty_iff (L R : Nat) :
    (¬ ∃ k, fires L R k) ↔ R = 0 ∨ (L = 0 ∧ R = 1) := by
  unfold fires
  constructor
  · intro h
    have hx : ¬ max 1 L < L + R := fun w => h ⟨max 1 L, Nat.le_refl _, w⟩
    omega
  · rintro h ⟨k,hk⟩
    omega

/-- For a nonempty record of pulses, the first query rank is max(1,L)
    and the last rank plus one is the total number L+R of unmarked entries. -/
theorem same_signature_iff (L R L' R' : Nat) (seen : ∃ k, fires L R k) :
    (∀ k, fires L R k ↔ fires L' R' k) ↔
      max 1 L = max 1 L' ∧ L + R = L' + R' := by
  constructor
  · intro eqv
    obtain ⟨w,hw⟩ := seen
    have hw' := (eqv w).mp hw
    unfold fires at *
    have hm := (eqv (max 1 L)).mp (by omega)
    have hm' := (eqv (max 1 L')).mpr (by omega)
    have he := (eqv (L+R-1)).mp (by omega)
    have he' := (eqv (L'+R'-1)).mpr (by omega)
    omega
  · rintro ⟨lo,hi⟩ k
    simp [fires, lo, hi]

theorem recover_counts (L R L' R' : Nat) (atLeastTwo : 2 ≤ L)
    (seen : ∃ k, fires L R k)
    (eqv : ∀ k, fires L R k ↔ fires L' R' k) :
    L = L' ∧ R = R' := by
  have ends := (same_signature_iff L R L' R' seen).mp eqv
  omega

/-- With positive query lengths, no pulse distinguishes a left count of zero
    from a left count of one when the total number of entries is the same. -/
theorem zero_one_collision (R k : Nat) : fires 0 (R+1) k ↔ fires 1 R k := by
  unfold fires
  omega

#print axioms pulse_iff
#print axioms same_signature_iff
#print axioms recover_counts

/-- Sum the weights whose zero-based index is at least the given cutoff. -/
private def sumFrom : List Nat → Nat → Nat
  | [], _ => 0
  | a :: rest, 0 => a + sumFrom rest 0
  | _ :: rest, j+1 => sumFrom rest j

/-- For the K+1 bins indexed by j=0,...,K, this counts the starts in bins
    satisfying j+R >= K+1. Natural subtraction includes every bin for R>K. -/
def cumulative (K R : Nat) (weights : List Nat) : Nat :=
  sumFrom weights (K+1-R)

private theorem even_tail (weights : List Nat) (i : Nat)
    (even : ∀ x ∈ weights, x % 2 = 0) : sumFrom weights i % 2 = 0 := by
  induction weights generalizing i with
  | nil => simp [sumFrom]
  | cons a rest ih =>
    have head := even a (List.mem_cons_self a rest)
    have tail : ∀ x ∈ rest, x % 2 = 0 :=
      fun x hx => even x (List.mem_cons_of_mem a hx)
    cases i with
    | zero =>
      simp only [sumFrom]
      have h := ih 0 tail
      omega
    | succ i => exact ih i tail

/-- The odd boundary bin enters exactly when the cumulative count changes
    parity. The count uses N0 followed by the K other bin weights. -/
theorem cumulative_parity (R N0 : Nat) (other : List Nat)
    (odd : N0 % 2 = 1) (even : ∀ x ∈ other, x % 2 = 0) :
    cumulative other.length R (N0 :: other) % 2 =
      (if other.length+1 ≤ R then 1 else 0) := by
  unfold cumulative
  split
  next h =>
    have cut : other.length+1-R = 0 := by omega
    rw [cut, sumFrom]
    have ht := even_tail other 0 even
    omega
  next h =>
    cases cut : other.length+1-R with
    | zero => omega
    | succ i => exact even_tail other i even

private theorem lower_cut (weights : List Nat) (j : Nat) :
    sumFrom weights j = weights.getD j 0 + sumFrom weights (j+1) := by
  induction weights generalizing j with
  | nil => simp [sumFrom, List.getD]
  | cons a rest ih =>
    cases j with
    | zero => rfl
    | succ j => exact ih j

/-- Before saturation, increasing R by one adds exactly the next bin. -/
theorem cumulative_step (K R : Nat) (weights : List Nat) (below : R ≤ K) :
    cumulative K (R+1) weights =
      weights.getD (K-R) 0 + cumulative K R weights := by
  unfold cumulative
  have first : K+1-(R+1) = K-R := by omega
  have second : K+1-R = (K-R)+1 := by omega
  rw [first, second]
  exact lower_cut weights (K-R)

#print axioms cumulative_parity
#print axioms cumulative_step

/-- The number of positive query ranks in the half-open interval
    [max(1,L), L+R). -/
def rankSpan (L R : Nat) : Nat := L + R - max 1 L

/-- At the first right survivor, the only possible positive rank is the
    number of left survivors, and a left count of zero contributes nothing. -/
theorem first_right_iff (L k : Nat) : fires L 1 k ↔ 0 < k ∧ k = L := by
  unfold fires
  omega

private def rankTotal : List Nat → Nat → Nat
  | [], _ => 0
  | L :: rest, R => rankSpan L R + rankTotal rest R

private def zeroLeftCount : List Nat → Nat
  | [] => 0
  | L :: rest => (if L = 0 then 1 else 0) + zeroLeftCount rest

/-- Summing over the positive query ranks for each start gives one full
    copy of R per start, except for a missing rank zero at starts with an
    empty left list when R is positive. -/
theorem total_rank_identity (leftCounts : List Nat) (R : Nat) :
    rankTotal leftCounts R +
      (if 0 < R then zeroLeftCount leftCounts else 0) =
    leftCounts.length * R := by
  induction leftCounts with
  | nil => simp [rankTotal, zeroLeftCount]
  | cons L rest ih =>
    simp only [rankTotal, zeroLeftCount, List.length_cons, Nat.succ_mul]
    unfold rankSpan
    by_cases hR : 0 < R
    · simp only [if_pos hR] at ih ⊢
      by_cases hL : L = 0
      · simp [hL, Nat.zero_add]
        omega
      · simp only [if_neg hL]
        have hMax : max 1 L = L := by omega
        rw [hMax]
        omega
    · simp only [if_neg hR] at ih ⊢
      have hMax : L ≤ max 1 L := Nat.le_max_right _ _
      omega

#print axioms first_right_iff
#print axioms total_rank_identity

end PrimeSieve.RefillRankInterval
