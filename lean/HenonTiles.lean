import Init

/-!
Reversible integer returns and the local exclusion argument for aligned tiles.
The kick may be rounded in any deterministic way before using this file.
No statement here identifies finite lattice cycles with continuous orbits.
-/

namespace PrimeSieve.HenonTiles

abbrev Cell (q : Int) := {i : Int // 0 ≤ i + q/2 ∧ i + q/2 < q}
abbrev Tile (q : Int) := Cell q × Cell q

section
variable {q : Int} (hq : 0 < q)

def center (x : Int) : Cell q :=
  ⟨(x + q/2) % q - q/2, by
    have := Int.emod_nonneg (x + q/2) (show q ≠ 0 by omega)
    have := Int.emod_lt_of_pos (x + q/2) hq
    omega⟩

theorem center_cell (i : Cell q) : center hq i.val = i := by
  apply Subtype.eq
  change (i.val + q/2) % q - q/2 = i.val
  rw [Int.emod_eq_of_lt i.property.1 i.property.2]
  omega

theorem center_mod (x : Int) : (center hq x).val % q = x % q := by
  change ((x + q/2) % q - q/2) % q = x % q
  rw [Int.sub_emod, Int.emod_emod, ← Int.sub_emod, Int.add_sub_cancel]

theorem center_congr {x y : Int} (he : x % q = y % q) :
    center hq x = center hq y := by
  apply Subtype.eq
  change (x + q/2) % q - q/2 = (y + q/2) % q - q/2
  rw [Int.add_emod x, Int.add_emod y, he]

def reflect (g : Int) (j : Cell q) := center hq (g - j.val)

theorem reflect_twice (g : Int) (j : Cell q) :
    reflect hq g (reflect hq g j) = j := by
  unfold reflect
  apply Eq.trans _ (center_cell hq j)
  apply center_congr
  rw [Int.sub_emod, center_mod, ← Int.sub_emod,
      show g - (g - j.val) = j.val by omega]

def swap (p : Tile q) : Tile q := (p.2, p.1)

def henon (G : Int → Int) (p : Tile q) : Tile q :=
  (reflect hq (G p.1.val) p.2, p.1)

def backward (G : Int → Int) (p : Tile q) : Tile q :=
  swap (henon hq G (swap p))

/-- R H R is a two-sided inverse, including at the centered seam. -/
theorem henon_inverse (G : Int → Int) (p : Tile q) :
    backward hq G (henon hq G p) = p ∧ henon hq G (backward hq G p) = p := by
  cases p
  simp only [backward, henon, swap, reflect_twice, and_self]

def cat (p : Tile q) : Tile q :=
  let u := center hq (p.1.val + p.2.val)
  (u, center hq (u.val + p.2.val))

def catBack (p : Tile q) : Tile q :=
  let j := center hq (p.2.val - p.1.val)
  (center hq (p.1.val - j.val), j)

theorem cat_formula (i j : Cell q) :
    cat hq (i,j) = (center hq (i.val+j.val), center hq (i.val+2*j.val)) := by
  simp only [cat, Prod.mk.injEq, true_and]
  apply center_congr
  rw [Int.add_emod, center_mod, ← Int.add_emod,
      show i.val+j.val+j.val = i.val+2*j.val by omega]

private theorem undo_add (x y : Cell q) :
    center hq ((center hq (x.val+y.val)).val - x.val) = y := by
  apply Eq.trans _ (center_cell hq y)
  apply center_congr
  rw [Int.sub_emod, center_mod, ← Int.sub_emod, show x.val+y.val-x.val = y.val by omega]

private theorem undo_sub (x y : Cell q) :
    center hq (x.val + (center hq (y.val-x.val)).val) = y := by
  apply Eq.trans _ (center_cell hq y)
  apply center_congr
  rw [Int.add_emod, center_mod, ← Int.add_emod, show x.val+(y.val-x.val) = y.val by omega]

theorem cat_inverse (p : Tile q) :
    catBack hq (cat hq p) = p ∧ cat hq (catBack hq p) = p := by
  rcases p with ⟨i,j⟩
  constructor
  · simp only [catBack, cat, undo_add]
    rw [Int.add_comm i.val j.val, undo_add]
  · simp only [catBack, cat]
    rw [Int.add_comm (center hq _).val (center hq _).val, undo_sub, undo_sub]

end

/-- The linear map preserves the alternating area form before reduction. -/
theorem lifted_area (i j k l : Int) :
    (i+j)*(k+2*l) - (k+l)*(i+2*j) = i*l - k*j := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_left_comm _ 2,
             Int.mul_comm k i, Int.mul_comm l i, Int.mul_comm l j, Int.mul_comm j k]
  omega

section
variable (A : Nat → Nat → Nat) (T : Nat)

/-- A t n is row n's angular rank after t binary refinements in a top
    block of length 2^T. Rows are numbered from zero within that block. -/
def Refines :=
  ∀ t, t < T → ∀ n, n < 2^T → A (t+1) n / 2 = A t n

/-- Two paired rows go to distinct children, regardless of orientation. -/
def Separates :=
  ∀ t, t < T → ∀ m n, m < 2^T → n < 2^T →
    m / 2^(t+1) = n / 2^(t+1) → m / 2^t ≠ n / 2^t →
    A t m = A t n → A (t+1) m ≠ A (t+1) n

/-- At level k each rank occurs at most once per aligned block of 2^k rows. -/
theorem unique_at (step : Refines A T) (split : Separates A T)
    {m n : Nat} (hm : m < 2^T) (hn : n < 2^T) {k : Nat} (hk : k ≤ T)
    (pos : m / 2^k = n / 2^k) (ang : A k m = A k n) : m = n := by
  induction k with
  | zero => simpa using pos
  | succ k ih =>
    have same : A k m = A k n := by
      rw [← step k hk m hm, ← step k hk n hn, ang]
    by_cases half : m / 2^k = n / 2^k
    · exact ih (by omega) half same
    · exact False.elim (split k hk m n hm hn pos half same ang)

/-- The aligned tile of 2^h angular parents is an earlier angular prefix. -/
theorem tile_prefix (step : Refines A T) {k h n : Nat}
    (ht : k+h ≤ T) (hn : n < 2^T) : A (k+h) n / 2^h = A k n := by
  induction h generalizing k with
  | zero => simp
  | succ h ih =>
    rw [show k+h.succ = k+1+h by omega, Nat.pow_succ,
        ← Nat.div_div_eq_div_mul, ih (by omega), step k (by omega) n hn]

/-- Rows that have merged at level r stay in the same position block. -/
theorem stay_together {m n r k : Nat}
    (merged : m / 2^r = n / 2^r) (le : r ≤ k) : m / 2^k = n / 2^k := by
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le le
  rw [Nat.pow_add, ← Nat.div_div_eq_div_mul, ← Nat.div_div_eq_div_mul, merged]

/-- For q = 2^h and layer l = k+h+1, sharing a q by q tile requires the
    first positional merger r to be within h levels of l. -/
theorem sharing_window (step : Refines A T) (split : Separates A T)
    {m n r k h : Nat} (hm : m < 2^T) (hn : n < 2^T) (ne : m ≠ n)
    (merged : m / 2^r = n / 2^r) (first : ∀ t, m / 2^t = n / 2^t → r ≤ t)
    (ht : k+h+1 ≤ T)
    (pos : m / 2^(k+h+1+h) = n / 2^(k+h+1+h))
    (ang : A (k+h) m / 2^h = A (k+h) n / 2^h) :
    k+h+1 ≤ r+h ∧ r ≤ k+h+1+h := by
  rw [tile_prefix A T step (by omega) hm, tile_prefix A T step (by omega) hn] at ang
  refine ⟨?_, first _ pos⟩
  have later : ¬ r ≤ k := fun le =>
    ne (unique_at A T step split hm hn (by omega) (stay_together merged le) ang)
  omega

/-- Middle half of an aligned subblock of width w, without round-off. -/
def Interior (w n : Nat) := w ≤ 4*(n%w) ∧ 4*(n%w) ≤ 3*w

/-- Strict distance less than w/4 in integer units. -/
def Near (w n m : Nat) := 4*n < 4*m+w ∧ 4*m < 4*n+w

theorem same_subblock {w n m : Nat} (mid : Interior w n) (dist : Near w n m) :
    m / w = n / w := by
  unfold Interior at mid
  unfold Near at dist
  have decomp := Nat.div_add_mod n w
  apply Nat.div_eq_of_lt_le
  · rw [Nat.mul_comm]
    omega
  · rw [Nat.succ_mul, Nat.mul_comm (n/w) w]
    omega

/-- For d = 2^(k+h), q = 2^h, the subblock width d/q is 2^k.
    The analytic estimate giving Near for simultaneous responses is external. -/
theorem isolated_row (step : Refines A T) (split : Separates A T)
    {m n k h : Nat} (hm : m < 2^T) (hn : n < 2^T) (ht : k+h ≤ T)
    (mid : Interior (2^k) n) (dist : Near (2^k) n m) (ne : m ≠ n) :
    A (k+h) m / 2^h ≠ A (k+h) n / 2^h := by
  rw [tile_prefix A T step ht hm, tile_prefix A T step ht hn]
  intro he
  exact ne (unique_at A T step split hm hn (by omega) (same_subblock mid dist) he)

end

#print axioms center_cell
#print axioms center_mod
#print axioms center_congr
#print axioms reflect_twice
#print axioms henon_inverse
#print axioms cat_formula
#print axioms cat_inverse
#print axioms lifted_area
#print axioms unique_at
#print axioms tile_prefix
#print axioms stay_together
#print axioms sharing_window
#print axioms same_subblock
#print axioms isolated_row

end PrimeSieve.HenonTiles
