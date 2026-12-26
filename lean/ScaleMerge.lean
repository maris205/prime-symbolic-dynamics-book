import Init

/-!
Reindex the folded equal-speed spectrum at any positive integral width B,
including B = 2^d.  For w = p/Q in (0,1), the row j has angle
beta_j = offset Q p j / (B*Q).  Both sides of the distance comparison
are multiplied by B*Q.  The comparison is exact at a jump, too.

All label arithmetic is in Int.  In particular, division by positive B
uses a nonnegative residue even for negative spectral labels.
-/

namespace PrimeSieve.ScaleMerge

def offset (Q p j : Int) := j*Q + (if j%2 = 0 then p else Q-p)

def rowPhase (B Q p j l : Int) :=
  (2*(B*l) + j)*Q + (if j%2 = 0 then p else Q-p)

def foldedPhase (Q p q : Int) := (2*q)*Q + p

def encode (B j l : Int) : Int :=
  if j%2 = 0 then j/2 + B*l else (B-1-j/2) + B*(-1-l)

def decode (B q : Int) : Int × Int :=
  if 2*(q%B) < B then (2*(q%B),q/B)
  else (2*(B-1-q%B)+1,-1-q/B)

theorem offset_cell (Q p j : Int) (hp : 0 < p) (hq : p < Q) :
    j*Q < offset Q p j ∧ offset Q p j < (j+1)*Q := by
  unfold offset
  rw [Int.add_mul, Int.one_mul]
  split <;> omega

theorem row_expansion (B Q p j l : Int) :
    rowPhase B Q p j l = 2*(B*l)*Q + offset Q p j := by
  unfold rowPhase offset
  rw [Int.add_mul, Int.add_assoc]

theorem double_labels (l : Int) :
    encode 2 0 l = 2*l ∧ encode 2 1 l = -2*l-1 := by
  simp [encode, Int.neg_mul]
  <;> omega

theorem decode_range (B q : Int) (hB : 0 < B) :
    0 ≤ (decode B q).1 ∧ (decode B q).1 < B := by
  have := Int.emod_nonneg q (Int.ne_of_gt hB)
  have := Int.emod_lt_of_pos q hB
  unfold decode
  split <;> simp only <;> omega

theorem decode_encode (B j l : Int) (hj : 0 ≤ j) (hj' : j < B) :
    decode B (encode B j l) = (j,l) := by
  have hB : 0 < B := by omega
  unfold encode
  split
  · have h := (Int.ediv_emod_unique (a := j/2+B*l) (q := l) (r := j/2) hB).mpr
      ⟨rfl, by omega, by omega⟩
    unfold decode
    rw [h.1,h.2,if_pos (by omega), show 2*(j/2) = j by omega]
  · have h := (Int.ediv_emod_unique (a := B-1-j/2+B*(-1-l))
        (q := -1-l) (r := B-1-j/2) hB).mpr ⟨rfl, by omega, by omega⟩
    unfold decode
    rw [h.1,h.2,if_neg (by omega)]
    exact Prod.ext (by simp only; omega) (by simp only; omega)

theorem encode_decode (B q : Int) :
    encode B (decode B q).1 (decode B q).2 = q := by
  have h := Int.emod_add_ediv q B
  unfold decode
  split
  · simp only [encode]
    rw [if_pos (by omega), show 2*(q%B)/2 = q%B by omega]
    exact h
  · simp only [encode]
    rw [if_neg (by omega), show -1-(-1-q/B) = q/B by omega]
    omega

theorem signed_phase (B Q p j l : Int) :
    rowPhase B Q p j l =
      if j%2 = 0 then foldedPhase Q p (encode B j l)
      else -foldedPhase Q p (encode B j l) := by
  unfold rowPhase foldedPhase
  by_cases he : j%2 = 0
  · have e : 2*encode B j l = 2*(B*l)+j := by
      rw [encode, if_pos he]
      omega
    rw [if_pos he, if_pos he, e]
  · have e : 2*encode B j l = -(2*(B*l)+j)-1 := by
      rw [encode, if_neg he, Int.mul_sub, Int.mul_neg, Int.mul_one]
      omega
    rw [if_neg he, if_neg he, e, Int.sub_mul, Int.neg_mul, Int.one_mul]
    omega

theorem folded_distance (B Q p j l : Int) :
    (rowPhase B Q p j l).natAbs = (foldedPhase Q p (encode B j l)).natAbs := by
  rw [signed_phase]
  split <;> simp

theorem folded_threshold (B Q p j l T : Int) :
    (-T ≤ rowPhase B Q p j l ∧ rowPhase B Q p j l ≤ T) ↔
    (-T ≤ foldedPhase Q p (encode B j l) ∧ foldedPhase Q p (encode B j l) ≤ T) := by
  rw [signed_phase]
  split <;> omega

/-- At interior angles even the absolute distances identify their integer labels. -/
theorem label_unique (Q p q z : Int) (hp : 0 < p) (hq : p < Q)
    (e : (foldedPhase Q p q).natAbs = (foldedPhase Q p z).natAbs) : q = z := by
  unfold foldedPhase at e
  rw [Int.mul_assoc, Int.mul_assoc] at e
  rcases Int.natAbs_eq_natAbs_iff.mp e with h | h
  · apply Int.eq_of_mul_eq_mul_right (a := Q) (by omega)
    omega
  · have eq : (q+z)*Q = -p := by
      rw [Int.add_mul]
      omega
    by_cases hsign : 0 ≤ q+z
    · have := Int.mul_nonneg hsign (show 0 ≤ Q by omega)
      omega
    · have hle : (q+z)*Q ≤ (-1)*Q :=
        Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
      rw [Int.neg_mul, Int.one_mul] at hle
      omega

/-- Every folded distance comes from precisely the row and label given by decode. -/
theorem unique_preimage (B Q p q j l : Int) (hp : 0 < p) (hq : p < Q)
    (hj : 0 ≤ j) (hj' : j < B) :
    (rowPhase B Q p j l).natAbs = (foldedPhase Q p q).natAbs ↔
    (j,l) = decode B q := by
  rw [folded_distance]
  constructor
  · intro h
    rw [← label_unique _ _ _ _ hp hq h, decode_encode B j l hj hj']
  · intro h
    have h' := congrArg (fun x : Int × Int => encode B x.1 x.2) h
    simp only [encode_decode] at h'
    rw [h']

/-- Two adjacent blocks of the same size, with reciprocal numerators a,b
over the same denominator. Doubling the denominator after averaging
preserves their combined reciprocal mass. -/
theorem merge_mass (n a b : Int) :
    (2*n)*(a+b) = 2*(n*a+n*b) := by
  rw [Int.mul_assoc, Int.mul_add]

#print axioms label_unique
#print axioms unique_preimage
#print axioms merge_mass
#print axioms offset_cell
#print axioms row_expansion
#print axioms double_labels
#print axioms decode_range
#print axioms decode_encode
#print axioms encode_decode
#print axioms signed_phase
#print axioms folded_distance
#print axioms folded_threshold

end PrimeSieve.ScaleMerge
