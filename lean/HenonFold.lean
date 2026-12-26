import Init

/-!
Nonlocal Hénon matching. The inputs of a step are centered integer residues.
The return is a composition of permutations, with arbitrary integer kicks.
The four-row check uses the two-channel reference table, M = 1024, X = 21340.
-/

namespace PrimeSieve.HenonFold

/-! Target parent and waiting time. -/

def target (k v : Nat) := 2^k * (2*v+1) + 1

theorem target_parent {k : Nat} (hk : 0 < k) (v : Nat) :
    target k v / 2^k = 2*v+1 := by
  have h : 1 < 2^k := by
    cases k with
    | zero => omega
    | succ n =>
      have := Nat.two_pow_pos n
      rw [Nat.pow_succ]
      omega
  unfold target
  rw [Nat.add_comm, Nat.add_mul_div_left _ _ (Nat.two_pow_pos k),
      Nat.div_eq_of_lt h, Nat.zero_add]

/-- A row whose path contains a source cannot visit its delayed target. -/
theorem no_self {k : Nat} (hk : 0 < k) (u v : Nat) :
    (target k v / 2^k) % 2 = 1 ∧ target k v / 2^k ≠ 2*u := by
  rw [target_parent hk]
  omega

/-- The last two one-bits determine the delay, even if the target did
    not come from a sibling angular cell. -/
theorem target_unique {k l v w : Nat} (h : target k v = target l w) :
    k = l ∧ v = w := by
  unfold target at h
  have e := Nat.add_right_cancel h
  clear h
  induction k generalizing l with
  | zero =>
    cases l with
    | zero => simp at e; omega
    | succ l =>
      rw [Nat.pow_succ, Nat.mul_comm (2^l) 2, Nat.mul_assoc] at e
      simp only [Nat.pow_zero, Nat.one_mul] at e
      omega
  | succ k ih =>
    rw [Nat.pow_succ, Nat.mul_comm (2^k) 2, Nat.mul_assoc] at e
    cases l with
    | zero =>
      simp only [Nat.pow_zero, Nat.one_mul] at e
      omega
    | succ l =>
      rw [Nat.pow_succ, Nat.mul_comm (2^l) 2, Nat.mul_assoc (2:Nat) (2^l)] at e
      have t := ih (l := l) (by omega)
      omega

/-! Reversible motion on a finite tile. -/

abbrev Cell (r : Int) := {i : Int // 0 ≤ i + r/2 ∧ i + r/2 < r}
abbrev Tile (r : Int) := Cell r × Cell r
abbrev Kick := Int → Int

section
variable {r : Int} (hr : 0 < r)

def center (x : Int) : Cell r :=
  ⟨(x + r/2) % r - r/2, by
    have := Int.emod_nonneg (x + r/2) (show r ≠ 0 by omega)
    have := Int.emod_lt_of_pos (x + r/2) hr
    omega⟩

private theorem center_cell (i : Cell r) : center hr i.val = i := by
  apply Subtype.eq
  change (i.val + r/2) % r - r/2 = i.val
  rw [Int.emod_eq_of_lt i.property.1 i.property.2]
  omega

private theorem center_mod (x : Int) : (center hr x).val % r = x % r := by
  change ((x + r/2) % r - r/2) % r = x % r
  rw [Int.sub_emod, Int.emod_emod, ← Int.sub_emod, Int.add_sub_cancel]

private theorem center_congr {x y : Int} (he : x % r = y % r) :
    center hr x = center hr y := by
  apply Subtype.eq
  change (x + r/2) % r - r/2 = (y + r/2) % r - r/2
  rw [Int.add_emod x, Int.add_emod y, he]

def reflect (g : Int) (j : Cell r) := center hr (g - j.val)

private theorem reflect_twice (g : Int) (j : Cell r) :
    reflect hr g (reflect hr g j) = j := by
  unfold reflect
  apply Eq.trans _ (center_cell hr j)
  apply center_congr
  rw [Int.sub_emod, center_mod, ← Int.sub_emod,
      show g - (g - j.val) = j.val by omega]

def step (g : Kick) (z : Tile r) : Tile r :=
  (reflect hr (g z.1.val) z.2, z.1)

def back (g : Kick) (z : Tile r) : Tile r :=
  (z.2, reflect hr (g z.2.val) z.1)

theorem step_inverse (g : Kick) (z : Tile r) :
    back hr g (step hr g z) = z ∧ step hr g (back hr g z) = z := by
  cases z
  simp only [step, back, reflect_twice, and_self]

def drive (gs : List Kick) (z : Tile r) : Tile r :=
  gs.foldl (fun p g => step hr g p) z

def undo (gs : List Kick) (z : Tile r) : Tile r :=
  gs.reverse.foldl (fun p g => back hr g p) z

theorem drive_inverse (gs : List Kick) (z : Tile r) :
    undo hr gs (drive hr gs z) = z ∧ drive hr gs (undo hr gs z) = z := by
  induction gs generalizing z with
  | nil => exact ⟨rfl, rfl⟩
  | cons g tail ih =>
    have h (x : Tile r) : undo hr (g :: tail) x = back hr g (undo hr tail x) := by
      simp [undo, List.reverse_cons, List.foldl_append]
    rw [h, h]
    change back hr g (undo hr tail (drive hr tail (step hr g z))) = z ∧
           drive hr tail (step hr g (back hr g (undo hr tail z))) = z
    rw [(ih _).1, (step_inverse hr g _).1, (step_inverse hr g _).2, (ih z).2]
    exact ⟨rfl, rfl⟩

end

/-! Exact tile and trajectory of the lag-two witness. -/

/-- r = 4, K = 1, α = b/50. Integer division is floor division. -/
def kick4 (b : Int) (x : Int) := (75 - b*x*x) / 50

def point4 (x y : Int) : Tile 4 := (center (by decide) x, center (by decide) y)

theorem orbit4 :
    step (by decide) (kick4 51) (point4 (-1) (-1)) = point4 1 (-1) ∧
    drive (by decide) [kick4 51, kick4 53] (point4 (-1) (-1)) = point4 1 1 ∧
    target 2 12 = 101 := by decide

/-- For M = 1024, only (source layer, delay) = (6,1), (6,2), (7,1)
    have r ≥ 4. The targets at layer 7 have suffix 11 and those at layer 8
    have suffix 11 or 101. All non-target physical signs begin positive. -/
def neg (flip : Bool) (ell p a : Nat) : Bool :=
  let dst := ((ell == 7 || ell == 8) && a % 4 == 3) || (ell == 8 && a % 8 == 5)
  let selected := (ell == 6 && p == 5 && a == 8) || (ell == 8 && p == 3 && a == 101)
  xor dst (flip && selected)

def path (flip : Bool) (n : Nat) : Nat → Nat
  | 0 => 0
  | l+1 =>
    let d := 2^l
    let a := path flip n l
    let i := n-1024
    let turn := neg flip (l+1) (i/(2*d)) a
    2*a + if xor (i/d % 2 == 1) turn then 1 else 0

def ranks (flip : Bool) :=
  (path flip 1346 10, path flip 1378 10, path flip 1875 10, path flip 2003 10)

theorem rank_change :
    ranks false = (266, 286, 815, 811) ∧ ranks true = (286, 266, 811, 815) := by
  decide

/-- A certificate for the floor of 2 M L in the two-channel table.
    Checking the two squares avoids evaluating a square root. -/
def bounds (n t : Nat) : Bool :=
  let p := 2*(2*n-1)*(2*n)
  let q := 4*n-1
  let rad := 4096^2*((21340*q)^2 - p^2)
  (t*p)^2 ≤ rad && rad < ((t+1)*p)^2

theorem floor_bounds :
    bounds 1346 32216 ∧ bounds 1378 31455 ∧
    bounds 1875 22949 ∧ bounds 2003 21434 := by
  decide

def count (t : Int) (v : Nat) : Int :=
  (t - (2*(v:Int)+1))/4096 + (t + (2*(v:Int)+1))/4096 + 1

def rows (flip : Bool) :=
  (count 32216 (path flip 1346 10), count 31455 (path flip 1378 10),
   count 22949 (path flip 1875 10), count 21434 (path flip 2003 10))

theorem row_counts :
    rows false = (15, 15, 12, 10) ∧ rows true = (16, 15, 11, 10) := by
  decide

def first (flip : Bool) : Int := (rows flip).1 + (rows flip).2.1
def last (flip : Bool) : Int := (rows flip).2.2.1 + (rows flip).2.2.2

/-- Four times covariance under a single fair flip, in integer units. -/
def cov4 (f g : Bool → Int) : Int :=
  (f true - f false)*(g true - g false)

theorem cancellation :
    cov4 first first = 1 ∧ cov4 last last = 1 ∧ cov4 first last = -1 ∧
    first false + last false = first true + last true := by
  decide

/-- The total swing left by an arbitrary second response. -/
theorem swing_gap (s t : Int) : s.natAbs ≤ (s+t).natAbs + t.natAbs := by
  have h := Int.natAbs_add_le (s+t) (-t)
  rw [Int.natAbs_neg, show s+t + -t = s by omega] at h
  exact h

#print axioms target_parent
#print axioms no_self
#print axioms target_unique
#print axioms step_inverse
#print axioms drive_inverse
#print axioms orbit4
#print axioms rank_change
#print axioms floor_bounds
#print axioms row_counts
#print axioms cancellation
#print axioms swing_gap

end PrimeSieve.HenonFold
