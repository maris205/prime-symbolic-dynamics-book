import Init

/-!
Indexing a complete packet of H roots. The direction and shift may be
chosen anew for each packet. They are fixed across its H positions.
The sum identity assumes a common amplitude, before any varying spatial
weights. The final calculation concerns a twelve-term sum on the 30-grid.
-/

namespace PrimeSieve.RootOrder

section Order

variable {H i j k : Nat}

def orient (H : Nat) (rev : Bool) (i : Nat) :=
  if rev then H-1-i else i

def label (H : Nat) (rev : Bool) (s i : Nat) :=
  (orient H rev i + s % H) % H

def rank (H : Nat) (rev : Bool) (s j : Nat) :=
  orient H rev ((j + (H - s % H)) % H)

private theorem orient_lt (rev : Bool) (hi : i < H) : orient H rev i < H := by
  cases rev <;> simp only [orient, if_true, Bool.false_eq_true, if_false] <;> omega

private theorem twice (rev : Bool) (hi : i < H) :
    orient H rev (orient H rev i) = i := by
  cases rev <;> simp only [orient, if_true, Bool.false_eq_true, if_false] <;> omega

theorem label_lt (h : 0 < H) (rev : Bool) (s i : Nat) :
    label H rev s i < H := Nat.mod_lt _ h

theorem rank_lt (h : 0 < H) (rev : Bool) (s j : Nat) :
    rank H rev s j < H := orient_lt rev (Nat.mod_lt _ h)

theorem rank_label (rev : Bool) (s : Nat) (hi : i < H) :
    rank H rev s (label H rev s i) = i := by
  have hs := Nat.mod_lt s (show 0 < H by omega)
  unfold rank label
  rw [Nat.mod_add_mod, Nat.add_assoc, Nat.add_sub_of_le (Nat.le_of_lt hs),
      Nat.add_mod_right, Nat.mod_eq_of_lt (orient_lt rev hi), twice rev hi]

theorem label_rank (rev : Bool) (s : Nat) (hj : j < H) :
    label H rev s (rank H rev s j) = j := by
  have h : 0 < H := by omega
  unfold label rank
  rw [twice rev (Nat.mod_lt _ h), Nat.mod_add_mod, Nat.add_assoc,
      Nat.sub_add_cancel (Nat.le_of_lt (Nat.mod_lt s h)),
      Nat.add_mod_right, Nat.mod_eq_of_lt hj]

/-- Every label in [0,H) occurs at exactly one position. -/
theorem complete (rev : Bool) (s : Nat) (hj : j < H) :
    ∃ i, i < H ∧ label H rev s i = j ∧
      ∀ t, t < H → label H rev s t = j → t = i := by
  refine ⟨rank H rev s j, rank_lt (by omega) rev s j, label_rank rev s hj, ?_⟩
  intro t ht he
  rw [← he, rank_label rev s ht]

/-- In a multiple order the root label contributes phase zero modulo one. -/
theorem multiple_phase (rev : Bool) (s i : Nat) (hk : H ∣ k) :
    (k * label H rev s i) % H = 0 :=
  Nat.mod_eq_zero_of_dvd (Nat.dvd_trans hk (Nat.dvd_mul_right _ _))

end Order

section Packets

variable {A : Type} [OfNat A 0] [Add A]

def total (f : Nat → A) : Nat → A
  | 0 => 0
  | n+1 => total f n + f n

/-- Additive laws used to reindex a sum without a library of finite sets. -/
structure Laws (A : Type) [OfNat A 0] [Add A] where
  assoc : ∀ x y z : A, x + y + z = x + (y + z)
  comm : ∀ x y : A, x + y = y + x
  zero_add : ∀ x : A, 0 + x = x
  add_zero : ∀ x : A, x + 0 = x
  cancel : ∀ x y z : A, x + y = x + z → y = z

private theorem congr_total {f g : Nat → A} {n : Nat} (h : ∀ i, i < n → f i = g i) :
    total f n = total g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [total, total, h n (by omega), ih (fun i hi => h i (by omega))]

private theorem split_first (L : Laws A) (f : Nat → A) (n : Nat) :
    total f (n+1) = f 0 + total (fun i => f (i+1)) n := by
  induction n with
  | zero => rw [total, total, total, L.zero_add, L.add_zero]
  | succ n ih =>
    rw [total.eq_2 f (n+1), ih, L.assoc, total.eq_2 (fun i => f (i+1)) n]

private theorem reverse_sum (L : Laws A) (f : Nat → A) (n : Nat) :
    total (fun i => f (n-1-i)) n = total f n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [split_first L, total.eq_2 f n, L.comm (total f n), ← ih]
    have he : (fun i => f (n+1-1-(i+1))) = (fun i => f (n-1-i)) := by
      funext i
      rw [show n+1-1-(i+1) = n-1-i by omega]
    rw [he, Nat.sub_zero, show n+1-1 = n by omega]

private theorem shift_sum (L : Laws A) (f : Nat → A) (H s : Nat) :
    total (fun i => f ((i+s)%H)) H = total f H := by
  induction s with
  | zero =>
    apply congr_total
    intro i hi
    rw [Nat.add_zero, Nat.mod_eq_of_lt hi]
  | succ s ih =>
    let g := fun i => f ((i+s)%H)
    have hg : g H = g 0 := by
      dsimp only [g]
      rw [Nat.add_mod_left, Nat.zero_add]
    have hb := split_first L g H
    rw [total.eq_2 g H, hg, L.comm (total g H)] at hb
    have he : (fun i => f ((i+(s+1))%H)) = (fun i => g (i+1)) := by
      funext i
      dsimp only [g]
      rw [show i+(s+1) = i+1+s by omega]
    rw [he, ← L.cancel _ _ _ hb]
    exact ih

/-- Any function of the root label alone gives the same packet sum. -/
theorem order_sum (L : Laws A) (f : Nat → A) (H : Nat) (rev : Bool) (s : Nat) :
    total (fun i => f (label H rev s i)) H = total f H := by
  cases rev with
  | false => exact shift_sum L f H (s%H)
  | true =>
    exact (reverse_sum L (fun i => f ((i+s%H)%H)) H).trans (shift_sum L f H (s%H))

/-- The algebraic properties of multiplication by exp(2πi s/H). -/
structure Rotation (A : Type) [OfNat A 0] [Add A] (H : Nat) extends Laws A where
  positive : 0 < H
  turn : Nat → A → A
  turn_zero : ∀ s, turn s 0 = 0
  linear : ∀ s x y, turn s (x+y) = turn s x + turn s y
  compose : ∀ s t x, turn (s+t) x = turn s (turn t x)
  period : ∀ s x, H ∣ s → turn s x = x
  fixed : ∀ s x, ¬ H ∣ s → turn s x = x → x = 0

/-- Summing a full orbit gives a fixed point of one step. -/
theorem geometric_zero {H k : Nat} (R : Rotation A H) (x : A) (hk : ¬ H ∣ k) :
    total (fun i => R.turn (k*i) x) H = 0 := by
  let f := fun i => R.turn (k*i) x
  have step : ∀ i, R.turn k (f i) = f (i+1) := by
    intro i
    dsimp only [f]
    rw [Nat.mul_add, Nat.mul_one, Nat.add_comm, R.compose]
  have linear : ∀ n, R.turn k (total f n) = total (fun i => f (i+1)) n := by
    intro n
    induction n with
    | zero => rw [total, total, R.turn_zero]
    | succ n ih => rw [total, total, R.linear, ih, step]
  have last : f H = f 0 := by
    dsimp only [f]
    rw [R.period _ _ (Nat.dvd_mul_left H k), Nat.mul_zero, R.period _ _ (Nat.dvd_zero H)]
  have hs := split_first R.toLaws f H
  rw [total.eq_2 f H, last, R.comm (total f H)] at hs
  apply R.fixed k _ hk
  exact (linear H).trans (R.cancel _ _ _ hs).symm

theorem selector {H : Nat} (R : Rotation A H) (rev : Bool) (s k : Nat) (x : A) :
    total (fun i => R.turn (k * label H rev s i) x) H =
      if H ∣ k then total (fun _ => x) H else 0 := by
  by_cases hk : H ∣ k
  · rw [if_pos hk]
    apply congr_total
    intro i _
    exact R.period _ _ (Nat.dvd_trans hk (Nat.dvd_mul_right _ _))
  · rw [if_neg hk]
    exact (order_sum R.toLaws (fun i => R.turn (k*i) x) H rev s).trans
      (geometric_zero R x hk)

end Packets

section Twelve

variable {A : Type} [OfNat A 0] [Add A]

def taps : List Nat := [0,2,8,14,20,26,1,11,21,3,13,23]

def tapSum (f : Nat → A) := taps.foldl (fun acc i => acc + f i) 0

/-- A singleton, a translated 5-cycle, and two translated 3-cycles. -/
theorem factor (L : Laws A) (f : Nat → A) :
    tapSum f = f 0 + total (fun i => f (2+6*i)) 5 +
      total (fun i => f (1+10*i)) 3 + total (fun i => f (3+10*i)) 3 := by
  simp only [tapSum, taps, List.foldl_cons, List.foldl_nil, total,
    L.zero_add, ← L.assoc]

variable (R : Rotation A 30)

def response (t : Nat) (x : A) := tapSum (fun u => R.turn (t*u) x)

private theorem cycle_zero (x : A) (t b d n : Nat)
    (hd : ¬ 30 ∣ t*d) (hn : 30 ∣ d*n) :
    total (fun i => R.turn (t*(b+d*i)) x) n = 0 := by
  let f := fun i => R.turn (t*(b+d*i)) x
  have step : ∀ i, R.turn (t*d) (f i) = f (i+1) := by
    intro i
    dsimp only [f]
    rw [Nat.mul_add d i 1, Nat.mul_one, ← Nat.add_assoc, Nat.mul_add t (b+d*i),
        Nat.add_comm (t*(b+d*i)) (t*d), R.compose]
  have lin : ∀ m, R.turn (t*d) (total f m) = total (fun i => f (i+1)) m := by
    intro m
    induction m with
    | zero => rw [total, total, R.turn_zero]
    | succ m ih => rw [total, total, R.linear, ih, step]
  have last : f n = f 0 := by
    dsimp only [f]
    rw [Nat.mul_zero, Nat.add_zero, Nat.mul_add, R.compose,
        R.period _ _ (Nat.dvd_trans hn (Nat.dvd_mul_left _ t))]
  have hs := split_first R.toLaws f n
  rw [total.eq_2 f n, last, R.comm (total f n)] at hs
  apply R.fixed _ _ hd
  exact (lin n).trans (R.cancel _ _ _ hs).symm

/-- For every primitive thirtieth root only the singleton survives. -/
theorem primitive_response {t : Nat} (x : A) (h : Nat.gcd t 30 = 1) :
    response R t x = x := by
  have cut : ∀ d, ¬ 30 ∣ d → ¬ 30 ∣ t*d := by
    intro d hd ht
    have hh := Nat.dvd_trans (Nat.dvd_gcd (Nat.dvd_refl 30) ht)
      (Nat.gcd_mul_dvd_mul_gcd 30 t d)
    rw [Nat.gcd_comm 30 t, h, Nat.one_mul] at hh
    exact hd (Nat.dvd_trans hh (Nat.gcd_dvd_right 30 d))
  unfold response
  rw [factor R.toLaws, cycle_zero R x t 2 6 5 (cut 6 (by decide)) (by decide),
      cycle_zero R x t 1 10 3 (cut 10 (by decide)) (by decide),
      cycle_zero R x t 3 10 3 (cut 10 (by decide)) (by decide),
      R.add_zero, R.add_zero, R.add_zero, Nat.mul_zero, R.period _ _ (Nat.dvd_zero 30)]

/-- At the half turn the even and odd positions form equal halves. -/
theorem half_residues :
    taps.map (fun u => (15*u)%30) = [0,0,0,0,0,0,15,15,15,15,15,15] := by
  decide

private theorem reduce_response (t : Nat) (x : A) :
    response R t x =
      (taps.map (fun u => ((t%30)*u)%30)).foldl
        (fun acc v => acc + R.turn v x) 0 := by
  have red : ∀ n, R.turn n x = R.turn (n%30) x := by
    intro n
    have ht := R.compose (n%30) (30*(n/30)) x
    rw [Nat.mod_add_div, R.period _ _ (Nat.dvd_mul_right 30 _)] at ht
    exact ht
  have he : (fun u => R.turn (t*u) x) =
      (fun u => R.turn (((t%30)*u)%30) x) := by
    funext u
    rw [red (t*u), Nat.mul_mod t u 30, Nat.mul_mod (t%30) u 30, Nat.mod_mod]
  unfold response
  rw [he]
  rfl

/-- The two halves cancel exactly, without choosing a scalar representation. -/
theorem half_response {t : Nat} (x : A) (ht : t%30 = 15) :
    response R t x = 0 := by
  have neg : x + R.turn 15 x = 0 := by
    apply R.fixed 15 _ (by decide)
    rw [R.linear, ← R.compose, R.period (15+15) _ (by decide), R.comm]
  rw [reduce_response, ht, half_residues]
  simp only [List.foldl_cons, List.foldl_nil, R.period 0 x (Nat.dvd_zero 30),
    R.zero_add, R.assoc, neg, R.add_zero]

/-- At residue zero all twelve terms are unrotated copies. -/
theorem zero_response {t : Nat} (x : A) (ht : t%30 = 0) :
    response R t x = total (fun _ => x) 12 := by
  have he : (fun u => R.turn (t*u) x) = (fun _ => x) := by
    funext u
    exact R.period _ _ (Nat.dvd_trans (Nat.dvd_of_mod_eq_zero ht)
      (Nat.dvd_mul_right t u))
  unfold response
  rw [he]
  rfl

end Twelve

#print axioms label_lt
#print axioms rank_lt
#print axioms rank_label
#print axioms label_rank
#print axioms complete
#print axioms multiple_phase
#print axioms order_sum
#print axioms geometric_zero
#print axioms selector
#print axioms factor
#print axioms primitive_response
#print axioms half_residues
#print axioms half_response
#print axioms zero_response

end PrimeSieve.RootOrder
