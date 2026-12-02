import Init

/-! Sixteen- and twenty-eight-step sign words with equal pair counts at every
lag and opposite conditional triple-return contrasts. All coordinates and
parameter endpoints below have denominator 1000. -/
namespace PrimeSieve.HomometricReturns

abbrev Box := Int × Int

def minusBoxes : List Box :=
  [(-518, -509), (589, 598), (452, 463), (672, 683),
   (285, 301), (862, 874), (-171, -149), (956, 965),
   (-427, -413), (721, 735), (173, 196), (942, 953),
   (-391, -372), (767, 785), (55, 90), (988, 995)]

def plusBoxes : List Box :=
  [(-505, -495), (610, 621), (410, 424), (726, 739),
   (164, 184), (949, 958), (-406, -392), (748, 761),
   (112, 134), (973, 980), (-473, -461), (658, 670),
   (313, 330), (834, 848), (-103, -75), (984, 991)]

def boxAt (period : Nat) (cycle : List Box) (t : Nat) : Box :=
  cycle.getD (t % period) (0, 0)

/-- Differences between the extremes of the next box and the two worst-case
image endpoints for 1538/1000 ≤ u ≤ 1540/1000, in units of 10⁻⁹.
Each input box lies entirely on one side of zero, as checked below. -/
def coverMargins (current next : Box) : Int × Int :=
  let d : Int := 1000
  let near : Int := Int.ofNat (min current.1.natAbs current.2.natAbs)
  let far : Int := Int.ofNat (max current.1.natAbs current.2.natAbs)
  (next.1 * d * d - d * d * d + 1538 * far * far,
   d * d * d - 1540 * near * near - next.2 * d * d)

def checkCycle (period : Nat) (cycle : List Box) (leftSlack rightSlack : Int) : Bool :=
  decide (cycle.length = period) && (List.range period).all (fun t =>
    let current := boxAt period cycle t
    let margin := coverMargins current (boxAt period cycle (t + 1))
    decide (current.1 < current.2 ∧ (current.2 < 0 ∨ 0 < current.1) ∧
            leftSlack ≤ margin.1 ∧ rightSlack ≤ margin.2))

/-- Strict coverage of the following phase by each same-sign monotone branch,
including the closing step from phase 15 to phase 0. -/
theorem covering_boxes :
    checkCycle 16 minusBoxes 457800 341500 = true ∧
    checkCycle 16 plusBoxes 316642 337500 = true := by decide

def minusNeg : List Nat := [0, 6, 8, 12]
def plusNeg : List Nat := [0, 6, 10, 14]

def negativePhases (period : Nat) (cycle : List Box) : List Nat :=
  (List.range period).filter (fun t => decide ((boxAt period cycle t).2 < 0))

theorem negative_phases :
    negativePhases 16 minusBoxes = minusNeg ∧
    negativePhases 16 plusBoxes = plusNeg := by decide

def hit (period : Nat) (neg : List Nat) (t : Nat) : Bool := neg.contains (t % period)

/-- Every absolute phase at which all indicated offsets are negative. -/
def starts (period : Nat) (neg offsets : List Nat) : List Nat :=
  (List.range period).filter (fun t => offsets.all (fun h => hit period neg (t + h)))

theorem conditional_starts :
    starts 16 minusNeg [0, 2] = [6] ∧
    starts 16 minusNeg [0, 2, 6] = [6] ∧
    starts 16 minusNeg [0, 2, 12] = [] ∧
    starts 16 plusNeg [0, 2] = [14] ∧
    starts 16 plusNeg [0, 2, 6] = [] ∧
    starts 16 plusNeg [0, 2, 12] = [14] := by decide

/-- A shift preserves the word if it preserves every phase. -/
def symmetries (period : Nat) (neg : List Nat) : List Nat :=
  let phases := List.range period
  phases.filter (fun h => phases.all (fun t => hit period neg (t + h) == hit period neg t))

theorem primitive_words :
    symmetries 16 minusNeg = [0] ∧ symmetries 16 plusNeg = [0] := by decide

/-- Translation by 12 turns the complement inside the eight even phases into
the other negative set. The inverse translation is addition by 4. -/
theorem complement_translation :
    (List.range 16).filter (fun t => decide (t % 2 = 0) && !(hit 16 minusNeg (t + 4))) = plusNeg := by
  decide

def pairTable (period : Nat) (neg : List Nat) : List Nat :=
  (List.range period).map (fun h => (starts period neg [0, h]).length)

def commonTable : List Nat := [4, 0, 1, 0, 2, 0, 2, 0, 2, 0, 2, 0, 2, 0, 1, 0]

theorem homometric_tables :
    pairTable 16 minusNeg = commonTable ∧ pairTable 16 plusNeg = commonTable := by decide

/-- Reduction of a signed lag to its representative modulo the word length. -/
theorem signed_shift (t h : Int) : (t + h) % 16 = (t + h % 16) % 16 := by omega

def signedPairCount (period : Nat) (neg : List Nat) (h : Int) : Nat :=
  (pairTable period neg).getD (h % (period : Int)).toNat 0

theorem homometric_all_lags (h : Int) :
    signedPairCount 16 minusNeg h = signedPairCount 16 plusNeg h := by
  unfold signedPairCount
  rw [homometric_tables.1, homometric_tables.2]

#print axioms covering_boxes
#print axioms conditional_starts
#print axioms primitive_words
#print axioms homometric_all_lags

/-! These 28-step words reverse the contrast on both sides of the conditioned
pair. They represent different cycles even up to translation and reflection. -/
namespace TwoSided

def minusBoxes : List Box :=
  [(-465, -460), (668, 673), (305, 312), (851, 856),
   (-125, -116), (976, 979), (-473, -468), (657, 662),
   (326, 335), (828, 836), (-73, -56), (992, 995),
   (-521, -517), (583, 588), (469, 475), (654, 660),
   (332, 340), (823, 830), (-58, -44), (995, 997),
   (-528, -525), (572, 575), (492, 496), (622, 626),
   (398, 404), (750, 755), (124, 133), (973, 976)]

def plusBoxes : List Box :=
  [(-89, -76), (988, 991), (-509, -505), (602, 606),
   (436, 441), (702, 707), (233, 240), (912, 916),
   (-288, -281), (873, 878), (-183, -174), (949, 953),
   (-396, -389), (759, 766), (98, 112), (981, 985),
   (-490, -485), (632, 637), (377, 384), (774, 781),
   (62, 77), (991, 994), (-519, -515), (586, 590),
   (466, 471), (660, 665), (320, 328), (835, 842)]

def minusNeg : List Nat := [0, 4, 6, 10, 12, 18, 20]
def plusNeg : List Nat := [0, 2, 8, 10, 12, 16, 22]

theorem covering_boxes :
    checkCycle 28 minusBoxes 19272 18560 = true ∧
    checkCycle 28 plusBoxes 118802 80240 = true := by decide

theorem negative_phases :
    negativePhases 28 minusBoxes = minusNeg ∧
    negativePhases 28 plusBoxes = plusNeg := by decide

theorem primitive_words :
    symmetries 28 minusNeg = [0] ∧ symmetries 28 plusNeg = [0] := by decide

/-- The translated and reflected comparisons are exhaustive over the 28
rotation parameters. All subtractions occur at t < 28, so h+28-t ≥ 0. -/
theorem no_dihedral_equivalence :
    let phases := List.range 28
    phases.filter (fun h => phases.all (fun t =>
      hit 28 minusNeg t == hit 28 plusNeg (h + t))) = [] ∧
    phases.filter (fun h => phases.all (fun t =>
      hit 28 minusNeg t == hit 28 plusNeg (h + 28 - t))) = [] := by decide

def commonTable : List Nat :=
  [7, 0, 3, 0, 2, 0, 4, 0, 4, 0, 3, 0, 3, 0,
   4, 0, 3, 0, 3, 0, 4, 0, 4, 0, 2, 0, 3, 0]

theorem homometric_tables :
    pairTable 28 minusNeg = commonTable ∧ pairTable 28 plusNeg = commonTable := by decide

theorem signed_shift (t h : Int) : (t + h) % 28 = (t + h % 28) % 28 := by omega

theorem homometric_all_lags (h : Int) :
    signedPairCount 28 minusNeg h = signedPairCount 28 plusNeg h := by
  unfold signedPairCount
  rw [homometric_tables.1, homometric_tables.2]

/-- Right and left extensions use [0,2,h] and [0,h-2,h] respectively. -/
theorem conditional_starts :
    starts 28 minusNeg [0, 2] = [4, 10, 18] ∧
    starts 28 minusNeg [0, 2, 6] = [4] ∧
    starts 28 minusNeg [0, 4, 6] = [0, 6] ∧
    starts 28 minusNeg [0, 2, 12] = [] ∧
    starts 28 minusNeg [0, 10, 12] = [0] ∧
    starts 28 plusNeg [0, 2] = [0, 8, 10] ∧
    starts 28 plusNeg [0, 2, 6] = [10] ∧
    starts 28 plusNeg [0, 4, 6] = [] ∧
    starts 28 plusNeg [0, 2, 12] = [0, 10] ∧
    starts 28 plusNeg [0, 10, 12] = [0] := by decide

#print axioms covering_boxes
#print axioms negative_phases
#print axioms primitive_words
#print axioms no_dihedral_equivalence
#print axioms homometric_all_lags
#print axioms conditional_starts

end TwoSided
end PrimeSieve.HomometricReturns
