import Init

/-!
Finite calculations for two exchange families controlled by one sign.
Coefficients can be integers or rational responses in common integer units.
Moments are recorded as sums over all equally weighted outcomes. In
particular, the two-outcome and four-outcome sums have different divisors.

The comparison between two coupling rules uses the same input coefficients.
A separate identity for a finite tree allows later coefficients to depend
on earlier signs. It does not identify the histories of two different trees.
-/

namespace PrimeSieve.SharedIntersections

def sq (t : Int) := t*t

def total {α : Type} (w : α → Int) : List α → Int
  | [] => 0
  | x :: xs => w x + total w xs

/-! Conditional on the previous levels, a single fair sign adds ±t. -/

theorem fair_sign (s t : Int) :
    (s+t) + (s-t) = 2*s ∧
    sq (s+t) + sq (s-t) = 2*(sq s + sq t) := by
  unfold sq
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  omega

theorem same_direction (f g : Int) :
    sq (f+g) - (sq f + sq g) = 2*(f*g) := by
  unfold sq
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm g f]
  omega

theorem opposite_direction (f g : Int) :
    sq (f-g) - (sq f + sq g) = -2*(f*g) := by
  unfold sq
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm g f]
  omega

/-- The four independent choices use a divisor of four. -/
theorem independent_signs (s f g : Int) :
    sq (s+f+g) + sq (s+f-g) + sq (s-f+g) + sq (s-f-g) =
      4*(sq s + sq f + sq g) := by
  have hp := (fair_sign (s+f) g).2
  have hm := (fair_sign (s-f) g).2
  have h := (fair_sign s f).2
  omega

/-- Summing a function over all sign assignments preserves multiplicities,
    including the two equal outcomes of a zero coefficient. -/
def fairTotal (test : Int → Int) (s : Int) : List Int → Int
  | [] => test s
  | t :: ts => fairTotal test (s+t) ts + fairTotal test (s-t) ts

theorem fair_mass (ts : List Int) (s : Int) :
    fairTotal (fun _ => 1) s ts = 2^ts.length := by
  induction ts generalizing s with
  | nil => rfl
  | cons t ts ih =>
    rw [fairTotal, ih, ih, List.length_cons, Nat.succ_eq_add_one, Int.pow_succ]
    omega

theorem fair_first (ts : List Int) (s : Int) :
    fairTotal id s ts = 2^ts.length * s := by
  induction ts generalizing s with
  | nil => simp [fairTotal]
  | cons t ts ih =>
    rw [fairTotal, ih, ih, List.length_cons, Nat.succ_eq_add_one, Int.pow_succ,
        ← Int.mul_add, (fair_sign s t).1, Int.mul_assoc]

theorem fair_second (ts : List Int) (s : Int) :
    fairTotal sq s ts = 2^ts.length * (sq s + total sq ts) := by
  induction ts generalizing s with
  | nil => simp [fairTotal, total]
  | cons t ts ih =>
    have h : sq (s+t) + total sq ts + (sq (s-t) + total sq ts) =
        2*(sq s + (sq t + total sq ts)) := by
      have step := (fair_sign s t).2
      omega
    rw [fairTotal, ih, ih, List.length_cons, Nat.succ_eq_add_one, Int.pow_succ,
        ← Int.mul_add, h, Int.mul_assoc, total]

/-! Pairing coefficients in a fixed history. For each pair, absorbing a
    fixed sign into its second coefficient permits mixed orientations. -/

structure Pair where
  f : Int
  g : Int

def independent : List Pair → List Int
  | [] => []
  | p :: ps => p.f :: p.g :: independent ps

def same (ps : List Pair) := ps.map (fun p => p.f + p.g)
def opposite (ps : List Pair) := ps.map (fun p => p.f - p.g)
def cross (ps : List Pair) := total (fun p => p.f * p.g) ps

theorem outcome_lengths (ps : List Pair) :
    (independent ps).length = 2*ps.length ∧
    (same ps).length = ps.length ∧ (opposite ps).length = ps.length := by
  induction ps with
  | nil => exact ⟨rfl, rfl, rfl⟩
  | cons p ps ih =>
    simp only [independent, same, opposite, List.map_cons, List.length_cons] at *
    omega

theorem paired_difference (ps : List Pair) :
    total sq (same ps) - total sq (independent ps) = 2*cross ps ∧
    total sq (opposite ps) - total sq (independent ps) = -2*cross ps := by
  unfold same opposite cross
  induction ps with
  | nil => exact ⟨rfl, rfl⟩
  | cons p ps ih =>
    have hp := same_direction p.f p.g
    have hm := opposite_direction p.f p.g
    simp only [independent, total, List.map_cons]
    omega

/-- The same and opposite variances average to the independent variance.
    The criterion for strict improvement reverses when the orientation flips. -/
theorem orientation_test (ps : List Pair) :
    total sq (same ps) + total sq (opposite ps) = 2 * total sq (independent ps) ∧
    (total sq (same ps) < total sq (independent ps) ↔ cross ps < 0) ∧
    (total sq (opposite ps) < total sq (independent ps) ↔ 0 < cross ps) := by
  have h := paired_difference ps
  omega

/-- Actual sums of squared outcomes, including an arbitrary past value s. -/
theorem paired_moments (ps : List Pair) (s : Int) :
    fairTotal sq s (independent ps) =
      2^(2*ps.length) * (sq s + total sq (independent ps)) ∧
    fairTotal sq s (same ps) =
      2^ps.length * (sq s + total sq (independent ps) + 2*cross ps) ∧
    fairTotal sq s (opposite ps) =
      2^ps.length * (sq s + total sq (independent ps) - 2*cross ps) := by
  have sizes := outcome_lengths ps
  have h := paired_difference ps
  rw [fair_second, fair_second, fair_second, sizes.1, sizes.2.1, sizes.2.2]
  refine ⟨rfl, ?_, ?_⟩
  · exact congrArg (fun x => (2:Int)^ps.length * x) (by omega)
  · exact congrArg (fun x => (2:Int)^ps.length * x) (by omega)

/-! Two adjacent parent cells. The same input row cannot have a nonzero
    response in both cells, giving the diagonal exclusions ac = bd = 0. -/

theorem adjacent_product {a b c d : Int}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hac : a*c = 0) (hbd : b*d = 0) :
    (a-b)*(c-d) = -(a*d) - b*c ∧ (a-b)*(c-d) ≤ 0 := by
  have h₁ := Int.mul_nonneg ha hd
  have h₂ := Int.mul_nonneg hb hc
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  omega

structure Response where
  a : Int
  b : Int
  c : Int
  d : Int
  ha : 0 ≤ a
  hb : 0 ≤ b
  hc : 0 ≤ c
  hd : 0 ≤ d
  hac : a*c = 0
  hbd : b*d = 0

def Response.coeffs (r : Response) : Pair := ⟨r.a-r.b, r.c-r.d⟩

def Response.overlap (r : Response) := r.a*r.d + r.b*r.c

theorem overlap_nonneg (r : Response) : 0 ≤ r.overlap :=
  Int.add_nonneg (Int.mul_nonneg r.ha r.hd) (Int.mul_nonneg r.hb r.hc)

theorem overlap_pos (r : Response)
    (hit : (0 < r.a ∧ 0 < r.d) ∨ (0 < r.b ∧ 0 < r.c)) : 0 < r.overlap := by
  have h₁ := Int.mul_nonneg r.ha r.hd
  have h₂ := Int.mul_nonneg r.hb r.hc
  unfold Response.overlap
  cases hit with
  | inl h =>
    have hp := Int.mul_pos h.1 h.2
    omega
  | inr h =>
    have hp := Int.mul_pos h.1 h.2
    omega

theorem adjacent_sum (rs : List Response) :
    cross (rs.map Response.coeffs) = -total Response.overlap rs ∧
    0 ≤ total Response.overlap rs := by
  unfold cross
  induction rs with
  | nil => exact ⟨rfl, Int.le_refl _⟩
  | cons r rs ih =>
    have h := adjacent_product r.ha r.hb r.hc r.hd r.hac r.hbd
    simp only [List.map_cons, total, Response.coeffs, Response.overlap] at *
    omega

theorem adjacent_gain (rs : List Response) :
    let ps := rs.map Response.coeffs
    total sq (same ps) + 2*total Response.overlap rs = total sq (independent ps) ∧
    total sq (independent ps) + 2*total Response.overlap rs = total sq (opposite ps) ∧
    total sq (same ps) ≤ total sq (independent ps) := by
  have hc := adjacent_sum rs
  have hm := paired_difference (rs.map Response.coeffs)
  dsimp only
  omega

theorem strict_gain_iff (rs : List Response) :
    let ps := rs.map Response.coeffs
    total sq (same ps) < total sq (independent ps) ↔ 0 < total Response.overlap rs := by
  have h := adjacent_gain rs
  dsimp only at h ⊢
  omega

theorem strict_gain_of_one {rs : List Response} {r : Response}
    (mem : r ∈ rs) (hit : (0 < r.a ∧ 0 < r.d) ∨ (0 < r.b ∧ 0 < r.c)) :
    total sq (same (rs.map Response.coeffs)) < total sq (independent (rs.map Response.coeffs)) := by
  apply (strict_gain_iff rs).2
  induction rs with
  | nil => simp at mem
  | cons x xs ih =>
    rw [total]
    cases List.mem_cons.mp mem with
    | inl he =>
      rw [← he]
      have hp := overlap_pos r hit
      have hn := (adjacent_sum xs).2
      omega
    | inr hm =>
      have hp := ih hm
      have hn := overlap_nonneg x
      omega

/-! An adaptive finite sign tree. Only the next sign has to be fair at
    each vertex. Later coefficients may differ between the two children. -/

inductive Tree : Nat → Type where
  | leaf : Tree 0
  | branch {n : Nat} (t : Int) (up down : Tree n) : Tree (n+1)

def paths (test : Int → Int) {n : Nat} (s : Int) (tree : Tree n) : Int :=
  match tree with
  | .leaf => test s
  | .branch t up down => paths test (s+t) up + paths test (s-t) down

/-- Sum of the squared coefficients along all paths, with each coefficient
    counted as many times as there are completions from its vertex. -/
def pathCost {n : Nat} (tree : Tree n) : Int :=
  match tree with
  | .leaf => 0
  | @Tree.branch k t up down => 2^(k+1) * sq t + pathCost up + pathCost down

theorem adaptive_first {n : Nat} (tree : Tree n) (s : Int) :
    paths id s tree = 2^n*s := by
  induction tree generalizing s with
  | leaf => simp [paths]
  | @branch k t up down hu hd =>
    rw [paths, hu, hd, ← Int.mul_add, (fair_sign s t).1, Int.pow_succ, Int.mul_assoc]

theorem adaptive_second {n : Nat} (tree : Tree n) (s : Int) :
    paths sq s tree = 2^n * sq s + pathCost tree := by
  induction tree generalizing s with
  | leaf => simp [paths, pathCost]
  | @branch k t up down hu hd =>
    have h := congrArg (fun x => (2:Int)^k * x) (fair_sign s t).2
    dsimp only at h
    rw [Int.mul_add, ← Int.mul_assoc, Int.mul_add, ← Int.pow_succ] at h
    rw [paths, hu, hd, pathCost]
    omega

/-! Fixed-history improvement alone does not compare final variances.
    In this abstract tree the first coefficients are 1 and -1. The last
    coefficient is 3 at partial sum 0 and vanishes elsewhere. -/

private def lastStep (s : Int) : Tree 1 :=
  .branch (if s = 0 then 3 else 0) .leaf .leaf

private def afterSharing : Tree 2 :=
  .branch (1 + (-1)) (lastStep 0) (lastStep 0)

private def afterIndependent : Tree 3 :=
  .branch 1 (.branch (-1) (lastStep 0) (lastStep 2))
            (.branch (-1) (lastStep (-2)) (lastStep 0))

/-- The local variances are 0 and 2, the final ones are 36/4 and 52/8.
    This example concerns adaptive signs without any spectral assumptions. -/
theorem history_reversal :
    sq (1 + (-1)) < sq 1 + sq (-1) ∧
    paths sq 0 afterSharing = 36 ∧ paths sq 0 afterIndependent = 52 ∧
    8 * paths sq 0 afterSharing > 4 * paths sq 0 afterIndependent := by
  decide

/-! Arithmetic for the direction bit. The residue order 0,...,pr-1
    has one extra even residue when p,r are odd. -/

def originBit (p r : Nat) := ((p*r-1)/2) % 2

theorem origin_mod_four {p r : Nat} (hp : p % 2 = 1) (hr : r % 2 = 1) :
    originBit p r = if p % 4 = r % 4 then 0 else 1 := by
  have h := Nat.mul_mod p r 4
  have p4 : p % 4 = 1 ∨ p % 4 = 3 := by omega
  have r4 : r % 4 = 1 ∨ r % 4 = 3 := by omega
  have hge : 1 ≤ p*r := Nat.mul_pos (by omega) (by omega)
  unfold originBit
  cases p4 <;> cases r4 <;> rename_i h₁ h₂ <;>
    rw [h₁, h₂] at h ⊢ <;> simp <;> omega

def residueTotal (even odd : Int) : Nat → Int
  | 0 => 0
  | n+1 => residueTotal even odd n + if n % 2 = 0 then even else odd

theorem balanced_prefix (even odd : Int) (k : Nat) :
    residueTotal even odd (2*k) = (k : Int)*(even+odd) := by
  induction k with
  | zero => simp [residueTotal]
  | succ k ih =>
    rw [Nat.mul_succ, show 2*k+2 = (2*k+1)+1 by rfl,
        residueTotal, residueTotal, ih, if_pos (by omega), if_neg (by omega),
        Int.natCast_add, Int.add_mul]
    simp only [show ((1:Nat):Int) = 1 by rfl, Int.one_mul]
    omega

theorem odd_prefix (even odd : Int) (k : Nat) :
    residueTotal even odd (2*k+1) = (k : Int)*(even+odd) + even := by
  rw [residueTotal, balanced_prefix, if_pos (by omega)]

theorem odd_product_counts {p r : Nat} (hp : p % 2 = 1) (hr : r % 2 = 1) :
    residueTotal 1 0 (p*r) = ((p*r/2 : Nat) : Int) + 1 ∧
    residueTotal 0 1 (p*r) = ((p*r/2 : Nat) : Int) := by
  have hm := Nat.mul_mod p r 2
  rw [hp, hr] at hm
  have h : p*r = 2*(p*r/2)+1 := by omega
  conv => lhs; lhs; rw [h]
  conv => rhs; lhs; rw [h]
  rw [odd_prefix, odd_prefix]
  simp

/-- On an odd residue period the unnormalized first moment has one extra
    positive term. The uncentered square is the same on both orientations. -/
theorem odd_sign_moments (k : Nat) (t : Int) :
    residueTotal t (-t) (2*k+1) = t ∧
    residueTotal (sq t) (sq (-t)) (2*k+1) = (2*(k:Int)+1)*sq t := by
  rw [odd_prefix, odd_prefix]
  have h : sq (-t) = sq t := Int.neg_mul_neg _ _
  rw [h, Int.add_mul, Int.one_mul, Int.mul_add (k : Int) (sq t), Int.mul_assoc]
  constructor
  · rw [show t + -t = 0 by omega, Int.mul_zero]
    omega
  · omega

/-! A rule for sharing a new sign after two earlier signs have been seen.
    True represents +1. The order of the four entries is ++, --, +-, -+. -/

def sign (x : Bool) : Int := if x then 1 else -1

def shareBit (left right : Bool) : Bool := left != right

theorem share_sign (left right : Bool) :
    sign (shareBit left right) = -(sign left * sign right) := by
  cases left <;> cases right <;> rfl

structure Rule where
  pp : Bool
  mm : Bool
  pm : Bool
  mp : Bool

def parityRule : Rule :=
  ⟨shareBit true true, shareBit false false, shareBit true false, shareBit false true⟩

def Rule.a (r : Rule) := sign r.pp + sign r.mm
def Rule.b (r : Rule) := sign r.pm + sign r.mp
def Rule.U (r : Rule) := r.a + r.b
def Rule.V (r : Rule) := r.b - r.a

theorem rule_table (r : Rule) : (r.a = -2 ∧ r.b = 2) ↔ r = parityRule := by
  cases r with
  | mk pp mm pm mp =>
    cases pp <;> cases mm <;> cases pm <;> cases mp <;>
      simp [Rule.a, Rule.b, parityRule, shareBit, sign]

theorem simultaneous_gain (r : Rule) {p q s t : Int}
    (hq : 0 < q) (hp : q < p) (ht : 0 < t) (hs : t < s) :
    (0 < p*r.U + q*r.V ∧ 0 < -s*r.U + t*r.V) ↔ (r.a = -2 ∧ r.b = 2) := by
  cases r with
  | mk pp mm pm mp =>
    cases pp <;> cases mm <;> cases pm <;> cases mp <;>
      simp only [Rule.U, Rule.V, Rule.a, Rule.b, sign, if_true, if_false,
                 Bool.false_eq_true, Int.mul_add, Int.mul_sub, Int.mul_neg, Int.mul_one] <;>
      omega

theorem unique_rule (r : Rule) {p q s t : Int}
    (hq : 0 < q) (hp : q < p) (ht : 0 < t) (hs : t < s) :
    (0 < p*r.U + q*r.V ∧ 0 < -s*r.U + t*r.V) ↔ r = parityRule :=
  (simultaneous_gain r hq hp ht hs).trans (rule_table r)

theorem parity_gains (p q s t : Int) :
    p*parityRule.U + q*parityRule.V = 4*q ∧
    -s*parityRule.U + t*parityRule.V = 4*t := by
  rw [show parityRule.U = 0 from rfl, show parityRule.V = 4 from rfl,
      Int.mul_zero, Int.mul_zero, Int.mul_comm q 4, Int.mul_comm t 4]
  omega

/-- Each family responds by a left value minus a right value.
    The two arguments of each value table are the responses to + and -. -/
def correction (a b c d e f g h : Int) (x y : Bool) :=
  let first := (if x then a else b) - (if y then c else d)
  let second := (if x then e else f) - (if y then g else h)
  2 * sign (shareBit x y) * (first * second)

/-- Four times the fair average correction. Same-side products cancel. -/
theorem mixed_products (a b c d e f g h : Int) :
    let z := correction a b c d e f g h
    z true true + z false false + z true false + z false true =
      2*(a*(g-h) + b*(h-g) + c*(e-f) + d*(f-e)) := by
  simp only [correction, share_sign]
  simp only [sign, Bool.false_eq_true, if_false, if_true,
             Int.sub_mul, Int.mul_sub, Int.neg_mul, Int.mul_neg, Int.mul_one, Int.one_mul, Int.neg_neg]
  omega

#print axioms fair_sign
#print axioms same_direction
#print axioms opposite_direction
#print axioms independent_signs
#print axioms fair_mass
#print axioms fair_first
#print axioms fair_second
#print axioms outcome_lengths
#print axioms paired_difference
#print axioms orientation_test
#print axioms paired_moments
#print axioms adjacent_product
#print axioms overlap_nonneg
#print axioms overlap_pos
#print axioms adjacent_sum
#print axioms adjacent_gain
#print axioms strict_gain_iff
#print axioms strict_gain_of_one
#print axioms adaptive_first
#print axioms adaptive_second
#print axioms history_reversal
#print axioms origin_mod_four
#print axioms balanced_prefix
#print axioms odd_prefix
#print axioms odd_product_counts
#print axioms odd_sign_moments
#print axioms share_sign
#print axioms rule_table
#print axioms simultaneous_gain
#print axioms unique_rule
#print axioms parity_gains
#print axioms mixed_products

end PrimeSieve.SharedIntersections
