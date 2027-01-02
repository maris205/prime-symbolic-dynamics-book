import Init

/-!
Colour counts along a consecutive run of sectors. All sums include the
left endpoint and omit the right. A cyclic run in H sectors reduces to
the same count when L divides H. The identities are finite and exact.
-/

namespace PrimeSieve.SectorJoint

def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total f n + f n

private theorem congr_total {f g : Nat → Nat} {n : Nat}
    (he : ∀ i, i < n → f i = g i) : total f n = total g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [total, total, he n (by omega), ih (fun i hi => he i (by omega))]

private theorem split (f : Nat → Nat) (m n : Nat) :
    total f (m+n) = total f m + total (fun i => f (m+i)) n := by
  induction n with
  | zero => rw [Nat.add_zero, total.eq_1, Nat.add_zero]
  | succ n ih =>
    rw [← Nat.add_assoc, total.eq_2, ih, Nat.add_assoc, total.eq_2 _ n]

private theorem constant_sum (x n : Nat) :
    total (fun _ => x) n = n*x := by
  induction n with
  | zero => rw [total, Nat.zero_mul]
  | succ n ih => rw [total, ih, Nat.succ_mul]

private theorem one_hit (j n : Nat) :
    total (fun i => if i = j then 1 else 0) n =
      if j < n then 1 else 0 := by
  induction n with
  | zero => rw [total, if_neg (by omega)]
  | succ n ih =>
    rw [total, ih]
    split <;> split <;> split <;> omega

section Colours

variable {L H u i j : Nat}

def colour (L s i : Nat) := (s+i)%L

def inverse (L s j : Nat) := (j+(L-s%L))%L

/-- Colour j appears this many times in the run s,...,s+t-1. -/
def count (L s t j : Nat) :=
  total (fun i => if colour L s i = j then 1 else 0) t

theorem inverse_colour (s : Nat) (hi : i < L) :
    inverse L s (colour L s i) = i := by
  have hs := Nat.mod_lt s (show 0 < L by omega)
  unfold inverse colour
  rw [Nat.add_comm s i, ← Nat.add_mod_mod i s L, Nat.mod_add_mod, Nat.add_assoc,
      Nat.add_sub_of_le (Nat.le_of_lt hs), Nat.add_mod_right, Nat.mod_eq_of_lt hi]

theorem colour_inverse (s : Nat) (hj : j < L) :
    colour L s (inverse L s j) = j := by
  have hs := Nat.mod_lt s (show 0 < L by omega)
  unfold colour inverse
  rw [Nat.add_mod_mod, Nat.add_comm s, ← Nat.add_mod_mod _ s L, Nat.add_assoc,
      Nat.sub_add_cancel (Nat.le_of_lt hs), Nat.add_mod_right, Nat.mod_eq_of_lt hj]

/-- Reading a cyclic interval, possibly crossing the cut, gives the
same count when the period H is an integral number of colour periods. -/
theorem cyclic_count (s t j : Nat) (hd : L ∣ H) :
    total (fun i => if ((s+i)%H)%L = j then 1 else 0) t = count L s t j := by
  obtain ⟨d, rfl⟩ := hd
  unfold count colour
  apply congr_total
  intro i _
  rw [Nat.mod_mul_right_mod]

private theorem same_colour (s i : Nat) (hj : j < L) :
    colour L s i = colour L s j ↔ i%L = j := by
  have him : i%L < L := Nat.mod_lt _ (by omega)
  have hm : colour L s (i%L) = colour L s i := Nat.add_mod_mod s i L
  rw [← hm]
  constructor
  · intro he
    have h := congrArg (inverse L s) he
    rwa [inverse_colour s him, inverse_colour s hj] at h
  · intro he
    rw [he]

private theorem short_run (s : Nat) (hj : j < L) (hu : u ≤ L) :
    count L s u (colour L s j) = if j < u then 1 else 0 := by
  rw [← one_hit j u]
  unfold count
  apply congr_total
  intro i hi
  simp only [same_colour s i hj, Nat.mod_eq_of_lt (show i < L by omega)]

private theorem extend (L s a u j : Nat) :
    count L s (a*L+u) j = count L s (a*L) j + count L s u j := by
  unfold count
  rw [split]
  congr 1
  apply congr_total
  intro i _
  unfold colour
  rw [Nat.add_comm (a*L) i, ← Nat.add_assoc, Nat.add_mul_mod_self_right]

/-- With t = aL + u, the first u colours relative to s get one extra hit. -/
theorem relative_count (s a : Nat) (hj : j < L) (hu : u < L) :
    count L s (a*L+u) (colour L s j) = if j < u then a+1 else a := by
  have full : count L s (a*L) (colour L s j) = a := by
    induction a with
    | zero => rw [Nat.zero_mul]; rfl
    | succ a ih =>
      rw [Nat.succ_mul, extend, ih, short_run s hj (Nat.le_refl L), if_pos hj]
  rw [extend, full, short_run s hj (Nat.le_of_lt hu)]
  split <;> omega

private theorem reindex (s L : Nat) (f : Nat → Nat) :
    total (fun i => f (colour L s i)) L = total f L := by
  let g := fun i => f (i%L)
  have hs := split g s L
  rw [Nat.add_comm s L, split g L s] at hs
  have hg : (fun i => g (L+i)) = g := by
    funext i
    dsimp only [g]
    rw [Nat.add_mod_left]
  rw [hg, Nat.add_comm (total g L)] at hs
  have he := Nat.add_left_cancel hs.symm
  have h₀ : total g L = total f L := by
    apply congr_total
    intro i hi
    dsimp only [g]
    rw [Nat.mod_eq_of_lt hi]
  exact he.trans h₀

/-- The complete histogram, tested against any natural-valued function. -/
theorem histogram (s a : Nat) (hu : u < L) (f : Nat → Nat) :
    total (fun j => f (count L s (a*L+u) j)) L =
      u*f (a+1) + (L-u)*f a := by
  let g := fun j => f (count L s (a*L+u) j)
  rw [← reindex s L g]
  have hs := split (fun i => g (colour L s i)) u (L-u)
  rw [Nat.add_sub_of_le (Nat.le_of_lt hu)] at hs
  rw [hs, ← constant_sum, ← constant_sum]
  congr 1
  · apply congr_total
    intro i hi
    dsimp only [g]
    rw [relative_count s a (show i < L by omega) hu, if_pos hi]
  · apply congr_total
    intro i hi
    dsimp only [g]
    rw [relative_count s a (show u+i < L by omega) hu, if_neg (by omega)]

theorem two_counts (s a : Nat) (hu : u < L) :
    total (fun j => if count L s (a*L+u) j = a+1 then 1 else 0) L = u ∧
    total (fun j => if count L s (a*L+u) j = a then 1 else 0) L = L-u := by
  constructor
  · have he := histogram s a hu (fun x => if x = a+1 then 1 else 0)
    simpa only [if_pos rfl, if_true, if_neg (show a ≠ a+1 by omega),
      Nat.mul_one, Nat.mul_zero, Nat.add_zero] using he
  · have he := histogram s a hu (fun x => if x = a then 1 else 0)
    simpa only [if_pos rfl, if_true, if_neg (show a+1 ≠ a by omega),
      Nat.mul_one, Nat.mul_zero, Nat.zero_add] using he

private theorem square_algebra (a u v : Nat) :
    (u+v)*(u*(a+1)^2 + v*a^2) = (a*(u+v)+u)^2 + u*v := by
  simp only [Nat.pow_two, Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul,
    Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  omega

/-- An additive identity, including the equality case u=0. -/
theorem second_moment (s a : Nat) (hu : u < L) :
    L * total (fun j => (count L s (a*L+u) j)^2) L = (a*L+u)^2 + u*(L-u) := by
  have hh := histogram s a hu (fun x => x^2)
  have he := square_algebra a u (L-u)
  rw [Nat.add_sub_of_le (Nat.le_of_lt hu)] at he
  rw [hh, he]

theorem discrepancy (s a : Nat) (hu : u < L) :
    L * total (fun j => (count L s (a*L+u) j)^2) L - (a*L+u)^2 = u*(L-u) := by
  rw [second_moment s a hu, Nat.add_sub_cancel_left]

theorem remainder_formula (s t : Nat) (hl : 0 < L) :
    L * total (fun j => (count L s t j)^2) L - t^2 = (t%L)*(L-t%L) := by
  have he := discrepancy s (t/L) (Nat.mod_lt t hl)
  rwa [Nat.mul_comm (t/L) L, Nat.div_add_mod] at he

end Colours

private theorem linear_sum (n : Nat) :
    2*total (fun i => i) n + n = n^2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Nat.pow_two] at ih
    rw [total, Nat.mul_add, Nat.pow_two]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
    omega

private theorem sum_plus (f g : Nat → Nat) (n : Nat) :
    total (fun i => f i + g i) n = total f n + total g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [total, total, total, ih]
    omega

private theorem next_sum (L : Nat) :
    total (fun u => u*(L+1-u)) (L+1) =
      total (fun u => u*(L-u)) L + total (fun u => u) L + L := by
  rw [total, show L+1-L = 1 by omega, Nat.mul_one,
      ← sum_plus (fun u => u*(L-u)) (fun u => u) L]
  congr 1
  apply congr_total
  intro i hi
  rw [show L+1-i = L-i+1 by omega, Nat.mul_add, Nat.mul_one]

/-- Averaging over the possible remainders, before the final division by L. -/
theorem remainder_sum (L : Nat) :
    6*total (fun u => u*(L-u)) L = L*(L^2-1) := by
  have he : 6*total (fun u => u*(L-u)) L + L = L*(L*L) := by
    induction L with
    | zero => rfl
    | succ n ih =>
      have hl := linear_sum n
      rw [Nat.pow_two] at hl
      rw [next_sum]
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
      omega
  rw [Nat.pow_two, Nat.mul_sub_left_distrib, Nat.mul_one, ← he, Nat.add_sub_cancel]

#print axioms inverse_colour
#print axioms colour_inverse
#print axioms cyclic_count
#print axioms relative_count
#print axioms histogram
#print axioms two_counts
#print axioms second_moment
#print axioms discrepancy
#print axioms remainder_formula
#print axioms remainder_sum

end PrimeSieve.SectorJoint
