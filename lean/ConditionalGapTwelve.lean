import Init

namespace PrimeSieve.ConditionalGapTwelve

/-! Forward interval verification independent of the inverse-branch calculation.
    The scale is 10^12 for both points and parameters. At every step the parameter
    may be anywhere in [1.53844, 1.53950]. -/

abbrev Box := Int × Int
def unit : Int := 1000000000000
def parLo : Int := 1538440000000
def parHi : Int := 1539500000000

def step (x : Box) : Box :=
  let a := x.1 * x.1
  let b := x.2 * x.2
  let near := if x.1 ≤ 0 ∧ 0 ≤ x.2 then 0 else min a b
  let far := max a b
  let divisor := unit * unit
  (unit - (parHi * far + divisor - 1) / divisor,
   unit - (parLo * near) / divisor)

def twice (x : Box) : Box := step (step x)

/-- The even map is increasing in |x| up to .55 because its first image is
    positive there. The second image of .36 is already strictly positive. -/
theorem conditional_edge :
    step (550000000000, 550000000000) = (534301250000, 534621900000) ∧
      twice (360000000000, 360000000000) = (13196720569, 14214553238) := by
  decide

/-- Lower and upper pointwise estimates for the signed indicator
    1_{x₂<0}(1_{x₁₂<0}-1_{x₆<0}). The input is the initial magnitude. -/
def score (x : Box) : Box :=
  let atTwo := twice x
  let atSix := twice (twice atTwo)
  let atTwelve := twice (twice (twice atSix))
  let low := if atTwo.2 < 0 ∧ atTwelve.2 < 0 ∧ 0 ≤ atSix.1 then 1
             else if atTwo.1 < 0 ∧ atSix.1 < 0 ∧ 0 ≤ atTwelve.2 then -1 else 0
  let high := if atTwo.2 < 0 ∧ atSix.2 < 0 ∧ 0 ≤ atTwelve.1 then -1
              else if atTwo.1 < 0 ∧ atTwelve.1 < 0 ∧ 0 ≤ atSix.2 then 1 else 0
  (low, high)

def weighted (x limits : Box) : Box :=
  let width := x.2 - x.1
  (width * limits.1, width * limits.2)

/-- Add the contributions of adjacent cells. A cell can be accepted early
    when its lower and upper scores agree. -/
def enclosure : Nat → Box → Box
  | 0, x => weighted x (score x)
  | n + 1, x =>
    let limits := score x
    if limits.1 = limits.2 then weighted x limits
    else
      let mid := (x.1 + x.2) / 2
      let left := enclosure n (x.1, mid)
      let right := enclosure n (mid, x.2)
      (left.1 + right.1, left.2 + right.2)

set_option maxRecDepth 16000 in
set_option maxHeartbeats 6500000 in
/-- Dividing by 10^12 gives a strictly positive lower bound for the difference
    of lengths over the whole conditional interval, for every permitted schedule. -/
theorem positive_length_difference :
    enclosure 10 (0, 360000000000) = (4570312500, 36210937500) := by decide

#print axioms conditional_edge
#print axioms positive_length_difference

end PrimeSieve.ConditionalGapTwelve
