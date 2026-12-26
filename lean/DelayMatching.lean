import Init

/-!
Finite path identities for delayed sieve directions (§12.119).

Angular strings are read from the root, starting at bit 0. The odd
target ends at bit j with the pattern 1, (j-i-1) zeros, 1; its donor
ends at bit i with 0. Unused digits after the two addresses are arbitrary.
A seed is a physical sign, after conversion from the sieve ordering.
-/

namespace PrimeSieve.DelayMatching

abbrev Path := Nat → Bool

def Code (y : Path) (i j : Nat) : Prop :=
  i < j ∧ y i = true ∧ y j = true ∧ ∀ t, i < t → t < j → y t = false

def Link (x y : Path) (i j : Nat) : Prop :=
  (∀ t, t < i → x t = y t) ∧ x i = false ∧ Code y i j

variable {x y : Path} {i j r s : Nat}

/-- Two consecutive ones determine one delay from the target address. -/
theorem target_unique (a : Code y i j) (b : Code y r j) : i = r := by
  by_cases h : i < r
  · have := a.2.2.2 r h b.1
    simp [b.2.1] at this
  by_cases g : r < i
  · have := b.2.2.2 i g a.1
    simp [a.2.1] at this
  omega

theorem no_self (a : Link x x i j) : False := by
  have := a.2.2.2.1
  simp [a.2.1] at this

private theorem split_unique (a : Link x y i j) (b : ∀ t, t < r → x t = y t)
    (h : x r ≠ y r) : i = r := by
  by_cases u : i < r
  · have := b i u
    simp [a.2.1, a.2.2.2.1] at this
  by_cases v : r < i
  · exact (h (a.1 _ v)).elim
  omega

/-- Once the two paths separate, only one pair can connect them. -/
theorem link_unique (a : Link x y i j) (b : Link x y r s) :
    i = r ∧ j = s := by
  have e := split_unique a b.1 (by simp [b.2.1, b.2.2.2.1])
  subst r
  refine ⟨rfl, ?_⟩
  by_cases h : j < s
  · have := b.2.2.2.2.2 j a.2.2.1 h
    simp [a.2.2.2.2.1] at this
  by_cases g : s < j
  · have := a.2.2.2.2.2 s b.2.2.1 g
    simp [b.2.2.2.2.1] at this
  omega

theorem no_reverse (a : Link x y i j) (b : Link y x r s) : False := by
  have e := split_unique a (r := r) (fun t h => (b.1 t h).symm)
    (by simp [b.2.1, b.2.2.2.1])
  subst r
  have := b.2.1
  simp [a.2.2.2.1] at this

/-- k = n + 1. The source position is specified by p+1 = 2^n(2t+1). -/
theorem position_unique {n m t u : Nat}
    (h : 2^n*(2*t+1) = 2^m*(2*u+1)) : n = m ∧ t = u := by
  induction n generalizing m with
  | zero =>
    cases m with
    | zero => simp at h; omega
    | succ m =>
      rw [Nat.pow_succ, Nat.mul_comm (2^m) 2, Nat.mul_assoc] at h
      simp only [Nat.pow_zero, Nat.one_mul] at h
      omega
  | succ n ih =>
    rw [Nat.pow_succ, Nat.mul_comm (2^n) 2, Nat.mul_assoc] at h
    cases m with
    | zero =>
      simp only [Nat.pow_zero, Nat.one_mul] at h
      omega
    | succ m =>
      rw [Nat.pow_succ, Nat.mul_comm (2^m) 2, Nat.mul_assoc (2:Nat) (2^m)] at h
      have := ih (m := m) (by omega)
      omega

/-- A prescribed finite path visits gates indexed by 0,…,d−1. Only
    gates whose addresses form a link can have the same seed. -/
def Matching (x : Path) (ids : Nat → Nat) (d : Nat) : Prop :=
  ∀ i j, i < j → j < d → ids i = ids j → 0 < i ∧ Link x x (i-1) (j-1)

def Distinct (ids : Nat → Nat) (d : Nat) : Prop :=
  ∀ i j, i < j → j < d → ids i ≠ ids j

theorem path_distinct {ids : Nat → Nat} {d : Nat} (h : Matching x ids d) :
    Distinct ids d := fun i j a b e => no_self (h i j a b e).2

/-- Count assignments of the first n bits, taking all remaining bits false. -/
def total : Nat → (Path → Nat) → Nat
  | 0, f => f (fun _ => false)
  | n+1, f =>
    total n (fun z => f (fun i => if i = n then false else z i)) +
    total n (fun z => f (fun i => if i = n then true else z i))

def flip (r : Nat) (z : Path) : Path :=
  fun i => if i = r then !(z i) else z i

private theorem total_add (n : Nat) (f g : Path → Nat) :
    total n (fun z => f z + g z) = total n f + total n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    simp only [total]
    rw [ih (fun z => f (fun i => if i = n then false else z i))
      (fun z => g (fun i => if i = n then false else z i)),
      ih (fun z => f (fun i => if i = n then true else z i))
      (fun z => g (fun i => if i = n then true else z i))]
    simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

private theorem total_flip (n : Nat) (h : r < n) (f : Path → Nat) :
    total n (fun z => f (flip r z)) = total n f := by
  induction n generalizing f with
  | zero => omega
  | succ n ih =>
    have conv (b : Bool) (z : Path) :
        flip r (fun i => if i = n then b else z i) =
        (fun i => if i = n then (if r = n then !b else b) else flip r z i) := by
      funext i
      by_cases e : i = n
      · subst i
        by_cases t : r = n
        · simp [t, flip]
        · simp [t, Ne.symm t, flip]
      simp [e, flip]
    by_cases e : r = n
    · subst r
      have conv' (b : Bool) (z : Path) :
          flip n (fun i => if i = n then b else z i) =
          (fun i => if i = n then !b else z i) := by
        funext i
        by_cases h' : i = n <;> simp [flip, h']
      simp only [total, conv', Bool.not_false, Bool.not_true, Nat.add_comm]
    simp only [total, conv, if_neg e]
    rw [ih (by omega) (fun z => f (fun i => if i = n then false else z i)),
      ih (by omega) (fun z => f (fun i => if i = n then true else z i))]

def success (ids : Nat → Nat) (required : Path) : Nat → Path → Nat
  | 0, _ => 1
  | d+1, z =>
    if z (ids d) = required d then success ids required d z else 0

private theorem prior {ids : Nat → Nat} (req : Path) (d : Nat)
    (h : ∀ i, i < d → ids i ≠ r) (z : Path) :
    success ids req d (flip r z) = success ids req d z := by
  induction d with
  | zero => rfl
  | succ d ih =>
    have w : flip r z (ids d) = z (ids d) := by simp [flip, h d (by omega)]
    simp only [success, w, ih (fun i u => h i (by omega))]

private theorem halve {ids : Nat → Nat} {n d : Nat} (req : Path)
    (a : Distinct ids (d+1)) (b : ids d < n) :
    2 * total n (success ids req (d+1)) = total n (success ids req d) := by
  have w (z : Path) :
      success ids req (d+1) z + success ids req (d+1) (flip (ids d) z) =
      success ids req d z := by
    have e := prior (ids := ids) (r := ids d) req d
      (fun i hi => a i d hi (by omega)) z
    simp only [success, e]
    have p : flip (ids d) z (ids d) = !(z (ids d)) := by simp [flip]
    rw [p]
    cases z (ids d) <;> cases req d <;> simp
  have eq := congrArg (total n) (funext w)
  rw [total_add, total_flip n b (success ids req (d+1))] at eq
  rw [Nat.two_mul]
  exact eq

/-- Every rank prescribes d physical signs (row-side xor rank bit).
    Exactly 2^n / 2^d assignments realize the prescribed signs, even
    when the list of gate ids is different for each prescribed rank. -/
theorem uniform_rank {ids : Nat → Nat} {n d : Nat}
    (req : Path) (a : Matching x ids d) (b : ∀ i, i < d → ids i < n) :
    2^d * total n (success ids req d) = 2^n := by
  induction d with
  | zero =>
    simp only [Nat.pow_zero, Nat.one_mul, success]
    clear a b
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [Nat.pow_succ]
      simp only [total, ih]
      omega
  | succ d ih =>
    have e := halve req (path_distinct a) (b d (by omega))
    rw [Nat.pow_succ, Nat.mul_assoc, e]
    exact ih (fun i j u v => a i j u (by omega)) (fun i u => b i (by omega))

/-- The distance table L is sampled at signed differences. On a target
    interval [a,a+q), compare the sources at q-2 and q-1. -/
def intervalDiff (L : Int → Int) (a q : Int) : Nat → Int
  | 0 => 0
  | t+1 => intervalDiff L a q t +
           (L (a+t-(q-2)) - L (a+t-(q-1)))

private theorem telescopes (L : Int → Int) (a q : Int) (n : Nat) :
    intervalDiff L a q n = L (a+n-(q-1)) - L (a-(q-1)) := by
  induction n with
  | zero => simp [intervalDiff]
  | succ n ih =>
    rw [intervalDiff, ih, show a + (↑(n+1 : Nat) : Int) - (q-1)
      = a + n - (q-2) by omega]
    omega

/-- The integer version of the signed moment identity. The two halves
    are subtracted after the two source rows are differenced. For
    q ≥ 2 the value L(0) cancels inside the first half. -/
theorem distance_sum (L : Int → Int) (even : ∀ z, L (-z) = L z)
    (q : Nat) :
    intervalDiff L 0 q q - intervalDiff L q q q =
      2*L 1 - L (q-1) - L (q+1) := by
  rw [telescopes, telescopes, show (0 : Int) + q - (q-1) = 1 by omega,
    show (0 : Int) - (q-1) = -((q : Int)-1) by omega, even,
    show (q : Int) + q - (q-1) = q+1 by omega,
    show (q : Int) - (q-1) = 1 by omega]
  omega

#print axioms target_unique
#print axioms no_self
#print axioms link_unique
#print axioms no_reverse
#print axioms position_unique
#print axioms path_distinct
#print axioms uniform_rank
#print axioms distance_sum

end PrimeSieve.DelayMatching
