import Init

namespace PrimeSieve.DriftingGapSupport

/-- Interval endpoints and parameters have the common denominator 10^9. -/
def scale : Int := 1000000000
abbrev Box := Int × Int

def stepBox (lo hi : Int) (box : Box) : Box :=
  let near : Int := if box.1 ≤ 0 ∧ 0 ≤ box.2 then 0
                    else Int.ofNat (min box.1.natAbs box.2.natAbs)
  let far : Int := Int.ofNat (max box.1.natAbs box.2.natAbs)
  let divisor := scale * scale
  (scale - (hi * far * far + divisor - 1) / divisor,
   scale - (lo * near * near) / divisor)

def boxes (lo hi : Int) : Nat → Box → List Box
  | 0, box => [box]
  | n + 1, box => box :: boxes lo hi n (stepBox lo hi box)

def radius (i : Nat) : Int := 5500000 + 22600 * (i : Int)

def cellOK (i : Nat) : Bool :=
  let lo : Int := 1522050000 + 1000 * (i : Int)
  let r := radius i
  match boxes lo (lo + 1010) 8 (-r, r) with
  | [_, b₁, b₂, b₃, b₄, b₅, b₆, b₇, b₈] =>
    decide (0 < b₁.1 ∧ b₂.2 < 0 ∧ 0 < b₃.1 ∧ 0 < b₄.1 ∧
      0 < b₅.1 ∧ 0 < b₆.1 ∧ 0 < b₇.1 ∧
      -r + 318273 ≤ b₈.1 ∧ b₈.2 ≤ r - 171767)
  | _ => false

set_option maxRecDepth 16000 in
set_option maxHeartbeats 8000000 in
theorem checked_cells : (List.range 625).all cellOK = true := by decide

/-- A hit at phases 0 or 2 cannot be followed by a hit four phases later. -/
theorem forbidden_lag (t h : Nat)
    (start : t % 8 = 0 ∨ t % 8 = 2)
    (finish : (t + h) % 8 = 0 ∨ (t + h) % 8 = 2) : h % 8 ≠ 4 := by
  omega

#print axioms checked_cells
#print axioms forbidden_lag

end PrimeSieve.DriftingGapSupport
