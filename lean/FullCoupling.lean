import Init

/-!
Finite identities for the fully coupled return on a doubled phase circle.
The folded coordinate has a half-grid offset, so the reflection partner
of u is 2M - 1 - u. Arithmetic is on zero-based natural numbers.
-/

namespace PrimeSieve.FullCoupling

def fold (M u : Nat) : Nat :=
  if u < M then u else 2*M-1-u

def rank (M S b : Nat) : Nat :=
  fold M ((S+2*b) % (2*M))

private def undo (M d u : Nat) : Nat :=
  (u+(2*M-d)) % (2*M)

variable {M u v b c S r D W : Nat}

theorem fold_lt (hu : u < 2*M) : fold M u < M := by
  unfold fold
  split <;> omega

theorem fold_fiber (hu : u < 2*M) (hr : r < M) :
    fold M u = r ↔ u = r ∨ u = 2*M-1-r := by
  unfold fold
  split <;> omega

theorem fold_same_parity (hu : u < 2*M) (hv : v < 2*M)
    (hp : u%2 = v%2) (e : fold M u = fold M v) : u = v := by
  unfold fold at e
  split at e <;> split at e <;> omega

private theorem undo_add {d : Nat} (hd : d ≤ 2*M) (hu : u < 2*M) :
    undo M d ((u+d)%(2*M)) = u := by
  unfold undo
  rw [Nat.mod_add_mod, show u+d+(2*M-d) = u+2*M by omega,
      Nat.add_mod_right, Nat.mod_eq_of_lt hu]

private theorem add_undo {d : Nat} (hd : d ≤ 2*M) (hu : u < 2*M) :
    (undo M d u + d)%(2*M) = u := by
  unfold undo
  rw [Nat.mod_add_mod, show u+(2*M-d)+d = u+2*M by omega,
      Nat.add_mod_right, Nat.mod_eq_of_lt hu]

private theorem parity (x M : Nat) : x%(2*M)%2 = x%2 :=
  Nat.mod_mod_of_dvd x ⟨M, rfl⟩

/-- Half a turn on the phase circle reflects the folded rank. -/
theorem half_turn (hm : 0 < M) (S b : Nat) :
    rank M (S+M) b + rank M S b = M-1 := by
  let u := (S+2*b)%(2*M)
  have hu : u < 2*M := Nat.mod_lt _ (by omega)
  unfold rank
  rw [Nat.add_right_comm S M, ← Nat.mod_add_mod]
  change fold M ((u+M)%(2*M)) + fold M u = M-1
  by_cases h : u < M
  · rw [Nat.mod_eq_of_lt (show u+M < 2*M by omega)]
    simp only [fold, if_pos h, if_neg (show ¬u+M < M by omega)]
    omega
  · rw [Nat.mod_eq_sub_mod (show u+M ≥ 2*M by omega),
        Nat.mod_eq_of_lt (show u+M-2*M < 2*M by omega)]
    simp only [fold, if_neg h, if_pos (show u+M-2*M < M by omega)]
    omega

/-- Rows whose reversed words differ by M/2 have complementary ranks. -/
theorem opposite_rows {q : Nat} (hq : 0 < q) (S b : Nat) :
    rank (2*q) S (b+q) + rank (2*q) S b = 2*q-1 := by
  have eq : rank (2*q) S (b+q) = rank (2*q) (S+2*q) b := by
    unfold rank
    rw [show S+2*(b+q) = S+2*q+2*b by omega]
  rw [eq, half_turn (by omega)]

/-- Every fixed row visits every rank for exactly two different phases. -/
theorem two_phases (hb : b < M) (hr : r < M) :
    ∃ s t, s < 2*M ∧ t < 2*M ∧ s ≠ t ∧
    ∀ x < 2*M, rank M x b = r ↔ x = s ∨ x = t := by
  have h : 0 < 2*M := by omega
  have hd : 2*b ≤ 2*M := by omega
  have h₁ : r < 2*M := by omega
  have h₂ : 2*M-1-r < 2*M := by omega
  refine ⟨undo M (2*b) r, undo M (2*b) (2*M-1-r),
    Nat.mod_lt _ h, Nat.mod_lt _ h, ?_, ?_⟩
  · intro eq
    have p := congrArg (fun z => (z + 2*b)%(2*M)) eq
    dsimp only at p
    rw [add_undo hd h₁, add_undo hd h₂] at p
    omega
  · intro x hx
    unfold rank
    rw [fold_fiber (Nat.mod_lt _ h) hr]
    constructor
    · rintro (e|e)
      · left
        rw [← e, undo_add hd hx]
      · right
        have p := congrArg (undo M (2*b)) e
        rw [undo_add hd hx] at p
        exact p
    · rintro (rfl|rfl)
      · exact Or.inl (add_undo hd h₁)
      · exact Or.inr (add_undo hd h₂)

/-- Once one terminal rank is given, any second row has at most two values. -/
theorem two_choices (hb : b < M) (hr : r < M) (c : Nat) :
    ∃ p q, ∀ x < 2*M, rank M x b = r → rank M x c = p ∨ rank M x c = q := by
  obtain ⟨s, t, _, _, _, f⟩ := two_phases hb hr
  refine ⟨rank M s c, rank M t c, ?_⟩
  intro x hx a
  rcases (f x hx).mp a with e | e
  · exact Or.inl (congrArg (fun y => rank M y c) e)
  · exact Or.inr (congrArg (fun y => rank M y c) e)

theorem rank_injective (hb : b < M) (hc : c < M)
    (e : rank M S b = rank M S c) : b = c := by
  have h : 0 < 2*M := by omega
  have p : (S+2*b)%(2*M)%2 = (S+2*c)%(2*M)%2 := by
    rw [parity, parity]
    omega
  have w := fold_same_parity (Nat.mod_lt _ h) (Nat.mod_lt _ h) p e
  have z := congrArg (undo M (S%(2*M))) w
  rw [Nat.add_comm S, Nat.add_comm S, ← Nat.add_mod_mod (2*b) S,
      ← Nat.add_mod_mod (2*c) S] at z
  have hs := Nat.mod_lt S h
  rw [undo_add (Nat.le_of_lt hs) (show 2*b < 2*M by omega),
      undo_add (Nat.le_of_lt hs) (show 2*c < 2*M by omega)] at z
  omega

/-- For each phase the folded labels form a permutation of the rank interval. -/
theorem permutation (S : Nat) (hr : r < M) :
    ∃ b < M, rank M S b = r ∧ ∀ c < M, rank M S c = r → c = b := by
  have h : 0 < 2*M := by omega
  have ex : ∃ u < 2*M, fold M u = r ∧ u%2 = S%2 := by
    by_cases e : r%2 = S%2
    · exact ⟨r, by omega, if_pos hr, e⟩
    · have hh : 2*M-1-r < 2*M := by omega
      exact ⟨_, hh, (fold_fiber hh hr).mpr (Or.inr rfl), by omega⟩
  obtain ⟨u, hu, hf, hp⟩ := ex
  let d := S%(2*M)
  let v := undo M d u
  have hd : d < 2*M := Nat.mod_lt _ h
  have hv : v < 2*M := Nat.mod_lt _ h
  have ep : 2*(v/2) = v := by
    have hpd : d%2 = S%2 := parity S M
    have hpv : v%2 = (u+(2*M-d))%2 := parity _ _
    omega
  have f : rank M S (v/2) = r := by
    unfold rank
    rw [ep, Nat.add_comm, ← Nat.add_mod_mod]
    exact (congrArg (fold M) (add_undo (Nat.le_of_lt hd) hu)).trans hf
  have hj : v/2 < M := by omega
  refine ⟨_, hj, f, ?_⟩
  intro c hc e
  exact rank_injective hc hj (e.trans f.symm)

/-- Folding commutes with coarse-graining into cells of width W. -/
theorem fold_prefix (hw : 0 < W) (hu : u < 2*(D*W)) :
    fold (D*W) u / W = fold D (u/W) := by
  have h : u/W < D ↔ u < D*W := Nat.div_lt_iff_lt_mul hw
  by_cases p : u < D*W
  · simp only [fold, if_pos p, if_pos (h.mpr p)]
  · have nq : ¬u/W < D := fun e => p (h.mp e)
    simp only [fold, if_neg p, if_neg nq]
    have hq : u/W < 2*D := by
      rw [Nat.div_lt_iff_lt_mul hw, Nat.mul_assoc]
      exact hu
    have s : (2*D-1-u/W)*W + (u/W)*W + W = 2*(D*W) := by
      rw [← Nat.add_mul, ← Nat.succ_mul, show (2*D-1-u/W+u/W).succ = 2*D by omega,
          Nat.mul_assoc]
    have a := Nat.div_mul_le_self u W
    have b := (Nat.div_lt_iff_lt_mul hw).mp (Nat.lt_succ_self (u/W))
    rw [Nat.succ_mul] at b
    apply Nat.div_eq_of_lt_le
    · omega
    · rw [Nat.succ_mul (2*D-1-u/W) W]
      omega

/-- A common offset c inside small cells changes only the coarse phase. -/
theorem rank_prefix (hd : 0 < D) (hw : 0 < W) (S j c : Nat) :
    rank (D*W) S (W*j+c) / W = rank D ((S+2*c)/W) j := by
  have pos : 0 < 2*(D*W) := Nat.mul_pos (by decide) (Nat.mul_pos hd hw)
  have a : S+2*(W*j+c) = (S+2*c) + W*(2*j) := by
    rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm 2 W, Nat.mul_assoc]
    omega
  unfold rank
  rw [fold_prefix hw (Nat.mod_lt _ pos), a]
  congr 1
  rw [← Nat.mul_assoc 2 D W, Nat.mod_mul_left_div_self, Nat.add_mul_div_left _ _ hw]

theorem prefix_permutation (hw : 0 < W) (hr : r < D) (S c : Nat) :
    ∃ j < D, rank (D*W) S (W*j+c) / W = r ∧
      ∀ k < D, rank (D*W) S (W*k+c) / W = r → k = j := by
  have hd : 0 < D := by omega
  simp only [rank_prefix hd hw]
  exact permutation _ hr

private theorem carry (hw : 0 < W) (x y : Nat) :
    (x+y)/W = x/W+y/W ∨ (x+y)/W = x/W+y/W+1 := by
  have eq : x+y = W*(x/W+y/W)+(x%W+y%W) := by
    rw [Nat.mul_add]
    have hx := Nat.div_add_mod x W
    have hy := Nat.div_add_mod y W
    omega
  have bound : (x%W+y%W)/W < 2 := by
    rw [Nat.div_lt_iff_lt_mul hw]
    have hx := Nat.mod_lt x hw
    have hy := Nat.mod_lt y hw
    omega
  rw [eq, Nat.mul_add_div hw]
  have nonneg := Nat.zero_le ((x%W+y%W)/W)
  have h : (x%W+y%W)/W = 0 ∨ (x%W+y%W)/W = 1 := by omega
  rcases h with e|e <;> rw [e] <;> simp

private theorem relative (hb : b < M) (S c : Nat) :
    (S + 2*c)%(2*M) = ((S+2*b)%(2*M) + 2*(M-b+c))%(2*M) := by
  rw [Nat.mod_add_mod, show S+2*b+2*(M-b+c) = S+2*c+2*M by omega, Nat.add_mod_right]

/-- Any same-depth prefix in a second row has at most four possibilities. -/
theorem four_prefixes (hd : 0 < D) (hw : 0 < W) (hb : b < D*W) (hr : r < D) (c : Nat) :
    ∃ p q t z, ∀ S, rank (D*W) S b / W = r →
      rank (D*W) S c / W = p ∨ rank (D*W) S c / W = q ∨
      rank (D*W) S c / W = t ∨ rank (D*W) S c / W = z := by
  let offset := 2*(D*W-b+c)
  let target := fun j => fold D ((j+offset/W)%(2*D))
  refine ⟨target r, target (r+1), target (2*D-1-r), target (2*D-1-r+1), ?_⟩
  intro S h
  let u := (S+2*b)%(2*(D*W))
  have pos : 0 < 2*(D*W) := Nat.mul_pos (by decide) (Nat.mul_pos hd hw)
  have hu : u < 2*(D*W) := Nat.mod_lt _ pos
  have hv : u/W < 2*D := by rw [Nat.div_lt_iff_lt_mul hw, Nat.mul_assoc]; exact hu
  have f : fold D (u/W) = r := (fold_prefix hw hu).symm.trans h
  have e : rank (D*W) S c / W = fold D (((u+offset)/W)%(2*D)) := by
    unfold rank
    rw [fold_prefix hw (Nat.mod_lt _ pos), relative hb S c]
    change fold D (((u+offset)%(2*(D*W)))/W) = _
    rw [← Nat.mul_assoc 2 D W, Nat.mod_mul_left_div_self]
  rw [e]
  rcases (fold_fiber hv hr).mp f with a|a <;>
    rcases carry hw u offset with g|g <;>
    rw [g,a] <;> simp only [target, Nat.add_right_comm _ 1] <;> simp

/-- Reverse exactly m binary digits, retaining leading zeroes. -/
def reverseBits : Nat → Nat → Nat
  | 0, _ => 0
  | m+1, i => (i%2)*2^m + reverseBits m (i/2)

theorem reverse_lt (m i : Nat) : reverseBits m i < 2^m := by
  induction m generalizing i with
  | zero => simp [reverseBits]
  | succ m ih =>
    rw [reverseBits, Nat.pow_succ]
    have h := ih (i/2)
    rcases Nat.mod_two_eq_zero_or_one i with p|p
    · rw [p, Nat.zero_mul]
      omega
    · rw [p, Nat.one_mul]
      omega

theorem reverse_block (e k p r : Nat) (hr : r < 2^e) :
    reverseBits (e+k) (2^e*p+r) = 2^k*reverseBits e r + reverseBits k p := by
  induction e generalizing r with
  | zero =>
    have h : r = 0 := by simp at hr; omega
    simp [h, reverseBits]
  | succ e ih =>
    rw [Nat.pow_succ] at hr
    have hsmall : r/2 < 2^e := (Nat.div_lt_iff_lt_mul (by decide)).mpr hr
    have h : 2^(e+1)*p+r = 2*(2^e*p)+r := by
      rw [Nat.pow_succ, Nat.mul_comm (2^e) 2, Nat.mul_assoc]
    rw [h, Nat.succ_add, reverseBits, Nat.mul_add_mod,
        Nat.mul_add_div (by decide : 0 < 2), ih (r/2) hsmall, reverseBits,
        Nat.pow_add, Nat.mul_add (2^k), Nat.mul_comm (2^e) (2^k),
        ← Nat.mul_assoc (r%2), Nat.mul_comm (r%2) (2^k), Nat.mul_assoc,
        Nat.add_assoc]

theorem reverse_inverse (m i : Nat) (hi : i < 2^m) :
    reverseBits m (reverseBits m i) = i := by
  induction m generalizing i with
  | zero =>
    have h : i = 0 := by simp at hi; omega
    simp [h, reverseBits]
  | succ m ih =>
    rw [Nat.pow_succ] at hi
    have hsmall : i/2 < 2^m := (Nat.div_lt_iff_lt_mul (by decide)).mpr hi
    have rv : reverseBits (m+1) i = (i%2)*2^m + reverseBits m (i/2) := rfl
    rw [rv, Nat.mul_comm (i%2), reverse_block m 1 _ _ (reverse_lt m _),
        ih _ hsmall]
    have bit : reverseBits 1 (i%2) = i%2 := by
      rcases Nat.mod_two_eq_zero_or_one i with e|e <;> rw [e] <;> decide
    rw [bit, Nat.pow_one, Nat.div_add_mod]

/-- Every aligned run of 2^e rows visits each depth-e prefix exactly once. -/
theorem block_permutation (e k S p : Nat) (hr : r < 2^e) :
    ∃ i < 2^e, rank (2^(e+k)) S (reverseBits (e+k) (2^e*p+i)) / 2^k = r ∧
      ∀ j < 2^e, rank (2^(e+k)) S (reverseBits (e+k) (2^e*p+j)) / 2^k = r → j = i := by
  obtain ⟨b,hb,eq,uniq⟩ := prefix_permutation (Nat.two_pow_pos k) hr S (reverseBits k p)
  have hi := reverse_lt e b
  refine ⟨reverseBits e b, hi, ?_, ?_⟩
  · rw [Nat.pow_add, reverse_block e k _ _ hi, reverse_inverse e b hb]
    exact eq
  · intro j hj h
    rw [Nat.pow_add, reverse_block e k _ _ hj] at h
    rw [← uniq _ (reverse_lt e j) h, reverse_inverse e j hj]

#print axioms fold_lt
#print axioms fold_fiber
#print axioms fold_same_parity
#print axioms half_turn
#print axioms opposite_rows
#print axioms two_phases
#print axioms two_choices
#print axioms rank_injective
#print axioms permutation
#print axioms fold_prefix
#print axioms rank_prefix
#print axioms prefix_permutation
#print axioms four_prefixes
#print axioms reverse_lt
#print axioms reverse_block
#print axioms reverse_inverse
#print axioms block_permutation

end PrimeSieve.FullCoupling
