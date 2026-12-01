import Init

namespace PrimeSieve.NaturalRefillBasin

/-- Query the first m old survivor positions in the half-open integer window. -/
def read (n H m : Nat) (xs : List Nat) : List Nat :=
  ((xs.filter fun y => decide (n ≤ y ∧ y < n + H))).take m

private theorem from_take {x : Nat} (xs : List Nat) (m : Nat) :
    x ∈ xs.take m → x ∈ xs := by
  induction xs generalizing m with
  | nil => simp
  | cons a as ih =>
    cases m with
    | zero => simp
    | succ m =>
      simp only [List.take, List.mem_cons]
      exact Or.imp id (ih m)

private theorem filter_rank (p : Nat → Bool) (pre tail : List Nat) (x m : Nat)
    (fresh : x ∉ pre) :
    x ∈ ((pre ++ x :: tail).filter p).take m ↔
      p x = true ∧ (pre.filter p).length < m := by
  by_cases hp : p x = true
  · rw [and_iff_right hp]
    induction pre generalizing m with
    | nil =>
      cases m <;> simp [hp, List.take]
    | cons y ys ih =>
      have nexy : x ≠ y := fun e => fresh (List.mem_cons.mpr (Or.inl e))
      have fresh' : x ∉ ys := fun h => fresh (List.mem_cons.mpr (Or.inr h))
      cases hy : p y with
      | false => simpa [hy] using ih m fresh'
      | true =>
        cases m with
        | zero => simp [List.take]
        | succ m =>
          simpa [List.take, hp, hy, nexy, Nat.succ_lt_succ_iff] using ih m fresh'
  · constructor
    · intro hx
      exact False.elim (hp (List.mem_filter.mp (from_take _ _ hx)).2)
    · rintro ⟨h, _⟩
      exact False.elim (hp h)

private theorem filter_all (p : Nat → Bool) (xs : List Nat)
    (h : ∀ y ∈ xs, p y = true) : xs.filter p = xs := by
  induction xs with
  | nil => rfl
  | cons y ys ih =>
    have hy := h y (List.mem_cons_self ..)
    have hs := ih (fun t ht => h t (List.mem_cons_of_mem _ ht))
    simp [hy, hs]

private theorem filter_none (p : Nat → Bool) (xs : List Nat)
    (h : ∀ y ∈ xs, p y = false) : xs.filter p = [] := by
  induction xs with
  | nil => rfl
  | cons y ys ih =>
    have hy := h y (List.mem_cons_self ..)
    have hs := ih (fun t ht => h t (List.mem_cons_of_mem _ ht))
    simp [hy, hs]

private theorem filtered_length (p : Nat → Bool) (xs : List Nat) :
    (xs.filter p).length ≤ xs.length := by
  induction xs with
  | nil => simp
  | cons y ys ih =>
    cases hy : p y <;> simp [hy] <;> omega

private theorem in_append {x : Nat} (xs ys : List Nat) :
    x ∈ xs ++ ys ↔ x ∈ xs ∨ x ∈ ys := by
  induction xs with
  | nil => simp
  | cons y zs ih => simp [ih, or_assoc]

private theorem filter_join (p : Nat → Bool) (xs ys : List Nat) :
    (xs ++ ys).filter p = xs.filter p ++ ys.filter p := by
  induction xs with
  | nil => simp
  | cons x zs ih => cases hx : p x <;> simp [hx, ih]

/-- Before the marked position x, the list contains a, then exactly
    middle.length further positions. The left boundary of the set of starts
    that read x among the first middle.length+1 positions is exclusive.
    The finite window must also reach x. -/
theorem basin_iff (before middle tail : List Nat) (a x n H : Nat)
    (ax : a < x) (old : ∀ y ∈ before, y < a)
    (inside : ∀ y ∈ middle, a < y ∧ y < x) :
    x ∈ read n H (middle.length + 1) ((before ++ a :: middle) ++ x :: tail) ↔
      a < n ∧ n ≤ x ∧ x < n + H := by
  let p := fun y => decide (n ≤ y ∧ y < n + H)
  have fresh : x ∉ before ++ a :: middle := by
    intro hx
    rcases (in_append _ _).mp hx with h | h
    · have := old _ h; omega
    · rcases List.mem_cons.mp h with h | h
      · omega
      · have := (inside _ h).2; omega
  change x ∈ (((before ++ a :: middle) ++ x :: tail).filter p).take _ ↔ _
  rw [filter_rank p _ _ _ _ fresh]
  by_cases visible : n ≤ x ∧ x < n + H
  · have px : p x = true := by simp [p, visible]
    rw [and_iff_right px, and_iff_left visible]
    by_cases afterA : a < n
    · have h0 := filter_none p before (by
        intro y hy; have := old y hy; simp [p, show ¬ n ≤ y by omega])
      have ha : p a = false := by simp [p, show ¬ n ≤ a by omega]
      simp [filter_join, h0, ha, afterA]
      have := filtered_length p middle
      omega
    · have ha : p a = true := by simp [p, show n ≤ a by omega, show a < n + H by omega]
      have h1 := filter_all p middle (by
        intro y hy; have := inside y hy
        simp [p, show n ≤ y by omega, show y < n + H by omega])
      simp [filter_join, h1, ha, afterA]
      omega
  · simp [p, visible]

/-- Intersect the start basin with the sampled starts lo ≤ n < hi, using
    natural-number subtraction also when H=0 or x+1<H. -/
theorem clipped_basin_iff (before middle tail : List Nat) (a x n H lo hi : Nat)
    (ax : a < x) (old : ∀ y ∈ before, y < a)
    (inside : ∀ y ∈ middle, a < y ∧ y < x) :
    (lo ≤ n ∧ n < hi ∧
      x ∈ read n H (middle.length + 1) ((before ++ a :: middle) ++ x :: tail)) ↔
      max lo (max (a+1) (x+1-H)) ≤ n ∧ n < min hi (x+1) := by
  rw [basin_iff _ _ _ _ _ _ _ ax old inside]
  omega

/-- Count the natural starts 0,...,N−1 at which a query succeeds. -/
def countStarts (hit : Nat → Bool) : Nat → Nat
  | 0 => 0
  | N+1 => countStarts hit N + (if hit N then 1 else 0)

private theorem count_interval (hit : Nat → Bool) (l u N : Nat)
    (test : ∀ n, hit n = true ↔ l ≤ n ∧ n < u) :
    countStarts hit N = min N u - min N l := by
  induction N with
  | zero => simp [countStarts]
  | succ N ih =>
    simp only [countStarts, ih]
    by_cases h : hit N = true
    · simp only [h, if_true]; have bounds := (test N).mp h; omega
    · simp only [h, if_false]
      have bounds : ¬ (l ≤ N ∧ N < u) := fun hn => h ((test N).mpr hn)
      omega

/-- Number of starts in [lo,hi) that see x among the first k+1 points,
    where k is the number of positions strictly between a and x.
    Truncated subtraction covers an empty intersection. -/
theorem clipped_basin_count (before middle tail : List Nat) (a x H lo hi : Nat)
    (ax : a < x) (old : ∀ y ∈ before, y < a)
    (inside : ∀ y ∈ middle, a < y ∧ y < x) :
    countStarts (fun n => decide (lo ≤ n ∧ n < hi ∧
      x ∈ read n H (middle.length+1) ((before ++ a :: middle) ++ x :: tail))) hi =
      min hi (x+1) - max lo (max (a+1) (x+1-H)) := by
  let l := max lo (max (a+1) (x+1-H))
  let u := min hi (x+1)
  calc
    _ = min hi u - min hi l := count_interval _ l u hi (by
      intro n
      simp only [decide_eq_true_eq]
      exact clipped_basin_iff before middle tail a x n H lo hi ax old inside)
    _ = _ := by dsimp [l, u]; omega

#print axioms basin_iff
#print axioms clipped_basin_iff
#print axioms clipped_basin_count

end PrimeSieve.NaturalRefillBasin
