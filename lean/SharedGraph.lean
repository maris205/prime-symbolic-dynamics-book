import Init

/-!
The shared-hole graph at the origin, and bounds on finite weighted forms.
All vertices in the arithmetic graph are positive. Edge lists used for the
quadratic form may be arbitrary and the weights are nonnegative integers.
-/
namespace PrimeSieve.SharedGraph

/- Same elementary definition as in Euclid.lean, repeated for a standalone file. -/
def Prime (q : Nat) : Prop :=
  2 ≤ q ∧ ∀ r, 2 ≤ r → r < q → ¬ r ∣ q

private theorem factor (m : Nat) (hm : 2 ≤ m) : ∃ q, Prime q ∧ q ∣ m := by
  induction m using Nat.strongInductionOn
  rename_i m ih
  by_cases h : ∃ r, 2 ≤ r ∧ r < m ∧ r ∣ m
  · obtain ⟨r, hr, hlt, hd⟩ := h
    obtain ⟨q, hq, hqr⟩ := ih r hlt hr
    exact ⟨q, hq, Nat.dvd_trans hqr hd⟩
  · exact ⟨m, ⟨hm, fun r hr hlt hd => h ⟨r, hr, hlt, hd⟩⟩, Nat.dvd_refl m⟩

def Hit (l q : Nat) : Prop := q ∣ 2*l+1

/-- Along a fixed layer the hit bit is unchanged by a full period. -/
theorem same_hole (l q k : Nat) : Hit (l+q*k) q ↔ Hit l q := by
  unfold Hit
  have h : 2*(l+q*k)+1 = 2*l+1+q*(2*k) := by
    rw [Nat.mul_add, Nat.mul_left_comm 2 q]
    omega
  rw [h, ← Nat.dvd_add_iff_left (Nat.dvd_mul_right q (2*k))]

/-- An active step cannot preserve the parity of the distance. -/
theorem parity_flip {l q : Nat} (hit : Hit l q) : (l+q)%2 ≠ l%2 := by
  have h : ¬ 2 ∣ q := fun hq => by
    have bad : 2 ∣ 2*l+1 := Nat.dvd_trans hq hit
    omega
  omega

/-- A finite undirected walk with prescribed number of steps. -/
inductive Walk : Nat → Nat → Nat → Prop where
  | nil {l} (hl : 0 < l) : Walk l l 0
  | edge {l q} (hl : 0 < l) (prime : Prime q) (hit : Hit l q) :
      Walk l (l+q) 1
  | reverse {i j n} (w : Walk i j n) : Walk j i n
  | join {i j k m n} (u : Walk i j m) (v : Walk j k n) : Walk i k (m+n)

theorem chain {l q : Nat} (hl : 0 < l) (prime : Prime q) (hit : Hit l q)
    (k : Nat) : Walk l (l+q*k) k := by
  induction k with
  | zero => simpa using Walk.nil hl
  | succ k ih =>
    rw [Nat.mul_succ, ← Nat.add_assoc]
    exact ih.join (.edge (Nat.lt_of_lt_of_le hl (Nat.le_add_right _ _))
      prime ((same_hole l q k).mpr hit))

private theorem three : Prime 3 := by
  refine ⟨by decide, fun r hr hlt hd => ?_⟩
  have : r = 2 := by omega
  subst r
  exact (by decide : ¬ 2 ∣ 3) hd

/-- Two edge colours meet at 7. No first-hit convention is imposed. -/
theorem overlap : Hit 4 3 ∧ Hit 7 3 ∧ Hit 7 5 ∧ Hit 12 5 ∧ Walk 4 12 2 := by
  have five : Prime 5 := by
    refine ⟨by decide, fun r hr hlt hd => ?_⟩
    have : r = 2 ∨ r = 3 ∨ r = 4 := by omega
    rcases this with h | h | h <;> subst r <;> revert hd <;> decide
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · unfold Hit; decide
  · unfold Hit; decide
  · unfold Hit; decide
  · unfold Hit; decide
  · exact (Walk.edge (l := 4) (by decide) three (by unfold Hit; decide)).join
      (Walk.edge (l := 7) (by decide) five (by unfold Hit; decide))

/-- Walk to 3*l+1 on any prime factor of 2*l+1, then return on layer 3. -/
theorem to_one (l : Nat) (hl : 0 < l) : ∃ k, k ≤ 2*l ∧ Walk l 1 k := by
  obtain ⟨q, prime, hit⟩ := factor (2*l+1) (by omega)
  have odd := parity_flip (l := l) (q := q) hit
  have q3 : 3 ≤ q := by have := prime.1; omega
  obtain ⟨m, hm⟩ := hit
  have first := chain hl prime (show Hit l q from ⟨m, hm⟩) m
  rw [← hm, show l+(2*l+1) = 1+3*l by omega] at first
  have last := chain (l := 1) (by decide) three (by unfold Hit; decide) l
  have := Nat.mul_le_mul_right m q3
  exact ⟨m+l, by omega, first.join last.reverse⟩

theorem connected {i j : Nat} (hi : 0 < i) (hj : 0 < j) :
    ∃ k, k ≤ 2*(i+j) ∧ Walk i j k := by
  obtain ⟨m, hm, u⟩ := to_one i hi
  obtain ⟨n, hn, v⟩ := to_one j hj
  exact ⟨m+n, by omega, u.join v.reverse⟩

/-- List each unordered edge once, or retain repeated edges with multiplicity. -/
structure Edge where
  i : Nat
  j : Nat
  weight : Nat

def sq (x : Int) : Int := x*x

private theorem sq_nonneg (x : Int) : 0 ≤ sq x := by
  unfold sq
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h => exact Int.mul_nonneg_of_nonpos_of_nonpos h h

def total (f : Edge → Int) : List Edge → Int
  | [] => 0
  | e :: es => (e.weight : Int)*f e + total f es

def interaction (f : Nat → Int) := total (fun e => 2*(f e.i*f e.j))
def mass (f : Nat → Int) := total (fun e => sq (f e.i)+sq (f e.j))

theorem gap_sub (f : Nat → Int) (es : List Edge) :
    mass f es - interaction f es = total (fun e => sq (f e.i - f e.j)) es := by
  have identity (x y : Int) : sq (x-y) = sq x + sq y - 2*(x*y) := by
    simp only [sq, Int.sub_mul, Int.mul_sub, Int.mul_comm y x]
    omega
  unfold mass interaction
  induction es with
  | nil => rfl
  | cons e es ih =>
    rw [total, total, total, identity, Int.mul_sub]
    omega

theorem gap_add (f : Nat → Int) (es : List Edge) :
    mass f es + interaction f es = total (fun e => sq (f e.i + f e.j)) es := by
  have identity (x y : Int) : sq (x+y) = sq x + sq y + 2*(x*y) := by
    simp only [sq, Int.add_mul, Int.mul_add, Int.mul_comm y x]
    omega
  unfold mass interaction
  induction es with
  | nil => rfl
  | cons e es ih =>
    rw [total, total, total, identity, Int.mul_add _ (_ + _) _]
    omega

private theorem total_sq_nonneg (f : Edge → Int) (es : List Edge) :
    0 ≤ total (fun e => sq (f e)) es := by
  induction es with
  | nil => exact Int.le_refl 0
  | cons e es ih =>
    exact Int.add_nonneg (Int.mul_nonneg (Int.ofNat_nonneg _) (sq_nonneg _)) ih

/-- Two inequalities express the absolute value bound without extra imports. -/
theorem form_bound (f : Nat → Int) (es : List Edge) :
    -mass f es ≤ interaction f es ∧ interaction f es ≤ mass f es := by
  have h := total_sq_nonneg (fun e => f e.i - f e.j) es
  have g := total_sq_nonneg (fun e => f e.i + f e.j) es
  rw [← gap_sub] at h
  rw [← gap_add] at g
  omega

/-- The row sum at k. A loop contributes twice, as it does to the form. -/
def degree (k : Nat) : List Edge → Int
  | [] => 0
  | e :: es => (if k = e.i then (e.weight : Int) else 0) +
      (if k = e.j then (e.weight : Int) else 0) + degree k es

/-- Sum over 0, ..., N-1. For the arithmetic graph set f 0 = 0. -/
def vertices (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => f n + vertices f n

private theorem split (f g : Nat → Int) (N : Nat) :
    vertices (fun k => f k + g k) N = vertices f N + vertices g N := by
  induction N with
  | zero => rfl
  | succ n ih =>
    rw [vertices, ih, vertices, vertices]
    omega

private theorem single (f : Nat → Int) (w : Int) (i N : Nat) :
    vertices (fun k => (if k = i then w else 0)*f k) N =
      if i < N then w*f i else 0 := by
  induction N with
  | zero => rw [vertices, if_neg (by omega : ¬ i < 0)]
  | succ n ih =>
    rw [vertices, ih]
    by_cases h : n = i
    · subst n
      simp
    · rw [if_neg h, Int.zero_mul, Int.zero_add]
      split <;> split <;> omega

theorem regroup (f : Nat → Int) (es : List Edge) (N : Nat)
    (inside : ∀ e ∈ es, e.i < N ∧ e.j < N) :
    mass f es = vertices (fun k => degree k es * sq (f k)) N := by
  induction es with
  | nil =>
    simp only [degree, Int.zero_mul]
    have h : vertices (fun _ => 0) N = 0 := by
      induction N with
      | zero => rfl
      | succ n ih => simp [vertices, ih]
    rw [h]
    rfl
  | cons e es ih =>
    obtain ⟨hi, hj⟩ := inside e (by simp)
    have h := ih (fun a ha => inside a (List.mem_cons_of_mem e ha))
    simp only [degree, Int.add_mul]
    rw [split, split, single, single, if_pos hi, if_pos hj, ← h]
    unfold mass
    rw [total, Int.mul_add]

theorem row_bound (f : Nat → Int) (es : List Edge) (N : Nat) (w : Int)
    (inside : ∀ e ∈ es, e.i < N ∧ e.j < N)
    (rows : ∀ k, k < N → degree k es ≤ w) :
    -(w * vertices (fun k => sq (f k)) N) ≤ interaction f es ∧
    interaction f es ≤ w * vertices (fun k => sq (f k)) N := by
  have h : mass f es ≤ w * vertices (fun k => sq (f k)) N := by
    rw [regroup f es N inside]
    clear inside
    induction N with
    | zero => simp [vertices]
    | succ n ih =>
      rw [vertices, vertices, Int.mul_add]
      exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right (rows n (by omega))
        (sq_nonneg _)) (ih (fun i hi => rows i (by omega)))
  have := form_bound f es
  omega

#print axioms same_hole
#print axioms parity_flip
#print axioms chain
#print axioms overlap
#print axioms to_one
#print axioms connected
#print axioms gap_sub
#print axioms gap_add
#print axioms form_bound
#print axioms regroup
#print axioms row_bound

end PrimeSieve.SharedGraph
