import Init

/-!
Finite identities for the sieve-driven return. A physical direction belongs
to a group of three addresses, one source and two targets. The geometric
map acts on chart coordinates. Copying the direction is a separate rule.
-/

namespace PrimeSieve.SieveAlignment

/-! Multiplicities on a complete 3,5 wheel. -/

def hits (a b x : Nat) : Nat :=
  (if x%3 = a then 1 else 0) + (if x%5 = b then 1 else 0)

def frequency (a b start c : Nat) : Nat :=
  ((List.range 15).filter fun i => hits a b (start + 2*i) == c).length

def weights (a b start : Nat) : Nat × Nat × Nat :=
  (frequency a b start 0, frequency a b start 1, frequency a b start 2)

set_option maxRecDepth 4096 in
private theorem base :
    ∀ a : Fin 3, ∀ b : Fin 5, weights a.val b.val 0 = (8,6,1) := by decide

/-- The step is two. The starting integer can be any label 2(M+u)-1. -/
theorem wheel (a : Fin 3) (b : Fin 5) (s : Nat) :
    weights a.val b.val s = (8,6,1) := by
  let x : Fin 3 := ⟨(a.val+3-s%3)%3, Nat.mod_lt _ (by decide)⟩
  let y : Fin 5 := ⟨(b.val+5-s%5)%5, Nat.mod_lt _ (by decide)⟩
  have eq (i : Nat) : hits a.val b.val (s+2*i) = hits x.val y.val (0+2*i) := by
    have h3 : (s+2*i)%3 = a.val ↔ (0+2*i)%3 = x.val := by dsimp [x]; omega
    have h5 : (s+2*i)%5 = b.val ↔ (0+2*i)%5 = y.val := by dsimp [y]; omega
    simp only [hits, h3, h5]
  apply Eq.trans _ (base x y)
  simp only [weights, frequency, eq]

theorem weight_period (a : Fin 3) (b : Fin 5) (M u : Nat) (h : 0 < M) :
    hits a.val b.val (2*(M+(u+15))-1) = hits a.val b.val (2*(M+u)-1) := by
  have e (m : Nat) (hm : m = 3 ∨ m = 5) :
      (2*(M+(u+15))-1) % m = (2*(M+u)-1) % m := by rcases hm with rfl|rfl <;> omega
  simp only [hits, e 3 (Or.inl rfl), e 5 (Or.inr rfl)]

/-! Position and angle charts for the two active cells of a four-cell strip. -/

variable {N D : Nat}

def previous (h : 0 < N) (s : Fin 2) (i : Fin N) : Fin N :=
  ⟨(i.val + (N-s.val)) % N, Nat.mod_lt _ h⟩

def following (h : 0 < N) (s : Fin 2) (i : Fin N) : Fin N :=
  ⟨(i.val + s.val) % N, Nat.mod_lt _ h⟩

theorem position_inverse (h : 0 < N) (s : Fin 2) (i : Fin N) :
    following h s (previous h s i) = i ∧ previous h s (following h s i) = i := by
  constructor
  · apply Fin.ext
    change ((i.val + (N-s.val))%N + s.val)%N = i.val
    rw [Nat.mod_add_mod, show i.val + (N-s.val) + s.val = i.val + N by omega,
        Nat.add_mod_right, Nat.mod_eq_of_lt i.isLt]
  · apply Fin.ext
    change ((i.val + s.val)%N + (N-s.val))%N = i.val
    rw [Nat.mod_add_mod, show i.val + s.val + (N-s.val) = i.val + N by omega,
        Nat.add_mod_right, Nat.mod_eq_of_lt i.isLt]

/-- In cell 0 the half index is horizontal. In cell 1 it is vertical.
    The last two entries are local coordinates within the half-cell. -/
abbrev Grid (D N : Nat) (P : Type) := Fin D × Fin N × Fin 4 × Fin 2 × P × P

def baker {P : Type} (h : 0 < N) (shift : Fin D → Fin 2) (z : Grid D N P) :
    Grid D N P :=
  let (u,i,c,w) := z
  if c.val = 0 then (u, previous h (shift u) i, ⟨1,by decide⟩, w)
  else if c.val = 1 then (u, following h (shift u) i, ⟨0,by decide⟩, w)
  else z

theorem baker_inverse {P : Type} (h : 0 < N) (shift : Fin D → Fin 2)
    (z : Grid D N P) : baker h shift (baker h shift z) = z := by
  rcases z with ⟨u,i,c,w⟩
  by_cases h0 : c.val = 0
  · have e : c = ⟨0,by decide⟩ := Fin.ext h0
    subst c
    simp [baker, (position_inverse h (shift u) i).1]
  by_cases h1 : c.val = 1
  · have e : c = ⟨1,by decide⟩ := Fin.ext h1
    subst c
    simp [baker, (position_inverse h (shift u) i).2]
  simp [baker,h0,h1]

/-! Dyadic labels of the physical gates. -/

def dest (u : Nat) (j : Fin 2) : Nat := 8*u+2+j.val

theorem angular_labels (u w : Nat) (j : Fin 2) :
    dest u j / 2 = 4*u+1 ∧ dest u j / 2 ≠ 4*w ∧ dest u j ≠ 4*w ∧
    dest u j / 8 = u ∧ dest u j % 2 = j.val := by
  unfold dest
  omega

theorem destination_unique (h : 0 < N) (shift : Nat → Fin 2)
    (i l : Fin N) (u w : Nat) (j k : Fin 2)
    (hp : previous h (shift u) i = previous h (shift w) l)
    (ha : dest u j = dest w k) : i = l ∧ u = w ∧ j = k := by
  unfold dest at ha
  have eq : u = w := by omega
  subst w
  have t := congrArg (following h (shift u)) hp
  rw [(position_inverse _ _ i).1, (position_inverse _ _ l).1] at t
  exact ⟨t, rfl, Fin.ext (by omega)⟩

/-- Angular words are read from the root. The patterns are 00 and 01j.
    The index t is the start of that pattern. -/
abbrev Path := Nat → Bool

def Contact (x y : Path) (t : Nat) : Prop :=
  (∀ n, n < t → x n = y n) ∧ x t = false ∧ y t = false ∧
  (x (t+1) ≠ y (t+1) ∨
   (x (t+1) = true ∧ y (t+1) = true ∧ x (t+2) ≠ y (t+2)))

def Split (x y : Path) (r : Nat) : Prop :=
  (∀ n, n < r → x n = y n) ∧ x r ≠ y r

private theorem decode {x y : Path} {t : Nat} (h : Contact x y t) :
    ∃ r, Split x y r ∧ t = (if x (r-1) then r-2 else r-1) := by
  rcases h with ⟨early,hx,hy,ne|⟨a,b,ne⟩⟩
  · refine ⟨t+1, ⟨?_,ne⟩, ?_⟩
    · intro n hn
      by_cases eq : n = t
      · simp [eq,hx,hy]
      exact early n (by omega)
    · simp [hx]
  · refine ⟨t+2, ⟨?_,ne⟩, ?_⟩
    · intro n hn
      by_cases eq : n = t
      · simp [eq,hx,hy]
      by_cases f : n = t+1
      · simp [f,a,b]
      exact early n (by omega)
    · rw [show t+2-1 = t+1 by omega, a]
      simp

theorem no_self (x : Path) (t : Nat) : ¬ Contact x x t := by
  intro h
  obtain ⟨_,⟨_,ne⟩,_⟩ := decode h
  exact ne rfl

/-- The first differing bit and its predecessor determine the group depth
    for a cross-layer pair or for a pair of target siblings. -/
theorem contact_unique {x y : Path} {s t : Nat}
    (a : Contact x y s) (b : Contact x y t) : s = t := by
  obtain ⟨i,hi,ei⟩ := decode a
  obtain ⟨j,hj,ej⟩ := decode b
  by_cases p : i < j
  · exact (hi.2 (hj.1 _ p)).elim
  by_cases q : j < i
  · exact (hj.2 (hi.1 _ q)).elim
  have r : i = j := by omega
  rw [ei,ej,r]

/-! A free intermediate address at any fixed delay k. -/

def bitAt (a n : Nat) := (a / 2^n) % 2

/-- The s-th ancestor cannot be a source (even) or any of the 2^k
    targets, which all have an odd ancestor k levels up. -/
theorem free_address {a s k : Nat} (lo : bitAt a s = 1) (hi : bitAt a (s+k) = 0) :
    (∀ u : Nat, a / 2^s ≠ 2*u) ∧
    ∀ b j : Nat, b%2 = 1 → j < 2^k → a / 2^s ≠ 2^k*b + j := by
  unfold bitAt at *
  constructor
  · intro u
    omega
  intro b j odd small eq
  rw [Nat.pow_add, ← Nat.div_div_eq_div_mul, eq,
      Nat.mul_add_div (Nat.two_pow_pos k), Nat.div_eq_of_lt small, Nat.add_zero, odd] at hi
  contradiction

#print axioms wheel
#print axioms weight_period
#print axioms position_inverse
#print axioms baker_inverse
#print axioms angular_labels
#print axioms destination_unique
#print axioms no_self
#print axioms contact_unique
#print axioms free_address

end PrimeSieve.SieveAlignment
