import Init

/-!
Finite arithmetic coding of the two odd integers 2*d+1 and 2*d+3.
All comparisons of endpoints use integer numerators at a common scale.
No convergence, probabilistic independence or spectral statement is assumed.
-/
namespace PrimeSieve.OriginCode

/-- A hit at the fixed origin. No earlier deletion suppresses this bit. -/
def hit (d q : Nat) : Bool := decide (q ∣ 2*d+1 ∨ q ∣ 2*d+3)

private theorem reduce (d q k : Nat) :
    (2*d+k) % q = (2*(d%q)+k) % q := by
  have h : 2*d+k = 2*(d%q)+k+q*(2*(d/q)) := by
    have h' := congrArg (fun x => 2*x) (Nat.mod_add_div d q)
    dsimp at h'
    rw [Nat.mul_add, Nat.mul_left_comm 2 q] at h'
    omega
  rw [h, Nat.add_mul_mod_self_left]

/-- The two residue classes are a and a-1 when q=2a+1. -/
theorem hit_classes (d a : Nat) (ha : 0 < a) :
    hit d (2*a+1) = true ↔
      d % (2*a+1) = a ∨ d % (2*a+1) = a-1 := by
  simp only [hit, decide_eq_true_eq, Nat.dvd_iff_mod_eq_zero]
  rw [reduce d _ 1, reduce d _ 3]
  have h := Nat.mod_lt d (show 0 < 2*a+1 by omega)
  generalize d % (2*a+1) = r at *
  have first : (2*r+1) % (2*a+1) = 0 ↔ r = a := by
    by_cases lo : 2*r+1 < 2*a+1
    · rw [Nat.mod_eq_of_lt lo]
      omega
    · rw [Nat.mod_eq_sub_mod (show 2*r+1 ≥ 2*a+1 by omega),
          Nat.mod_eq_of_lt (show 2*r+1-(2*a+1) < 2*a+1 by omega)]
      omega
  have second : (2*r+3) % (2*a+1) = 0 ↔ r = a-1 := by
    by_cases lo : 2*r+3 < 2*a+1
    · rw [Nat.mod_eq_of_lt lo]
      omega
    · rw [Nat.mod_eq_sub_mod (show 2*r+3 ≥ 2*a+1 by omega)]
      by_cases mid : 2*r+3-(2*a+1) < 2*a+1
      · rw [Nat.mod_eq_of_lt mid]
        omega
      · rw [Nat.mod_eq_sub_mod (show 2*r+3-(2*a+1) ≥ 2*a+1 by omega),
            Nat.mod_eq_of_lt (show 2*r+3-(2*a+1)-(2*a+1) < 2*a+1 by omega)]
        omega
  rw [first, second]

theorem miss_large {d q : Nat} (h : 2*d+3 < q) : hit d q = false := by
  have h₁ : ¬ q ∣ 2*d+1 := fun hd => by
    have := Nat.le_of_dvd (by omega) hd
    omega
  have h₂ : ¬ q ∣ 2*d+3 := fun hd => by
    have := Nat.le_of_dvd (by omega) hd
    omega
  simp [hit, h₁, h₂]

/-- The closed interval [left, left+width]/den, before cancellation. -/
structure Cell where
  left : Nat
  width : Nat
  den : Nat

def Cell.right (c : Cell) := c.left + c.width

def unit : Cell := ⟨0, 1, 1⟩

def step (q : Nat) (bit : Bool) (c : Cell) : Cell :=
  if bit then ⟨q*c.left+(q-2)*c.width, 2*c.width, q*c.den⟩
  else ⟨q*c.left, (q-2)*c.width, q*c.den⟩

/-- At scale q the two subintervals exactly meet and cover their parent. -/
theorem split_cell {q : Nat} (hq : 2 < q) (c : Cell) :
    (step q false c).left = q*c.left ∧
    (step q false c).right = (step q true c).left ∧
    (step q true c).right = q*c.right := by
  refine ⟨rfl, rfl, ?_⟩
  change q*c.left+(q-2)*c.width+2*c.width = q*(c.left+c.width)
  rw [Nat.add_assoc, ← Nat.add_mul, Nat.sub_add_cancel (by omega), Nat.mul_add]

def run (f : Nat → Bool) : List Nat → Cell → Cell
  | [], c => c
  | q :: qs, c => run f qs (step q (f q) c)

def scale : List Nat → Nat
  | [] => 1
  | q :: qs => scale qs * q

def mass (f : Nat → Bool) : List Nat → Nat
  | [] => 1
  | q :: qs => mass f qs * (if f q then 2 else q-2)

theorem coordinates (f : Nat → Bool) (qs : List Nat) (c : Cell) :
    (run f qs c).den = scale qs*c.den ∧
    (run f qs c).width = mass f qs*c.width := by
  induction qs generalizing c with
  | nil => simp [run, scale, mass]
  | cons q qs ih =>
    obtain ⟨hd, hw⟩ := ih (step q (f q) c)
    rw [run, hd, hw, scale, mass, Nat.mul_assoc, Nat.mul_assoc]
    cases f q <;> exact ⟨rfl, rfl⟩

theorem positive (f : Nat → Bool) {qs : List Nat} (h : ∀ q ∈ qs, 2 < q) :
    0 < scale qs ∧ 0 < mass f qs := by
  induction qs with
  | nil => simp [scale, mass]
  | cons q qs ih =>
    obtain ⟨hq, hs⟩ := List.forall_mem_cons.mp h
    obtain ⟨hp, hm⟩ := ih hs
    rw [scale, mass]
    exact ⟨Nat.mul_pos hp (by omega), Nat.mul_pos hm (by split <;> omega)⟩

/-- Any suffix refines the old interval. -/
theorem nested (f : Nat → Bool) {qs : List Nat} (h : ∀ q ∈ qs, 2 < q) (c : Cell) :
    scale qs*c.left ≤ (run f qs c).left ∧
    (run f qs c).right ≤ scale qs*c.right := by
  induction qs generalizing c with
  | nil => simp [run, scale]
  | cons q qs ih =>
    obtain ⟨hq, hs⟩ := List.forall_mem_cons.mp h
    obtain ⟨lo, hi⟩ := ih hs (step q (f q) c)
    rw [run, scale, Nat.mul_assoc, Nat.mul_assoc]
    refine ⟨Nat.le_trans (Nat.mul_le_mul_left _ ?_) lo,
            Nat.le_trans hi (Nat.mul_le_mul_left _ ?_)⟩
    · cases f q <;> simp [step, Nat.le_add_right]
    · obtain ⟨_, hm, hr⟩ := split_cell hq c
      cases f q
      · rw [hm, ← hr]
        exact Nat.le_add_right _ _
      · exact Nat.le_of_eq hr

/-- The two suffixes may have different bits, even at every later stage. -/
theorem ordered {q : Nat} (hq : 2 < q) {qs : List Nat} (hs : ∀ r ∈ qs, 2 < r)
    (f g : Nat → Bool) (c : Cell) (hc : 0 < c.width) :
    (run f qs (step q false c)).left < (run g qs (step q true c)).left := by
  let a := step q false c
  let b := step q true c
  have hw : 0 < (run f qs a).width := by
    rw [(coordinates f qs a).2]
    exact Nat.mul_pos (positive f hs).2 (Nat.mul_pos (by omega) hc)
  have h₁ := (nested f hs a).2
  have h₂ := (nested g hs b).1
  have hm : a.right = b.left := (split_cell hq c).2.1
  rw [hm] at h₁
  exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right hw) (Nat.le_trans h₁ h₂)

theorem all_miss (f : Nat → Bool) {qs : List Nat} (h : ∀ q ∈ qs, f q = false)
    (c : Cell) : (run f qs c).left = scale qs*c.left := by
  induction qs generalizing c with
  | nil => simp [run, scale]
  | cons q qs ih =>
    obtain ⟨hq, hs⟩ := List.forall_mem_cons.mp h
    rw [run, hq, ih hs, scale, Nat.mul_assoc]
    rfl

theorem append_run (f : Nat → Bool) (qs rs : List Nat) (c : Cell) :
    run f (qs ++ rs) c = run f rs (run f qs c) := by
  induction qs generalizing c with
  | nil => rfl
  | cons q qs ih => rw [List.cons_append, run, ih, run]

/-- Any finite extension above 2*d+3 fixes the rational left endpoint. -/
theorem origin_tail (d : Nat) (qs rs : List Nat) (h : ∀ r ∈ rs, 2*d+3 < r) :
    (run (hit d) (qs ++ rs) unit).left * (run (hit d) qs unit).den =
    (run (hit d) qs unit).left * (run (hit d) (qs ++ rs) unit).den := by
  rw [append_run, all_miss _ (fun q hq => miss_large (h q hq)),
      (coordinates (hit d) rs _).1, Nat.mul_assoc, Nat.mul_left_comm]

/-- On a common finite mesh the left endpoint identifies every hit bit. -/
theorem same_code_iff (f g : Nat → Bool) {qs : List Nat} (h : ∀ q ∈ qs, 2 < q)
    (c : Cell) (hc : 0 < c.width) :
    (run f qs c).left = (run g qs c).left ↔ ∀ q ∈ qs, f q = g q := by
  induction qs generalizing c with
  | nil => simp [run]
  | cons q qs ih =>
    obtain ⟨hq, hs⟩ := List.forall_mem_cons.mp h
    have hw : 0 < (step q (f q) c).width := by
      cases f q <;> exact Nat.mul_pos (by omega) hc
    rw [run, run, List.forall_mem_cons]
    constructor
    · intro eq
      have same : f q = g q := by
        cases hf : f q <;> cases hg : g q
        · rfl
        · rw [hf, hg] at eq
          exact False.elim (Nat.ne_of_lt (ordered hq hs f g c hc) eq)
        · rw [hf, hg] at eq
          exact False.elim (Nat.ne_of_lt (ordered hq hs g f c hc) eq.symm)
        · rfl
      rw [← same] at eq
      exact ⟨same, (ih hs _ hw).mp eq⟩
    · rintro ⟨same, rest⟩
      rw [← same]
      exact (ih hs _ hw).mpr rest

/-- Translating by any common multiple of the layers leaves the whole cell fixed. -/
theorem periodic (d m : Nat) (qs : List Nat) (h : ∀ q ∈ qs, q ∣ m) (c : Cell) :
    run (hit (d+m)) qs c = run (hit d) qs c := by
  induction qs generalizing c with
  | nil => rfl
  | cons q qs ih =>
    obtain ⟨hq, hs⟩ := List.forall_mem_cons.mp h
    have h₂ : q ∣ 2*m := Nat.dvd_trans hq (Nat.dvd_mul_left _ _)
    have hb : hit (d+m) q = hit d q := by
      simp only [hit, Nat.mul_add 2 d m, Nat.add_right_comm (2*d) (2*m),
                 ← Nat.dvd_add_iff_left h₂]
    rw [run, hb, ih hs, run]

/-- Example: 2*d+3 has factor 3 and 2*d+1 has factor 7. Both are recorded. -/
theorem repeated_hit : hit 46875 3 = true ∧ hit 46875 7 = true ∧
    (run (hit 46875) [3,5,7] unit).left = 65 ∧
    (run (hit 46875) [3,5,7] unit).width = 12 ∧
    (run (hit 46875) [3,5,7] unit).den = 105 := by decide

/-- These two distances have different endpoint pairs and identical bits up to 31.
The larger layers are handled by collision_tail. -/
def through31 : List Nat := [3,5,7,11,13,17,19,23,29,31]

theorem collision_prefix :
    run (hit 45) through31 unit = run (hit 759) through31 unit ∧
    (run (hit 45) through31 unit).left * 203408205 =
    (run (hit 45) through31 unit).den * 143850281 := by
  exact ⟨rfl, rfl⟩

/-- Euclid's product property for q suffices to exclude all larger hits. -/
theorem collision_tail {q : Nat} (hq : 31 < q)
    (prime : ∀ a b : Nat, q ∣ a*b → q ∣ a ∨ q ∣ b) :
    hit 45 q = false ∧ hit 759 q = false := by
  have small (x : Nat) (hx : 0 < x) (hy : x ≤ 31) : ¬ q ∣ x := by
    intro hd
    have := Nat.le_of_dvd hx hd
    omega
  have no3 := small 3 (by decide) (by decide)
  have no7 := small 7 (by decide) (by decide)
  have no13 := small 13 (by decide) (by decide)
  have no31 := small 31 (by decide) (by decide)
  have noMul {a b : Nat} (ha : ¬ q ∣ a) (hb : ¬ q ∣ b) : ¬ q ∣ a*b :=
    fun hd => (prime a b hd).elim ha hb
  have h₁ : ¬ q ∣ 2*45+1 := noMul no7 no13
  have h₂ : ¬ q ∣ 2*45+3 := noMul no3 no31
  have h₃ : ¬ q ∣ 2*759+1 := noMul (noMul no7 no7) no31
  have h₄ : ¬ q ∣ 2*759+3 := noMul (noMul no3 no13) (noMul no3 no13)
  simp [hit, h₁, h₂, h₃, h₄]

#print axioms hit_classes
#print axioms split_cell
#print axioms coordinates
#print axioms positive
#print axioms nested
#print axioms ordered
#print axioms same_code_iff
#print axioms origin_tail
#print axioms periodic
#print axioms repeated_hit
#print axioms collision_prefix
#print axioms collision_tail

end PrimeSieve.OriginCode
