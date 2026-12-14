import Init

namespace PrimeSieve.EndpointSpectrum

/-! Sections 10.6–10.7. Finite dyadic estimates for the endpoint matrix.

At offset r ≥ 1 an entry of E is either 0 or 2^(1-r). Reading the first n
offsets of a row from right to left gives the powers 1, 2, ..., 2^(n-1)
after multiplication by 2^(n-1). In a fixed column j, multiplication by
2^(j-1) gives the same powers in order of increasing row index.
Use B = 2 for masses, B = 4 for squared masses, or B = 2^p for integer p > 0.
-/

/-- Sum B^i over the marked indices 0 ≤ i < n. -/
def weight (B : Nat) (mark : Nat → Bool) : Nat → Nat
  | 0 => 0
  | n+1 => weight B mark n + (if mark n then B^n else 0)

/-- The finite geometric sum, with an arbitrary subset of terms retained. -/
theorem weight_lt (B : Nat) (hB : 2 ≤ B) (mark : Nat → Bool) (n : Nat) :
    (B-1) * weight B mark n < B^n := by
  induction n with
  | zero =>
    rw [weight, Nat.mul_zero, Nat.pow_zero]
    exact Nat.zero_lt_one
  | succ n ih =>
    have hstep : weight B mark (n+1) ≤ weight B mark n + B^n := by
      rw [weight]
      apply Nat.add_le_add_left
      cases mark n with
      | true => exact Nat.le_refl _
      | false => exact Nat.zero_le _
    have split : B^n + (B-1) * B^n = B^(n+1) := by
      have pos : 1 ≤ B := Nat.le_trans (by decide : 1 ≤ 2) hB
      rw [Nat.add_comm, ← Nat.succ_mul, Nat.sub_one, Nat.succ_pred_eq_of_pos pos,
          Nat.pow_succ, Nat.mul_comm]
    apply Nat.lt_of_le_of_lt (Nat.mul_le_mul_left (B-1) hstep)
    rw [Nat.mul_add, ← split]
    exact Nat.add_lt_add_right ih _

/-- A nonempty set of indices below n has a last marked index. -/
theorem last_mark (mark : Nat → Bool) (n : Nat)
    (h : ∃ i, i < n ∧ mark i = true) :
    ∃ m, m < n ∧ mark m = true ∧ ∀ i, m < i → i < n → mark i = false := by
  induction n with
  | zero =>
    obtain ⟨i, hi, _⟩ := h
    exact False.elim (Nat.not_lt_zero _ hi)
  | succ n ih =>
    cases hn : mark n with
    | true =>
      refine ⟨n, Nat.lt_succ_self n, hn, ?_⟩
      intro i hni hi
      exact False.elim (Nat.not_lt_of_ge (Nat.le_of_lt_succ hi) hni)
    | false =>
      have earlier : ∃ i, i < n ∧ mark i = true := by
        obtain ⟨i, hi, hit⟩ := h
        have ne : i ≠ n := by
          intro eq
          rw [eq, hn] at hit
          exact Bool.false_ne_true hit
        exact ⟨i, Nat.lt_of_le_of_ne (Nat.le_of_lt_succ hi) ne, hit⟩
      obtain ⟨m, hm, hit, last⟩ := ih earlier
      refine ⟨m, Nat.lt_succ_of_lt hm, hit, ?_⟩
      intro i hmi hi
      by_cases lt : i < n
      · exact last i hmi lt
      · rw [Nat.eq_of_lt_succ_of_not_lt hi lt]
        exact hn

/-- Clearing denominators, the largest marked power controls the total. -/
theorem marked_bounds (B : Nat) (hB : 2 ≤ B) (mark : Nat → Bool) (n m : Nat)
    (hm : m < n) (hit : mark m = true)
    (last : ∀ i, m < i → i < n → mark i = false) :
    B^m ≤ weight B mark n ∧ (B-1) * weight B mark n < B * B^m := by
  induction n with
  | zero => exact False.elim (Nat.not_lt_zero _ hm)
  | succ n ih =>
    by_cases lt : m < n
    · rw [weight, last n lt (Nat.lt_succ_self n)]
      exact ih lt (fun i hmi hi => last i hmi (Nat.lt_succ_of_lt hi))
    · have eq := Nat.eq_of_lt_succ_of_not_lt hm lt
      subst n
      constructor
      · rw [weight, hit]
        exact Nat.le_add_left _ _
      · rw [Nat.mul_comm B, ← Nat.pow_succ]
        exact weight_lt B hB mark (m+1)

/-- In column j > 0, mark row i when its first nonzero column is j.
    One may encode rows with no first nonzero column by first i = 0. -/
def inColumn (first : Nat → Nat) (j i : Nat) : Bool := decide (first i = j)

/-- Keep only the largest row index among the colliding first entries. -/
theorem column_bounds (B : Nat) (hB : 2 ≤ B) (first : Nat → Nat) (j : Nat)
    (nonempty : ∃ i, i < j ∧ first i = j) :
    ∃ m, m < j ∧ first m = j ∧ (∀ i, i < j → first i = j → i ≤ m) ∧
      B^m ≤ weight B (inColumn first j) j ∧
      (B-1) * weight B (inColumn first j) j < B * B^m := by
  have h : ∃ i, i < j ∧ inColumn first j i = true := by
    obtain ⟨i, hi, hit⟩ := nonempty
    exact ⟨i, hi, decide_eq_true hit⟩
  obtain ⟨m, hm, hit, last⟩ := last_mark (inColumn first j) j h
  refine ⟨m, hm, of_decide_eq_true hit, ?_, marked_bounds B hB _ j m hm hit last⟩
  intro i hi eq
  have yes : inColumn first j i = true := decide_eq_true eq
  apply Nat.le_of_not_lt
  intro lt
  rw [last i lt hi] at yes
  exact Bool.false_ne_true yes

/-- A row has offsets 1,...,n. Its reversed mask is indexed from zero. -/
def rowWeight (B : Nat) (entry : Nat → Bool) (n : Nat) : Nat :=
  weight B (fun i => entry (n-i)) n

private theorem split_index {i n : Nat} (h : i ≤ n) : i + (n-i) = n := by
  induction i generalizing n with
  | zero => rw [Nat.zero_add, Nat.sub_zero]
  | succ i ih =>
    cases n with
    | zero => exact False.elim (Nat.not_succ_le_zero _ h)
    | succ n =>
      rw [Nat.succ_sub_succ_eq_sub, Nat.succ_add, ih (Nat.le_of_succ_le_succ h)]

private theorem reflect_index {i n : Nat} (h : i ≤ n) : n - (n-i) = i := by
  have peel : ∀ k : Nat, k + i - k = i := by
    intro k
    induction k with
    | zero => rw [Nat.zero_add, Nat.sub_zero]
    | succ k ih => rw [Nat.succ_add, Nat.succ_sub_succ_eq_sub, ih]
  have eq := peel (n-i)
  rw [Nat.add_comm, split_index h] at eq
  exact eq

/-- If offsets 1,...,M vanish and M+1 is present, its scaled weight
    B^(n-(M+1)) bounds the whole row from below and up to B/(B-1). -/
theorem row_bounds (B : Nat) (hB : 2 ≤ B) (entry : Nat → Bool) (n M : Nat)
    (inside : M+1 ≤ n) (hit : entry (M+1) = true)
    (early : ∀ r, 0 < r → r ≤ M → entry r = false) :
    B^(n-(M+1)) ≤ rowWeight B entry n ∧
      (B-1) * rowWeight B entry n < B * B^(n-(M+1)) := by
  apply marked_bounds B hB (fun i => entry (n-i)) n (n-(M+1))
  · exact Nat.sub_lt (Nat.lt_of_lt_of_le (Nat.succ_pos M) inside) (Nat.succ_pos M)
  · rw [reflect_index inside]
    exact hit
  · intro i lt hi
    have add : n < i + (M+1) := by
      have h := Nat.add_lt_add_right lt (M+1)
      rw [Nat.add_comm (n-(M+1)), split_index inside] at h
      exact h
    have eq := split_index (Nat.le_of_lt hi)
    have pos : i < i + (n-i) := by rw [eq]; exact hi
    have top : i + (n-i) < i + (M+1) := by rw [eq]; exact add
    exact early (n-i) (Nat.pos_of_lt_add_right pos)
      (Nat.le_of_lt_succ (Nat.lt_of_add_lt_add_left top))

#print axioms weight_lt
#print axioms last_mark
#print axioms marked_bounds
#print axioms column_bounds
#print axioms row_bounds

end PrimeSieve.EndpointSpectrum
