import Init

/-!
Finite hyperbola decomposition for spectral counts. List entries are
counted with multiplicity. The abstract version uses only a decidable
pair test and two cutoffs, so it also applies to nonintegral frequencies.
No asymptotic estimate or infinite-dimensional operator is formalized.
-/
namespace PrimeSieve.ReturnCounting

variable {α β : Type}

def pairs (hit : α → β → Bool) : List α → List β → Nat
  | [], _ => 0
  | x :: xs, ys => (ys.filter (hit x)).length + pairs hit xs ys

private theorem nested (a b : α → Bool) (h : ∀ x, a x = true → b x = true)
    (xs : List α) :
    (xs.filter b).filter a = xs.filter a ∧
    (xs.filter a).filter b = xs.filter a := by
  induction xs with
  | nil => exact ⟨rfl, rfl⟩
  | cons x xs ih =>
    by_cases ha : a x = true
    · have hb := h x ha
      simp only [List.filter_cons, ha, hb, if_true, ih.1, ih.2, and_self]
    · by_cases hb : b x = true <;>
        simp only [List.filter_cons, ha, hb, if_true, if_false, ih.1, ih.2, and_self]

variable (hit : α → β → Bool) (p : α → Bool) (q : β → Bool)

/-- Every hit lies in at least one of the two strips. -/
theorem split_count (xs : List α) (ys : List β)
    (cover : ∀ x y, hit x y = true → p x = true ∨ q y = true) :
    pairs hit xs ys + pairs hit (xs.filter p) (ys.filter q) =
    pairs hit (xs.filter p) ys + pairs hit xs (ys.filter q) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    by_cases hx : p x = true
    · rw [List.filter_cons_of_pos xs hx, pairs, pairs, pairs, pairs,
          Nat.add_add_add_comm, ih, Nat.add_add_add_comm]
    · have row := (nested (hit x) q (fun y h => (cover x y h).resolve_left hx) ys).1
      rw [List.filter_cons_of_neg xs hx, pairs, pairs, row, Nat.add_assoc, ih,
          Nat.add_left_comm]

/-- Every pair in the overlap is a hit. -/
theorem full_rectangle (xs : List α) (ys : List β)
    (full : ∀ x y, p x = true → q y = true → hit x y = true) :
    pairs hit (xs.filter p) (ys.filter q) =
    (xs.filter p).length * (ys.filter q).length := by
  induction xs with
  | nil => exact (Nat.zero_mul _).symm
  | cons x xs ih =>
    by_cases hx : p x = true
    · have row := (nested q (hit x) (fun y => full x y hx) ys).2
      rw [List.filter_cons_of_pos xs hx, pairs, row, ih, List.length_cons, Nat.succ_mul,
          Nat.add_comm]
    · rw [List.filter_cons_of_neg xs hx, ih]

def below (L x : Nat) : Bool := decide (x ≤ L)
def productAtMost (T x y : Nat) : Bool := decide (x * y ≤ T)

/-- Any cutoff with T < (L+1)^2 covers all product hits. -/
theorem product_split (xs ys : List Nat) {T L : Nat} (upper : T < (L+1)*(L+1)) :
    pairs (productAtMost T) xs ys +
      pairs (productAtMost T) (xs.filter (below L)) (ys.filter (below L)) =
    pairs (productAtMost T) (xs.filter (below L)) ys +
      pairs (productAtMost T) xs (ys.filter (below L)) := by
  apply split_count
  intro x y h
  by_cases hx : x ≤ L
  · exact Or.inl (decide_eq_true hx)
  by_cases hy : y ≤ L
  · exact Or.inr (decide_eq_true hy)
  have hxy : (L+1)*(L+1) ≤ x*y :=
    Nat.mul_le_mul (Nat.succ_le_of_lt (Nat.not_le.mp hx)) (Nat.succ_le_of_lt (Nat.not_le.mp hy))
  exact False.elim ((Nat.not_le.mpr (Nat.lt_of_lt_of_le upper hxy)) (of_decide_eq_true h))

/-- At the integer square-root cut the overlap is an entire rectangle. -/
theorem hyperbola (xs ys : List Nat) {T L : Nat} (lower : L*L ≤ T)
    (upper : T < (L+1)*(L+1)) :
    pairs (productAtMost T) xs ys +
      (xs.filter (below L)).length * (ys.filter (below L)).length =
    pairs (productAtMost T) (xs.filter (below L)) ys +
      pairs (productAtMost T) xs (ys.filter (below L)) := by
  have full : ∀ x y, below L x = true → below L y = true → productAtMost T x y = true := by
    intro x y hx hy
    exact decide_eq_true (Nat.le_trans (Nat.mul_le_mul (of_decide_eq_true hx)
      (of_decide_eq_true hy)) lower)
  rw [← full_rectangle _ _ _ xs ys full, product_split xs ys upper]

#print axioms split_count
#print axioms full_rectangle
#print axioms product_split
#print axioms hyperbola

end PrimeSieve.ReturnCounting
