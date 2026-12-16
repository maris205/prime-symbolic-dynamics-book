import Init

/-!
Two elementary checks for finite sieve data.

* A wheel with one hole in each of two moduli has a product table. Restricting
  to the union of the hits deletes precisely the no-hit cell. The determinant
  is the covariance numerator for the two indicator functions.
* For any integer list, the signed products of distinct entries account
  exactly for the difference between the squared sum and the diagonal energy.

No implication from the first identity to cancellation in a spectral sum
is assumed. The CRT count uses explicit modular inverse data.
-/

namespace PrimeSieve.HitAnticorrelation

/-- Row and column order is hit, miss. In particular a counts double hits. -/
structure Table where
  a : Int
  b : Int
  c : Int
  d : Int

def Table.det (t : Table) := t.a * t.d - t.b * t.c

def Table.mass (t : Table) := t.a + t.b + t.c + t.d

/-- Unnormalized restriction to the event that at least one hole is hit. -/
def Table.keepHits (t : Table) : Table := { t with d := 0 }

def productTable (u v w z : Int) : Table := ⟨u*w, u*z, v*w, v*z⟩

theorem covariance_numerator (t : Table) :
    t.mass * t.a - (t.a + t.b) * (t.a + t.c) = t.det := by
  unfold Table.mass Table.det
  simp only [Int.add_mul, Int.mul_add, Int.mul_comm t.d t.a, Int.mul_comm t.c t.a]
  omega

theorem product_det (u v w z : Int) : (productTable u v w z).det = 0 := by
  have e : (u*w)*(v*z) = (u*z)*(v*w) := by ac_rfl
  simp only [Table.det, productTable, e, Int.sub_self]

theorem keep_hits (t : Table) :
    t.keepHits.a = t.a ∧ t.keepHits.b = t.b ∧ t.keepHits.c = t.c ∧
    t.keepHits.d = 0 ∧ t.keepHits.det = -(t.b * t.c) := by
  simp [Table.keepHits, Table.det]

theorem product_keep_det (u v w z : Int) :
    (productTable u v w z).keepHits.det = -((u*v)*(w*z)) := by
  rw [(keep_hits _).2.2.2.2]
  change -((u*z)*(v*w)) = -((u*v)*(w*z))
  have e : (u*z)*(v*w) = (u*v)*(w*z) := by ac_rfl
  rw [e]

def oneHole (p q : Nat) : Table := productTable 1 ((p : Int)-1) 1 ((q : Int)-1)

theorem one_hole_det (p q : Nat) :
    (oneHole p q).det = 0 ∧
    (oneHole p q).keepHits.det = -(((p : Int)-1)*((q : Int)-1)) ∧
    (oneHole p q).keepHits.a = 1 ∧
    (oneHole p q).keepHits.mass = (p : Int)+q-1 := by
  refine ⟨product_det .., ?_, rfl, ?_⟩
  · simp [oneHole, product_keep_det]
  · simp [Table.mass, Table.keepHits, oneHole, productTable]
    omega

theorem one_hole_strict {p q : Nat} (hp : 1 < p) (hq : 1 < q) :
    (oneHole p q).keepHits.det < 0 := by
  rw [(one_hole_det p q).2.1]
  exact Int.neg_neg_of_pos (Int.mul_pos (by omega) (by omega))

/-- A selection involving other holes can remove part of the miss-miss cell. -/
def Table.removeMisses (t : Table) (s : Int) : Table := { t with d := t.d - s }

theorem remove_misses_det (t : Table) (s : Int) :
    (t.removeMisses s).det = t.det - t.a * s := by
  simp only [Table.removeMisses, Table.det, Int.mul_sub]
  omega

/-- Marginal table for two distinguished one-hole coordinates on a product
    wheel. Other coordinates have T states, S of which miss every other hole.
    In the counting application 0 ≤ S ≤ T. The algebra holds for all weights. -/
def unionTable (p q : Nat) (T S : Int) : Table :=
  let u := (p : Int)-1
  let v := (q : Int)-1
  (productTable T (T*u) 1 v).removeMisses (S*(u*v))

theorem union_table_det (p q : Nat) (T S : Int) :
    (unionTable p q T S).a = T ∧
    (unionTable p q T S).det = -((T*S)*(((p : Int)-1)*((q : Int)-1))) := by
  constructor
  · simp [unionTable, Table.removeMisses, productTable]
  · simp only [unionTable, remove_misses_det, product_det]
    simp [productTable, Int.mul_assoc]

theorem union_table_strict {p q : Nat} {T S : Int}
    (hp : 1 < p) (hq : 1 < q) (hT : 0 < T) (hS : 0 < S) :
    (unionTable p q T S).det < 0 := by
  rw [(union_table_det p q T S).2]
  exact Int.neg_neg_of_pos (Int.mul_pos (Int.mul_pos hT hS) (Int.mul_pos (by omega) (by omega)))

/-! Counting on a whole wheel, with arbitrary hole residues i and j. -/

/-- Count indices n in [0, N) satisfying P. -/
def count (P : Nat → Prop) [DecidablePred P] : Nat → Nat
  | 0 => 0
  | n+1 => count P n + if P n then 1 else 0

private theorem count_residue (P : Nat → Prop) [DecidablePred P]
    (m r : Nat) (hr : r < m) (h : ∀ n, P n ↔ n % m = r) (k : Nat) :
    count P (m * k) = k := by
  have step (b n : Nat) (hn : n ≤ m) :
      count P (m*b+n) = count P (m*b) + if r < n then 1 else 0 := by
    induction n with
    | zero => simp [Nat.not_lt_zero]
    | succ n ih =>
      have hn' : n < m := hn
      rw [← Nat.add_assoc, count, ih (Nat.le_of_lt hn')]
      simp only [h, Nat.mul_add_mod, Nat.mod_eq_of_lt hn']
      split <;> split <;> split <;> omega
  induction k with
  | zero => simp [count]
  | succ k ih => rw [Nat.mul_succ, step k m (Nat.le_refl _), if_pos hr, ih]

private theorem cancel_shift {q x y s : Nat} (hq : 0 < q)
    (h : (x+s) % q = (y+s) % q) : x % q = y % q := by
  have unshift (a : Nat) : ((a+s) % q + (q - s % q)) % q = a % q := by
    rw [← Nat.add_mod_mod a s q, Nat.mod_add_mod, Nat.add_assoc,
        Nat.add_sub_of_le (Nat.le_of_lt (Nat.mod_lt s hq)), Nat.add_mod_right]
  rw [← unshift x, h, unshift]

private theorem merge_eq {p q t : Nat} (hq : 0 < q) (inv : p*t % q = 1 % q)
    {x y : Nat} (hp' : x % p = y % p) (hq' : x % q = y % q) :
    x % (p*q) = y % (p*q) := by
  have h : (p*(x/p)) % q = (p*(y/p)) % q := by
    apply cancel_shift (s := x % p) hq
    rw [Nat.div_add_mod, hp', Nat.div_add_mod, hq']
  have recover (n : Nat) : t*(p*n) % q = n % q := by
    rw [Nat.mul_left_comm, ← Nat.mul_assoc, Nat.mul_mod, inv, ← Nat.mul_mod, Nat.one_mul]
  have he : x/p % q = y/p % q := by
    rw [← recover (x/p), ← recover (y/p), Nat.mul_mod t (p*(x/p)),
        Nat.mul_mod t (p*(y/p)), h]
  have unpack (n : Nat) : n % (p*q) = p*(n/p % q) + n % p := by
    have e := Nat.div_add_mod (n % (p*q)) p
    rw [Nat.mod_mul_right_div_self, Nat.mod_mul_right_mod] at e
    exact e.symm
  rw [unpack x, unpack y, he, hp']

theorem joint_hits {p q i j t : Nat} (hi : i < p) (hj : j < q)
    (inv : p*t % q = 1 % q) (k : Nat) :
    count (fun n => n % p = i ∧ n % q = j) (p*q*k) = k := by
  let w := j + (q - i % q)
  let z := p * (t * w) + i
  have hp : 0 < p := by omega
  have hq : 0 < q := by omega
  have hi' : z % p = i := by
    dsimp only [z]
    rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hi]
  have hj' : z % q = j := by
    have hw : p * (t * w) % q = w % q := by
      rw [← Nat.mul_assoc, Nat.mul_mod, inv, ← Nat.mul_mod, Nat.one_mul]
    dsimp only [z]
    rw [← Nat.mod_add_mod, hw, Nat.mod_add_mod]
    dsimp only [w]
    rw [← Nat.add_mod_mod _ i q, Nat.add_assoc,
        Nat.sub_add_cancel (Nat.le_of_lt (Nat.mod_lt i hq)),
        Nat.add_mod_right, Nat.mod_eq_of_lt hj]
  apply count_residue _ (p*q) (z % (p*q)) (Nat.mod_lt _ (Nat.mul_pos hp hq)) _ k
  intro n
  constructor
  · intro h
    exact merge_eq hq inv (h.1.trans hi'.symm) (h.2.trans hj'.symm)
  · intro h
    constructor
    · rw [← Nat.mod_mul_right_mod n p q, h, Nat.mod_mul_right_mod, hi']
    · rw [← Nat.mod_mul_left_mod n p q, h, Nat.mod_mul_left_mod, hj']

/-- Reconstruct the four cell counts by inclusion-exclusion from the margins. -/
def wheelTable (p q i j N : Nat) : Table :=
  let a : Int := count (fun n => n % p = i ∧ n % q = j) N
  let u : Int := count (fun n => n % p = i) N
  let v : Int := count (fun n => n % q = j) N
  ⟨a, u-a, v-a, (N : Int)-u-v+a⟩

theorem wheel_table {p q i j t : Nat} (hi : i < p) (hj : j < q)
    (inv : p*t % q = 1 % q) : wheelTable p q i j (p*q) = oneHole p q := by
  have h := joint_hits hi hj inv 1
  rw [Nat.mul_one] at h
  have u := count_residue (fun n => n % p = i) p i hi (fun _ => Iff.rfl) q
  have v := count_residue (fun n => n % q = j) q j hj (fun _ => Iff.rfl) p
  rw [Nat.mul_comm q p] at v
  simp only [wheelTable, h, u, v, oneHole, productTable, Int.ofNat_mul,
             Int.one_mul, Int.mul_one]
  congr 1 <;> simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one] <;> omega

/-! Diagonal energy and cross terms. Each pair has two distinct positions,
even when the entries at those positions have equal values. -/

def total : List Int → Int
  | [] => 0
  | x :: xs => x + total xs

def energy : List Int → Int
  | [] => 0
  | x :: xs => x*x + energy xs

/-- Sum over i < j, grouping all the terms for a fixed i. -/
def cross : List Int → Int
  | [] => 0
  | x :: xs => x * total xs + cross xs

theorem square_total (xs : List Int) :
    total xs * total xs = energy xs + 2 * cross xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [total, energy, cross, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.mul_comm (total xs) x, ih]
    omega

/-- Opposite partners cancel one another and all their products with the tail. -/
theorem opposite_pair (x : Int) (xs : List Int) :
    total (x :: -x :: xs) = total xs ∧
    energy (x :: -x :: xs) = 2*(x*x) + energy xs ∧
    cross (x :: -x :: xs) = cross xs - x*x := by
  simp only [total, energy, cross, Int.mul_add, Int.neg_mul_neg, Int.mul_neg, Int.neg_mul]
  omega

/-- A pair with a mismatch r leaves exactly the single residual r in the sum
    and contributes r times the remaining total to the outside pairs. -/
theorem residual_pair (x r : Int) (xs : List Int) :
    total (x :: (r-x) :: xs) = total (r :: xs) ∧
    cross (x :: (r-x) :: xs) = x*(r-x) + cross (r :: xs) := by
  simp only [total, cross, Int.mul_add, Int.sub_mul]
  omega

theorem total_append (xs ys : List Int) :
    total (xs ++ ys) = total xs + total ys := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => rw [List.cons_append, total, ih, total, Int.add_assoc]

theorem energy_append (xs ys : List Int) :
    energy (xs ++ ys) = energy xs + energy ys := by
  induction xs with
  | nil => simp [energy]
  | cons x xs ih => rw [List.cons_append, energy, ih, energy, Int.add_assoc]

theorem cross_append (xs ys : List Int) :
    cross (xs ++ ys) = cross xs + cross ys + total xs * total ys := by
  induction xs with
  | nil => simp [cross, total]
  | cons x xs ih =>
    rw [List.cons_append, cross, total_append, ih, cross, total, Int.mul_add, Int.add_mul]
    omega

/-- Sum of the cross terms internal to each group. -/
def internal (groups : List (List Int)) := total (groups.map cross)

/-- Regrouping transfers precisely twice the internal signed sum to the
    diagonal. The remaining cross terms are products of the group totals. -/
theorem regroup (groups : List (List Int)) :
    total groups.join = total (groups.map total) ∧
    energy (groups.map total) = energy groups.join + 2 * internal groups ∧
    cross groups.join = internal groups + cross (groups.map total) := by
  induction groups with
  | nil => exact ⟨rfl, rfl, rfl⟩
  | cons xs gs ih =>
    simp only [List.join, List.map, total_append, energy_append, cross_append,
               total, energy, cross, internal, square_total xs] at *
    rw [ih.1]
    omega

/-! Positive and negative products, separated before summing. -/

def rowCost (f : Int → Int) (x : Int) : List Int → Int
  | [] => 0
  | y :: ys => f (x*y) + rowCost f x ys

def pairCost (f : Int → Int) : List Int → Int
  | [] => 0
  | x :: xs => rowCost f x xs + pairCost f xs

def pos (z : Int) := if z < 0 then 0 else z

def positive (xs : List Int) := pairCost pos xs

/-- Total magnitude of the negative products, without the factor two. -/
def negative (xs : List Int) := pairCost (fun z => pos (-z)) xs

private theorem pairCost_nonneg (f : Int → Int) (h : ∀ z, 0 ≤ f z) (xs : List Int) :
    0 ≤ pairCost f xs := by
  have row (x : Int) (ys : List Int) : 0 ≤ rowCost f x ys := by
    induction ys with
    | nil => exact Int.le_refl _
    | cons y ys ih => exact Int.add_nonneg (h _) ih
  induction xs with
  | nil => exact Int.le_refl _
  | cons x xs ih => exact Int.add_nonneg (row _ _) ih

theorem signed_masses_nonneg (xs : List Int) :
    0 ≤ positive xs ∧ 0 ≤ negative xs := by
  constructor <;> apply pairCost_nonneg <;> intro z <;> simp only [pos] <;> split <;> omega

theorem cross_split (xs : List Int) :
    cross xs = positive xs - negative xs := by
  have row (x : Int) (ys : List Int) :
      x * total ys = rowCost pos x ys - rowCost (fun z => pos (-z)) x ys := by
    induction ys with
    | nil => simp [total, rowCost]
    | cons y ys ih =>
      have split_product : x*y = pos (x*y) - pos (-(x*y)) := by
        simp only [pos]
        split <;> split <;> omega
      rw [total, Int.mul_add, ih, rowCost, rowCost]
      omega
  unfold positive negative
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [cross, row, ih, pairCost, pairCost]
    omega

/-- Exact cancellation test in integer arithmetic. For k ≥ 1, the left
    side means that the squared sum is at most 1/k of the diagonal. -/
theorem suppression_iff (xs : List Int) (k : Int) :
    k * (total xs * total xs) ≤ energy xs ↔
    (k-1)*energy xs + 2*(k*positive xs) ≤ 2*(k*negative xs) := by
  rw [square_total, cross_split, Int.mul_add, Int.mul_left_comm k 2, Int.mul_sub k,
      Int.sub_mul, Int.one_mul]
  omega

theorem negative_needed (xs : List Int) {k : Int} (hk : 1 ≤ k)
    (h : k * (total xs * total xs) ≤ energy xs) :
    (k-1)*energy xs ≤ 2*(k*negative xs) := by
  have exactBound := (suppression_iff xs k).mp h
  have hp := Int.mul_nonneg (a := k) (by omega) (signed_masses_nonneg xs).1
  omega

#print axioms covariance_numerator
#print axioms product_det
#print axioms keep_hits
#print axioms product_keep_det
#print axioms one_hole_det
#print axioms one_hole_strict
#print axioms remove_misses_det
#print axioms union_table_det
#print axioms union_table_strict
#print axioms joint_hits
#print axioms wheel_table
#print axioms square_total
#print axioms opposite_pair
#print axioms residual_pair
#print axioms total_append
#print axioms energy_append
#print axioms cross_append
#print axioms regroup
#print axioms signed_masses_nonneg
#print axioms cross_split
#print axioms suppression_iff
#print axioms negative_needed

end PrimeSieve.HitAnticorrelation
