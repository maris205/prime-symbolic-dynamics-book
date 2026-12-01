import Init

namespace PrimeSieve.DrivenBandClock

/-- The lower band returns to itself every two steps, even when the map varies. -/
theorem even_steps {band : Nat → Prop}
    (two : ∀ i, band i → band (i + 2)) {t : Nat} (start : band t) (k : Nat) :
    band (t + 2 * k) := by
  induction k with
  | zero => simpa using start
  | succ k ih =>
    have h : t + 2 * (k + 1) = (t + 2 * k) + 2 := by omega
    rw [h]
    exact two _ ih

/-- A negative visit starts in the band, whose next image contains no negative
    visit. Together with two-step invariance this excludes every odd lag. -/
theorem no_odd_return {band hit : Nat → Prop}
    (inside : ∀ i, hit i → band i)
    (two : ∀ i, band i → band (i + 2))
    (positive : ∀ i, band i → ¬ hit (i + 1))
    {t h : Nat} (start : hit t) (odd : h % 2 = 1) : ¬ hit (t + h) := by
  have equal : t + h = (t + 2 * (h / 2)) + 1 := by omega
  rw [equal]
  exact positive _ (even_steps two (inside t start) (h / 2))

/-- A numerator and a denominator, kept unreduced so all iterates are exact. -/
structure Point where
  num : Int
  den : Nat

/-- At parameter c/50, 1 - (c/50)(a/b)^2 = (50 b² - c a²)/(50 b²). -/
def step (c : Int) (x : Point) : Point :=
  let denominator := 50 * x.den * x.den
  ⟨(denominator : Int) - c * x.num * x.num, denominator⟩

def orbit (x : Point) : List Int → List Point
  | [] => [x]
  | c :: cs => x :: orbit (step c x) cs

/-- A single fall from 77/50 to 1 allows a first negative return at lag five. -/
theorem five_step_return :
    let xs := orbit ⟨-27, 50⟩ [77, 50, 77, 77, 77]
    xs.all (fun x => decide (0 < x.den)) = true ∧
      xs.map (fun x => compare x.num 0) = [.lt, .gt, .gt, .gt, .gt, .lt] := by
  decide

/-- In the certified eight-step strip (with time relative to entry), phase 2
    always hits and only phases 0 and 2 can hit. Lag-six pairs correspond
    one-to-one to lag-two pairs with the start translated by six. -/
theorem pair_shift {hit : Nat → Prop}
    (possible : ∀ i, hit i → i % 8 = 0 ∨ i % 8 = 2)
    (phaseTwo : ∀ i, i % 8 = 2 → hit i) (t : Nat) :
    (hit t ∧ hit (t + 6)) ↔ (hit (t + 6) ∧ hit (t + 8)) := by
  constructor
  · intro h
    have a := possible _ h.1
    have b := possible _ h.2
    exact ⟨h.2, phaseTwo _ (by omega)⟩
  · intro h
    have a := possible _ h.1
    have b := possible _ h.2
    exact ⟨phaseTwo _ (by omega), h.1⟩

/-- Both possible interior triple patterns have a forbidden difference four. -/
theorem no_six_triples {hit : Nat → Prop}
    (possible : ∀ i, hit i → i % 8 = 0 ∨ i % 8 = 2) (t : Nat) :
    ¬ (hit t ∧ hit (t + 2) ∧ hit (t + 6)) ∧
    ¬ (hit t ∧ hit (t + 4) ∧ hit (t + 6)) := by
  constructor
  · intro h
    have a := possible _ h.2.1
    have b := possible _ h.2.2
    omega
  · intro h
    have a := possible _ h.1
    have b := possible _ h.2.1
    omega

def window (f : Nat → Nat) (t : Nat) : Nat → Nat
  | 0 => 0
  | w + 1 => window f t w + f (t + w)

private theorem window_append (f : Nat → Nat) (t a b : Nat) :
    window f t (a + b) = window f t a + window f (t + a) b := by
  induction b with
  | zero => simp [window]
  | succ b ih => simp [Nat.add_succ, window, ih, Nat.add_assoc]

/-- Summing the pointwise shift extracts the two strips of width six at the
    boundary; the equality also holds for windows shorter than six. -/
theorem pair_boundary (six two : Nat → Nat) (shift : ∀ i, six i = two (i + 6))
    (t w : Nat) :
    window six t w + window two t 6 = window two t w + window two (t + w) 6 := by
  have shifted : ∀ k, window six t k = window two (t + 6) k := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih =>
      have idx : t + k + 6 = t + 6 + k := by omega
      simp only [window, ih, shift, idx]
  have a := window_append two t 6 w
  have b := window_append two t w 6
  rw [Nat.add_comm 6 w] at a
  rw [shifted]
  omega

/-- Real boxes and parameter bounds have integer endpoints in units of 10⁻⁹. -/
abbrev Box := Int × Int

def scale : Int := 1000000000
def paramLo : Int := 1522350000

def nextBox (lower upper : Int) (box : Box) : Box :=
  let near : Int := if box.1 ≤ 0 ∧ 0 ≤ box.2 then 0
                    else Int.ofNat (min box.1.natAbs box.2.natAbs)
  let far := Int.ofNat (max box.1.natAbs box.2.natAbs)
  let divisor := scale * scale
  (scale - (upper * far * far + divisor - 1) / divisor,
   scale - (lower * near * near) / divisor)

def imageBox (lower upper : Int) : Nat → Box → Box
  | 0, box => box
  | n + 1, box => imageBox lower upper n (nextBox lower upper box)

/-- Cell 300, including the outward parameter allowance of section 6.8.
    The last image is strictly inside the starting radius 12280000. -/
theorem cell300 :
    let atStep := fun n => imageBox paramLo (paramLo + 1010) n (-12280000, 12280000)
    0 < (atStep 1).1 ∧ (atStep 2).2 < 0 ∧ 0 < (atStep 3).1 ∧
      0 < (atStep 4).1 ∧ 0 < (atStep 5).1 ∧
      0 < (atStep 6).1 ∧ 0 < (atStep 7).1 ∧
      atStep 8 = (-3170757, 12058467) := by decide

set_option maxRecDepth 4096 in
/-- The narrow parameter box contains both phases of the alternating schedule.
    Starting at each endpoint of [-.002,-.001], the 16-step images lie on
    opposite sides of the diagonal. The entire segment has a positive 8-step image. -/
theorem sixteen_step_boxes :
    let image := imageBox paramLo (paramLo + 1)
    image 16 (0, 0) = (-2558877, -2558502) ∧
      image 16 (-2000000, -2000000) = (-1597425, -1596922) ∧
      image 16 (-1000000, -1000000) = (-2315456, -2314928) ∧
      image 8 (-2000000, -1000000) = (11626357, 11929973) := by decide

/-- Nine outward-rounded enclosures for arbitrary parameters in the same
    interval at every step. The only negative phases in the cycle are 0 and 2.
    The eighth image is strictly inside the initial box. -/
theorem eight_phase_boxes :
    (List.range 9).map (fun n => imageBox 1521800000 1521802000 n (-520000, -290000)) =
      [(-520000, -290000), (999999588, 999999873), (-521801614, -521798746),
       (585648431, 585653532), (478037041, 478046820), (652224472, 652239158),
       (352601203, 352631208), (810765794, 810798246), (-423194, -341796)] := by
  decide

def negativePhase (t : Nat) : Bool := decide (t % 8 = 0 ∨ t % 8 = 2)

/-- The product of the eight upper derivative bounds is below 0.105.
    Each derivative numerator is scaled by 10^18. -/
theorem eight_step_derivative_bound :
    let product := (List.range 8).foldl (fun acc n =>
      let box := imageBox 1521800000 1521802000 n (-520000, -290000)
      acc * (2 * 1521802000 * max box.1.natAbs box.2.natAbs)) 1
    1000 * product < 105 * (10^18 : Nat)^8 := by decide

def pairPhaseCount (h : Nat) : Nat :=
  ((List.range 8).filter fun t => negativePhase t && negativePhase (t + h)).length

/-- With equal mass on all eight phases there is one pair per eight starts
    for every lag congruent to two modulo four. -/
theorem one_pair_per_eight {h : Nat} (hh : h % 4 = 2) : pairPhaseCount h = 1 := by
  have same : (fun t => negativePhase t && negativePhase (t + h)) =
      (fun t => negativePhase t && negativePhase (t + h % 8)) := by
    funext t
    have m : (t + h) % 8 = (t + h % 8) % 8 := by omega
    simp only [negativePhase, m]
  unfold pairPhaseCount
  rw [same]
  have residues : h % 8 = 2 ∨ h % 8 = 6 := by omega
  rcases residues with h₂ | h₆
  · rw [h₂]
    decide
  · rw [h₆]
    decide

#print axioms no_odd_return
#print axioms five_step_return
#print axioms pair_shift
#print axioms no_six_triples
#print axioms pair_boundary
#print axioms cell300
#print axioms sixteen_step_boxes
#print axioms eight_phase_boxes
#print axioms eight_step_derivative_bound
#print axioms one_pair_per_eight

end PrimeSieve.DrivenBandClock
