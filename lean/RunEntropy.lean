import Init

namespace PrimeSieve.RunEntropy

/-! Section 6.14. A positive letter is true and a negative letter is false.
The forbidden run has length r = m + 1. Before seeing a negative letter
one may read at most k more positive letters, with 0 ≤ k ≤ m. -/

def leading : List Bool → Nat
  | true :: xs => leading xs + 1
  | _ => 0

/-- Every suffix starts with strictly fewer than r consecutive positives. -/
def avoids (r : Nat) : List Bool → Prop
  | [] => True
  | a :: xs => leading (a :: xs) < r ∧ avoids r xs

def accept (m : Nat) : Nat → List Bool → Nat
  | _, [] => 1
  | _, false :: xs => accept m m xs
  | 0, true :: _ => 0
  | k+1, true :: xs => accept m k xs

theorem accept_bit (m k : Nat) (xs : List Bool) :
    accept m k xs = 0 ∨ accept m k xs = 1 := by
  induction xs generalizing k with
  | nil => rw [accept]; exact Or.inr rfl
  | cons a xs ih =>
    cases a with
    | false => rw [accept]; exact ih m
    | true =>
      cases k with
      | zero => exact Or.inl rfl
      | succ k => exact ih k

private theorem leading_bound (m : Nat) (xs : List Bool) (h : avoids (m+1) xs) :
    leading xs ≤ m := by
  cases xs with
  | nil => exact Nat.zero_le _
  | cons a xs => exact Nat.le_of_lt_succ h.1

private theorem accept_iff_aux (m k : Nat) (xs : List Bool) (hk : k ≤ m) :
    accept m k xs = 1 ↔ leading xs ≤ k ∧ avoids (m+1) xs := by
  induction xs generalizing k with
  | nil => rw [accept]; exact ⟨fun _ => ⟨Nat.zero_le _, trivial⟩, fun _ => rfl⟩
  | cons a xs ih =>
    cases a with
    | false =>
      rw [accept]
      change accept m m xs = 1 ↔ 0 ≤ k ∧ 0 < m+1 ∧ avoids (m+1) xs
      refine Iff.trans (ih m (Nat.le_refl _)) ?_
      exact ⟨fun h => ⟨Nat.zero_le _, Nat.succ_pos _, h.2⟩,
        fun h => ⟨leading_bound m xs h.2.2, h.2.2⟩⟩
    | true =>
      cases k with
      | zero =>
        exact ⟨fun h => False.elim (Nat.zero_ne_one h),
          fun h => False.elim (Nat.not_succ_le_zero _ h.1)⟩
      | succ k =>
        change accept m k xs = 1 ↔ leading xs + 1 ≤ k+1 ∧
          leading xs + 1 < m+1 ∧ avoids (m+1) xs
        refine Iff.trans (ih k (Nat.le_trans (Nat.le_succ k) hk)) ?_
        constructor
        · intro h
          have hl := Nat.succ_le_succ h.1
          exact ⟨hl, Nat.lt_succ_of_le (Nat.le_trans hl hk), h.2⟩
        · intro h
          exact ⟨Nat.le_of_succ_le_succ h.1, h.2.2⟩

theorem accept_iff (m : Nat) (xs : List Bool) :
    accept m m xs = 1 ↔ avoids (m+1) xs := by
  refine Iff.trans (accept_iff_aux m m xs (Nat.le_refl _)) ?_
  exact ⟨fun h => h.2, fun h => ⟨leading_bound m xs h, h⟩⟩

/-- Sum over all length-n Boolean words, splitting on the first letter. -/
def wordSum : Nat → (List Bool → Nat) → Nat
  | 0, g => g []
  | n+1, g => wordSum n (fun w => g (false :: w)) + wordSum n (fun w => g (true :: w))

private theorem sum_zero (n : Nat) : wordSum n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [wordSum, ih, Nat.zero_add]

def extensions (m k n : Nat) : Nat := wordSum n (accept m k)

/-- Number of words avoiding r consecutive positive signs. Only r ≥ 1 is used. -/
def count (r n : Nat) : Nat := extensions (r-1) (r-1) n

private theorem no_budget (m n : Nat) :
    extensions m 0 (n+1) = extensions m m n := by
  change wordSum n (accept m m) + wordSum n (fun _ => 0) = wordSum n (accept m m)
  rw [sum_zero, Nat.add_zero]

private theorem split (m k n : Nat) :
    extensions m (k+1) (n+1) = extensions m m n + extensions m k n := by
  rfl

private theorem unrestricted (m k n : Nat) (hk : n ≤ k) (hm : n ≤ m) :
    extensions m k n = 2^n := by
  induction n generalizing k with
  | zero => rw [extensions, wordSum, accept, Nat.pow_zero]
  | succ n ih =>
    cases k with
    | zero => exact False.elim (Nat.not_succ_le_zero _ hk)
    | succ k =>
      have le := Nat.le_trans (Nat.le_succ n) hm
      rw [split, ih m le le, ih k (Nat.le_of_succ_le_succ hk) le, Nat.pow_succ, Nat.mul_two]

theorem count_short (r n : Nat) (h : n < r) : count r n = 2^n := by
  have le : n ≤ r-1 := Nat.le_sub_one_of_lt h
  exact unrestricted (r-1) (r-1) n le le

/-- Sum f(n) + ... + f(n+r-1), including the empty sum. -/
def blockSum (f : Nat → Nat) (n : Nat) : Nat → Nat
  | 0 => 0
  | r+1 => f (n+r) + blockSum f n r

private theorem budget_blocks (m k n : Nat) :
    extensions m k (n+(k+1)) = blockSum (count (m+1)) n (k+1) := by
  induction k with
  | zero => rw [no_budget, blockSum, blockSum, Nat.add_zero]; rfl
  | succ k ih =>
    rw [Nat.add_succ n (k+1), split, ih, blockSum]
    rfl

theorem count_recurrence (r n : Nat) (hr : 0 < r) :
    count r (n+r) = blockSum (count r) n r := by
  cases r with
  | zero => exact False.elim (Nat.lt_irrefl 0 hr)
  | succ m => exact budget_blocks m m n

private theorem slide (f : Nat → Nat) (n r : Nat) :
    blockSum f (n+1) r + f n = f (n+r) + blockSum f n r := by
  induction r with
  | zero => rw [blockSum, blockSum, Nat.zero_add, Nat.add_zero, Nat.add_zero]
  | succ r ih =>
    rw [blockSum, blockSum, Nat.add_assoc, ih, Nat.add_right_comm n 1 r]
    rfl

theorem count_step_sum (r n : Nat) (hr : 0 < r) :
    count r (n+r+1) + count r n = 2 * count r (n+r) := by
  rw [Nat.add_right_comm n r 1, count_recurrence r (n+1) hr, slide,
      ← count_recurrence r n hr, Nat.two_mul]

private theorem ext_upper (m k n : Nat) : extensions m k n ≤ 2^n := by
  induction n generalizing k with
  | zero =>
    rw [extensions, wordSum, accept, Nat.pow_zero]
    exact Nat.le_refl _
  | succ n ih =>
    rw [Nat.pow_succ, Nat.mul_two]
    cases k with
    | zero =>
      rw [no_budget]
      exact Nat.le_trans (ih m) (Nat.le_add_right _ _)
    | succ k =>
      rw [split]
      exact Nat.add_le_add (ih m) (ih k)

/-- Each existing word extends by at least 2^m and at most 2^(m+1)
    words in m+1 further positions. -/
private theorem ext_block_bounds (m k n : Nat) :
    2^m * extensions m k n ≤ extensions m k (n+(m+1)) ∧
    extensions m k (n+(m+1)) ≤ 2^(m+1) * extensions m k n := by
  induction n generalizing k with
  | zero =>
    have e : extensions m k 0 = 1 := by rw [extensions, wordSum, accept]
    rw [e, Nat.mul_one, Nat.mul_one, Nat.zero_add]
    refine ⟨?_, ext_upper m k (m+1)⟩
    cases k with
    | zero =>
      rw [no_budget, unrestricted m m m (Nat.le_refl _) (Nat.le_refl _)]
      exact Nat.le_refl _
    | succ k =>
      rw [split, unrestricted m m m (Nat.le_refl _) (Nat.le_refl _)]
      exact Nat.le_add_right _ _
  | succ n ih =>
    rw [Nat.succ_add]
    cases k with
    | zero =>
      rw [no_budget, no_budget]
      exact ih m
    | succ k =>
      rw [split, split, Nat.mul_add, Nat.mul_add]
      exact ⟨Nat.add_le_add (ih m).1 (ih k).1, Nat.add_le_add (ih m).2 (ih k).2⟩

theorem count_block_bounds (r n : Nat) (hr : 0 < r) :
    2^(r-1) * count r n ≤ count r (n+r) ∧
    count r (n+r) ≤ 2^r * count r n := by
  cases r with
  | zero => exact False.elim (Nat.lt_irrefl 0 hr)
  | succ m => exact ext_block_bounds m m n

private theorem scale_twice (a b : Nat) : a * 2 * b = a * (2 * b) := by
  induction b with
  | zero => rfl
  | succ b ih => rw [Nat.mul_succ, ih, Nat.mul_succ 2 b, Nat.mul_add]

theorem count_step_bounds (r n : Nat) (hr : 0 < r) :
    2^r * count r (n+r) ≤ 2^(r-1) * count r (n+r+1) + count r (n+r) ∧
    2^r * count r (n+r+1) + count r (n+r) ≤ 2^(r+1) * count r (n+r) := by
  have h := count_block_bounds r n hr
  have balance (k : Nat) :
      2^(k+1) * count r (n+r) =
      2^k * count r (n+r+1) + 2^k * count r n := by
    rw [Nat.pow_succ, scale_twice, ← count_step_sum r n hr, Nat.mul_add]
  have lo := balance (r-1)
  cases r with
  | zero => exact False.elim (Nat.lt_irrefl _ hr)
  | succ r =>
    constructor
    · exact Nat.le_trans (Nat.le_of_eq lo) (Nat.add_le_add_left h.1 _)
    · exact Nat.le_trans (Nat.add_le_add_left h.2 _) (Nat.le_of_eq (balance (r+1)).symm)

def suffix : List Bool → List Bool
  | [] => []
  | _ :: xs => xs

/-- Free choice of the first sign, then no r consecutive positives. -/
theorem free_first (r n : Nat) :
    wordSum (n+1) (fun xs => accept (r-1) (r-1) (suffix xs)) = 2 * count r n := by
  rw [wordSum, Nat.two_mul]
  rfl

#print axioms accept_bit
#print axioms accept_iff
#print axioms count_short
#print axioms count_recurrence
#print axioms count_step_sum
#print axioms count_block_bounds
#print axioms count_step_bounds
#print axioms free_first

end PrimeSieve.RunEntropy
