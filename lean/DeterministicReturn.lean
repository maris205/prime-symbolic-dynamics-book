import Init

/-!
A mixed-radix digit reversal with a cyclic shift on each digit.
The first layer reads the least significant digit of n. That digit becomes
the most significant digit of the cell number. This file uses finite lists
of arbitrary positive bases. For the separate direct CRT encoding,
the modular inverse data at each merge are explicit hypotheses.
-/

namespace PrimeSieve.DeterministicReturn

structure Layer where
  base : Nat
  shift : Nat
  positive : 0 < base

def period : List Layer → Nat
  | [] => 1
  | a :: xs => a.base * period xs

theorem period_pos (xs : List Layer) : 0 < period xs := by
  induction xs with
  | nil => exact Nat.zero_lt_succ 0
  | cons a xs ih => exact Nat.mul_pos a.positive ih

def digit (a : Layer) (n : Nat) := (n + a.shift) % a.base

/-- The normalized cell is [cell / period, (cell + 1) / period). -/
def cell : List Layer → Nat → Nat
  | [], _ => 0
  | a :: xs, n => period xs * digit a n + cell xs (n / a.base)

private theorem unshift (a : Layer) (m : Nat) :
    digit a ((m + (a.base - a.shift % a.base)) % a.base) = m % a.base := by
  unfold digit
  rw [Nat.mod_add_mod, ← Nat.add_mod_mod _ a.shift a.base, Nat.add_assoc,
    Nat.sub_add_cancel (Nat.le_of_lt (Nat.mod_lt a.shift a.positive)), Nat.add_mod_right]

theorem digit_eq_iff (a : Layer) (m n : Nat) :
    digit a m = digit a n ↔ m % a.base = n % a.base := by
  have cancel (z : Nat) :
      (digit a z + (a.base - a.shift % a.base)) % a.base = z % a.base := by
    unfold digit
    rw [← Nat.add_mod_mod z a.shift a.base, Nat.mod_add_mod, Nat.add_assoc,
      Nat.add_sub_of_le (Nat.le_of_lt (Nat.mod_lt a.shift a.positive)), Nat.add_mod_right]
  constructor
  · intro h
    rw [← cancel m, h, cancel]
  · intro h
    unfold digit
    rw [← Nat.mod_add_mod m, ← Nat.mod_add_mod n, h]

private theorem pack_lt {b p x y : Nat} (hx : x < b) (hy : y < p) :
    p * x + y < b * p := by
  have h : p * x + y < p * (x+1) := by
    rw [Nat.mul_succ]
    exact Nat.add_lt_add_left hy _
  rw [Nat.mul_comm b]
  exact Nat.lt_of_lt_of_le h (Nat.mul_le_mul_left p hx)

theorem cell_lt (xs : List Layer) (n : Nat) : cell xs n < period xs := by
  induction xs generalizing n with
  | nil => exact Nat.zero_lt_succ 0
  | cons a xs ih =>
    exact pack_lt (Nat.mod_lt _ a.positive) (ih _)

theorem period_append (xs ys : List Layer) :
    period (xs ++ ys) = period xs * period ys := by
  induction xs with
  | nil => simp [period]
  | cons a xs ih => rw [List.cons_append, period, ih, period, Nat.mul_assoc]

/-- Exact subdivision on appending a block of further layers. -/
theorem cell_append (xs ys : List Layer) (n : Nat) :
    cell (xs ++ ys) n = period ys * cell xs n + cell ys (n / period xs) := by
  induction xs generalizing n with
  | nil => simp [cell, period]
  | cons a xs ih =>
    rw [List.cons_append, cell, period_append, ih, cell, period, Nat.div_div_eq_div_mul,
        Nat.mul_add, Nat.mul_comm (period xs) (period ys), Nat.mul_assoc, Nat.add_assoc]

theorem prefix_cell (xs ys : List Layer) (n : Nat) :
    cell (xs ++ ys) n / period ys = cell xs n := by
  rw [cell_append, Nat.mul_add_div (period_pos _), Nat.div_eq_of_lt (cell_lt _ _),
      Nat.add_zero]

/-- Equality of reversed cells is exactly equality of ordinary residues. -/
theorem cell_eq_iff (xs : List Layer) (m n : Nat) :
    cell xs m = cell xs n ↔ m % period xs = n % period xs := by
  induction xs generalizing m n with
  | nil => simp [period, cell, Nat.mod_one]
  | cons a xs ih =>
    have div_m (z : Nat) :
        cell (a::xs) z / period xs = digit a z := by
      rw [cell, Nat.mul_add_div (period_pos _), Nat.div_eq_of_lt (cell_lt _ _),
          Nat.add_zero]
    have rem_m (z : Nat) :
        cell (a::xs) z % period xs = cell xs (z / a.base) := by
      rw [cell, Nat.mul_add_mod, Nat.mod_eq_of_lt (cell_lt _ _)]
    constructor
    · intro h
      have hd := (digit_eq_iff a m n).mp
        (by rw [← div_m, ← div_m, h])
      have hr := (ih (m / a.base) (n / a.base)).mp
        (by rw [← rem_m, ← rem_m, h])
      rw [period]
      have reconstruct (z : Nat) :
          z % (a.base * period xs) = a.base * (z / a.base % period xs) + z % a.base := by
        have e := Nat.div_add_mod (z % (a.base * period xs)) a.base
        rw [Nat.mod_mul_right_div_self, Nat.mod_mul_right_mod] at e
        exact e.symm
      rw [reconstruct m, reconstruct n, hd, hr]
    · intro h
      rw [period] at h
      have hd := (digit_eq_iff a m n).mpr
        (by rw [← Nat.mod_mul_right_mod m _ (period xs), h, Nat.mod_mul_right_mod])
      have hr := (ih (m / a.base) (n / a.base)).mpr
        (by rw [← Nat.mod_mul_right_div_self, h, Nat.mod_mul_right_div_self])
      rw [cell, cell, hd, hr]

theorem cell_onto (xs : List Layer) (j : Nat) (hj : j < period xs) :
    ∃ r, r < period xs ∧ cell xs r = j := by
  induction xs generalizing j with
  | nil =>
    rw [period] at hj
    exact ⟨0, Nat.zero_lt_succ 0, (show 0 = j by omega)⟩
  | cons a xs ih =>
    rw [period] at hj
    have hi : j / period xs < a.base := (Nat.div_lt_iff_lt_mul (period_pos xs)).mpr hj
    obtain ⟨r, hr, he⟩ := ih (j % period xs) (Nat.mod_lt _ (period_pos xs))
    let u := (j / period xs + (a.base - a.shift % a.base)) % a.base
    have hu : u < a.base := Nat.mod_lt _ a.positive
    have hu' : digit a u = j / period xs := by
      exact (unshift a _).trans (Nat.mod_eq_of_lt hi)
    refine ⟨a.base * r + u, ?_, ?_⟩
    · rw [period, Nat.mul_comm a.base (period xs)]
      exact pack_lt hr hu
    · have hd : digit a (a.base * r + u) = digit a u :=
        (digit_eq_iff a _ _).mpr (Nat.mul_add_mod _ _ _)
      rw [cell, hd, hu', Nat.mul_add_div a.positive, Nat.div_eq_of_lt hu, Nat.add_zero, he]
      exact Nat.div_add_mod _ _

theorem periodic (xs : List Layer) (n k : Nat) :
    cell xs (n + period xs * k) = cell xs n :=
  (cell_eq_iff xs _ _).mpr (Nat.add_mul_mod_self_left _ _ _)

/-!
Direct residue variant. Every layer reads n itself, not a quotient.
The hypothesis records modular inverses for CRT merging. No such
hypothesis is used by the mixed-radix results above.
-/

def crtCell : List Layer → Nat → Nat
  | [], _ => 0
  | a :: xs, n => period xs * digit a n + crtCell xs n

def hasInverses : List Layer → Prop
  | [] => True
  | a :: xs =>
      (∃ t, a.base * t % period xs = 1 % period xs) ∧ hasInverses xs

theorem crtCell_lt (xs : List Layer) (n : Nat) : crtCell xs n < period xs := by
  induction xs with
  | nil => exact Nat.zero_lt_succ 0
  | cons a xs ih => exact pack_lt (Nat.mod_lt _ a.positive) ih

theorem crtCell_append (xs ys : List Layer) (n : Nat) :
    crtCell (xs ++ ys) n = period ys * crtCell xs n + crtCell ys n := by
  induction xs with
  | nil => simp [crtCell, period]
  | cons a xs ih =>
    rw [List.cons_append, crtCell, period_append, ih, crtCell,
        Nat.mul_add, Nat.mul_comm (period xs) (period ys), Nat.mul_assoc, Nat.add_assoc]

theorem crt_prefix (xs ys : List Layer) (n : Nat) :
    crtCell (xs ++ ys) n / period ys = crtCell xs n := by
  rw [crtCell_append, Nat.mul_add_div (period_pos _),
      Nat.div_eq_of_lt (crtCell_lt _ _), Nat.add_zero]

private theorem inverse_mul {b t p : Nat} (inv : b*t % p = 1 % p) (z : Nat) :
    (b * (t * z)) % p = z % p := by
  rw [← Nat.mul_assoc, Nat.mul_mod, inv, ← Nat.mul_mod, Nat.one_mul]

private theorem merge_eq {b t p : Nat} (hp : 0 < p) (inv : b*t % p = 1 % p)
    {m n : Nat} (hb : m % b = n % b) (hr : m % p = n % p) :
    m % (b*p) = n % (b*p) := by
  have h : (b*(m/b)) % p = (b*(n/b)) % p := by
    apply (digit_eq_iff ⟨p, m % b, hp⟩ _ _).mp
    change (b*(m/b) + m % b) % p = (b*(n/b) + m % b) % p
    rw [Nat.div_add_mod, hb, Nat.div_add_mod, hr]
  have h' : m/b % p = n/b % p := by
    rw [← inverse_mul inv (m/b), ← inverse_mul inv (n/b),
        Nat.mul_left_comm b t (m/b), Nat.mul_left_comm b t (n/b),
        Nat.mul_mod t (b*(m/b)), Nat.mul_mod t (b*(n/b)), h]
  have reconstruct (z : Nat) :
      z % (b*p) = b * (z / b % p) + z % b := by
    have e := Nat.div_add_mod (z % (b*p)) b
    rw [Nat.mod_mul_right_div_self, Nat.mod_mul_right_mod] at e
    exact e.symm
  rw [reconstruct m, reconstruct n, hb, h']

private theorem merge_onto {b t p : Nat} (hb : 0 < b) (hp : 0 < p)
    (inv : b*t % p = 1 % p) {i j : Nat} (hi : i < b) (hj : j < p) :
    ∃ z, z < b*p ∧ z % b = i ∧ z % p = j := by
  let w := j + (p - i % p)
  let z := b * (t * w) + i
  refine ⟨z % (b*p), Nat.mod_lt _ (Nat.mul_pos hb hp), ?_, ?_⟩
  · rw [Nat.mod_mul_right_mod, Nat.mul_add_mod, Nat.mod_eq_of_lt hi]
  · rw [Nat.mod_mul_left_mod]
    change (b * (t * w) + i) % p = j
    rw [← Nat.mod_add_mod, inverse_mul inv]
    exact (unshift ⟨p, i, hp⟩ j).trans (Nat.mod_eq_of_lt hj)

theorem crtCell_eq_iff (xs : List Layer) (ok : hasInverses xs) (m n : Nat) :
    crtCell xs m = crtCell xs n ↔ m % period xs = n % period xs := by
  induction xs with
  | nil => simp [period, crtCell, Nat.mod_one]
  | cons a xs ih =>
    obtain ⟨⟨t, inv⟩, tail⟩ := ok
    have head_d (z : Nat) :
        crtCell (a::xs) z / period xs = digit a z := by
      rw [crtCell, Nat.mul_add_div (period_pos _), Nat.div_eq_of_lt (crtCell_lt _ _),
          Nat.add_zero]
    have rem_d (z : Nat) :
        crtCell (a::xs) z % period xs = crtCell xs z := by
      rw [crtCell, Nat.mul_add_mod, Nat.mod_eq_of_lt (crtCell_lt _ _)]
    constructor
    · intro he
      have hd := (digit_eq_iff a m n).mp (by rw [← head_d, ← head_d, he])
      have hr := (ih tail).mp (by rw [← rem_d, ← rem_d, he])
      exact merge_eq (period_pos xs) inv hd hr
    · intro he
      rw [period] at he
      have hd := (digit_eq_iff a m n).mpr
        (by rw [← Nat.mod_mul_right_mod m _ (period xs), he, Nat.mod_mul_right_mod])
      have hr := (ih tail).mpr
        (by rw [← Nat.mod_mul_left_mod m a.base, he, Nat.mod_mul_left_mod])
      rw [crtCell, crtCell, hd, hr]

theorem crtCell_onto (xs : List Layer) (ok : hasInverses xs)
    (j : Nat) (hj : j < period xs) :
    ∃ r, r < period xs ∧ crtCell xs r = j := by
  induction xs generalizing j with
  | nil =>
    rw [period] at hj
    exact ⟨0, Nat.zero_lt_succ 0, (show 0 = j by omega)⟩
  | cons a xs ih =>
    obtain ⟨⟨t, inv⟩, tail⟩ := ok
    rw [period] at hj
    have hi : j / period xs < a.base := (Nat.div_lt_iff_lt_mul (period_pos xs)).mpr hj
    obtain ⟨r, hr, he⟩ := ih tail (j % period xs) (Nat.mod_lt _ (period_pos xs))
    let u := (j / period xs + (a.base - a.shift % a.base)) % a.base
    have hu : u < a.base := Nat.mod_lt _ a.positive
    have hu' : digit a u = j / period xs := (unshift a _).trans (Nat.mod_eq_of_lt hi)
    obtain ⟨z, hz, h₁, h₂⟩ := merge_onto a.positive (period_pos xs) inv hu hr
    refine ⟨z, hz, ?_⟩
    have hd : digit a z = digit a u :=
      (digit_eq_iff a _ _).mpr (h₁.trans (Nat.mod_eq_of_lt hu).symm)
    have htail : crtCell xs z = crtCell xs r :=
      (crtCell_eq_iff xs tail _ _).mpr (h₂.trans (Nat.mod_eq_of_lt hr).symm)
    rw [crtCell, hd, hu', htail, he]
    exact Nat.div_add_mod _ _

/-! A sliding window may begin at any nonnegative index. -/

def visits (f : Nat → Nat) (start j : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => visits f start j n + if f (start+n) = j then 1 else 0

private structure Cycle (f : Nat → Nat) (p : Nat) : Prop where
  positive : 0 < p
  same : ∀ m n, f m = f n ↔ m % p = n % p
  onto : ∀ j, j < p → ∃ r, r < p ∧ f r = j

section Counting

variable {f : Nat → Nat} {p : Nat}

private theorem Cycle.offset (c : Cycle f p) (start j : Nat) (hj : j < p) :
    ∃ r, r < p ∧ f (start+r) = j ∧
      ∀ i, f (start+i) = j ↔ i % p = r := by
  obtain ⟨u, hu, he⟩ := c.onto j hj
  let a : Layer := ⟨p, start, c.positive⟩
  let r := (u + (a.base - a.shift % a.base)) % a.base
  have hr : r < p := Nat.mod_lt _ a.positive
  have hd : digit a r = u := (unshift a u).trans (Nat.mod_eq_of_lt hu)
  have hit : f (start+r) = j := by
    rw [← he, c.same, Nat.add_comm start, Nat.mod_eq_of_lt hu]
    exact hd
  refine ⟨r, hr, hit, fun i => ?_⟩
  rw [← hit, c.same, Nat.add_comm start i, Nat.add_comm start r]
  exact (digit_eq_iff a i r).trans (by rw [show r % a.base = r from Nat.mod_eq_of_lt hr])

private theorem visits_add (f : Nat → Nat) (start j m n : Nat) :
    visits f start j (m+n) =
      visits f start j m + visits f (start+m) j n := by
  induction n with
  | zero => simp [visits]
  | succ n ih => rw [← Nat.add_assoc, visits, ih, visits, Nat.add_assoc, Nat.add_assoc start]

private theorem visits_partial (start j r : Nat)
    (hit : ∀ i, f (start+i) = j ↔ i % p = r)
    (n : Nat) (hn : n ≤ p) :
    visits f start j n = if r < n then 1 else 0 := by
  induction n with
  | zero => rw [visits, if_neg (by omega)]
  | succ n ih =>
    have hn' : n < p := hn
    rw [visits, ih (Nat.le_of_lt hn')]
    simp only [hit n, Nat.mod_eq_of_lt hn']
    split <;> split <;> split <;> omega

private theorem Cycle.blocks (c : Cycle f p) (start j : Nat) (hj : j < p)
    (k : Nat) : visits f start j (p * k) = k := by
  induction k with
  | zero => simp [visits]
  | succ k ih =>
    rw [Nat.mul_succ, visits_add, ih]
    obtain ⟨r, hr, _, hit⟩ := c.offset (start + p * k) j hj
    rw [visits_partial _ _ _ hit _ (Nat.le_refl _), if_pos hr]

private theorem Cycle.exact (c : Cycle f p) (start j : Nat) (hj : j < p) :
    ∃ r, r < p ∧ ∀ n, visits f start j n =
      n / p + if r < n % p then 1 else 0 := by
  obtain ⟨r, hr, _, hit⟩ := c.offset start j hj
  refine ⟨r, hr, fun n => ?_⟩
  have h := visits_add f start j (n % p) (p * (n / p))
  rw [Nat.mod_add_div, c.blocks _ _ hj,
      visits_partial _ _ _ hit _ (Nat.le_of_lt (Nat.mod_lt n c.positive)),
      Nat.add_comm] at h
  exact h

end Counting

private theorem mixedCycle (xs : List Layer) : Cycle (cell xs) (period xs) :=
  ⟨period_pos xs, cell_eq_iff xs, cell_onto xs⟩

private theorem crtCycle (xs : List Layer) (ok : hasInverses xs) :
    Cycle (crtCell xs) (period xs) :=
  ⟨period_pos xs, crtCell_eq_iff xs ok, crtCell_onto xs ok⟩

/-- Exactly one visit per complete period, including shifted periods. -/
theorem one_visit (xs : List Layer) (start j : Nat) (hj : j < period xs) :
    ∃ r, r < period xs ∧ cell xs (start+r) = j ∧
      ∀ i, cell xs (start+i) = j ↔ i % period xs = r :=
  (mixedCycle xs).offset start j hj

theorem crt_one_visit (xs : List Layer) (ok : hasInverses xs)
    (start j : Nat) (hj : j < period xs) :
    ∃ r, r < period xs ∧ crtCell xs (start+r) = j ∧
      ∀ i, crtCell xs (start+i) = j ↔ i % period xs = r :=
  (crtCycle xs ok).offset start j hj

/-- A single offset r works for every length n of the window. -/
theorem visits_exact (xs : List Layer) (start j : Nat) (hj : j < period xs) :
    ∃ r, r < period xs ∧ ∀ n, visits (cell xs) start j n =
      n / period xs + if r < n % period xs then 1 else 0 :=
  (mixedCycle xs).exact start j hj

theorem crt_visits_exact (xs : List Layer) (ok : hasInverses xs)
    (start j : Nat) (hj : j < period xs) :
    ∃ r, r < period xs ∧ ∀ n, visits (crtCell xs) start j n =
      n / period xs + if r < n % period xs then 1 else 0 :=
  (crtCycle xs ok).exact start j hj

theorem visits_bound (xs : List Layer) (start j : Nat) (hj : j < period xs) (n : Nat) :
    n / period xs ≤ visits (cell xs) start j n ∧
    visits (cell xs) start j n ≤ n / period xs + 1 := by
  obtain ⟨_, _, h⟩ := visits_exact xs start j hj
  rw [h]
  split <;> omega

theorem crt_visits_bound (xs : List Layer) (ok : hasInverses xs)
    (start j : Nat) (hj : j < period xs) (n : Nat) :
    n / period xs ≤ visits (crtCell xs) start j n ∧
    visits (crtCell xs) start j n ≤ n / period xs + 1 := by
  obtain ⟨_, _, h⟩ := crt_visits_exact xs ok start j hj
  rw [h]
  split <;> omega

/-- The inverse data for bases 3,5,7 are independent of the chosen shifts. -/
theorem layers_3_5_7 (a b c : Nat) :
    hasInverses [⟨3,a,by decide⟩, ⟨5,b,by decide⟩, ⟨7,c,by decide⟩] := by
  exact ⟨⟨12, rfl⟩, ⟨3, rfl⟩, ⟨0, rfl⟩, trivial⟩

#print axioms digit_eq_iff
#print axioms cell_lt
#print axioms cell_append
#print axioms prefix_cell
#print axioms cell_eq_iff
#print axioms cell_onto
#print axioms periodic
#print axioms crtCell_lt
#print axioms crtCell_append
#print axioms crt_prefix
#print axioms crtCell_eq_iff
#print axioms crtCell_onto
#print axioms one_visit
#print axioms crt_one_visit
#print axioms visits_exact
#print axioms crt_visits_exact
#print axioms visits_bound
#print axioms crt_visits_bound
#print axioms layers_3_5_7

end PrimeSieve.DeterministicReturn
