import Init

/-!
An eight-row return. The bit pairs are stored in the order used by the
angular code. A row is ((r0,r1),r2), an input is ((u,v),z), and a speed
slot is ((C0,C1),r2). The speed's sign bit selects opposite shifts in
adjacent slots. Integer sums below are unnormalized counting measures.
-/

namespace PrimeSieve.TwoWayReturn

abbrev Pair := Bool × Bool
abbrev Triple := Pair × Bool

inductive Hits where
  | zero | one | two
  deriving DecidableEq

def turn (c : Hits) (w : Pair) : Pair :=
  match c with
  | .zero => w
  | .one  => (w.2, xor w.1 w.2)
  | .two  => (xor w.1 w.2, w.1)

def undo : Hits → Hits
  | .zero => .zero
  | .one => .two
  | .two => .one

private theorem turn_back (c : Hits) (w : Pair) :
    turn (undo c) (turn c w) = w := by
  rcases w with ⟨u,v⟩
  cases c <;> cases u <;> cases v <;> rfl

def shift (a b : Pair) : Pair := (xor a.1 b.1, xor a.2 b.2)

private theorem shift_back (a b : Pair) : shift a (shift a b) = b := by
  simp only [shift, ← Bool.xor_assoc, Bool.xor_self, Bool.false_xor]

def mask (c : Hits) (w : Pair) (z : Bool) := xor z (turn c w).1

def slot (c : Hits) (r a : Triple) : Triple :=
  (shift r.1 (turn c a.1), r.2)

def speedSign (s : Triple) (σ : Bool) := xor σ s.1.2

def returned (s : Triple) (b : Bool) : Triple := (s.1, xor s.2 b)

def angle (c : Hits) (r a : Triple) : Triple :=
  let s := slot c r a
  returned s (speedSign s (mask c a.1 a.2))

theorem recover_mask (s : Triple) (σ : Bool) :
    xor (speedSign s σ) s.1.2 = σ := by
  simp only [speedSign, Bool.xor_assoc, Bool.xor_self, Bool.xor_false]

theorem recover_sign (s : Triple) (b : Bool) :
    xor s.2 (returned s b).2 = b := by
  simp only [returned, ← Bool.xor_assoc, Bool.xor_self, Bool.false_xor]

def inputOf (c : Hits) (r out : Triple) : Triple :=
  let xy := shift r.1 out.1
  let sign := xor r.2 out.2
  (turn (undo c) xy, xor (xor sign out.1.2) xy.1)

theorem input_roundtrip (c : Hits) (r a : Triple) :
    inputOf c r (angle c r a) = a := by
  simp only [inputOf, angle, returned, slot, shift_back, turn_back,
    ← Bool.xor_assoc, Bool.xor_self, Bool.false_xor]
  simp only [speedSign, mask, Bool.xor_assoc, Bool.xor_self, Bool.xor_false]

theorem angle_roundtrip (c : Hits) (r out : Triple) :
    angle c r (inputOf c r out) = out := by
  have h (w : Pair) : turn c (turn (undo c) w) = w := by
    have p := turn_back (undo c) w
    rw [show undo (undo c) = c by cases c <;> rfl] at p
    exact p
  simp only [angle, returned, slot, inputOf, speedSign, mask, h, shift_back]
  rw [Bool.xor_assoc (xor (xor r.2 out.2) out.1.2), Bool.xor_self,
      Bool.xor_false, Bool.xor_assoc (xor r.2 out.2), Bool.xor_self,
      Bool.xor_false, ← Bool.xor_assoc, Bool.xor_self, Bool.false_xor]

def rowOfSlot (c : Hits) (a s : Triple) : Triple :=
  (shift s.1 (turn c a.1), s.2)

theorem slot_roundtrip (c : Hits) (a r s : Triple) :
    rowOfSlot c a (slot c r a) = r ∧ slot c (rowOfSlot c a s) a = s := by
  simp only [slot, rowOfSlot, shift, Bool.xor_assoc, Bool.xor_self, Bool.xor_false]
  exact ⟨True.intro, True.intro⟩

def rowOf (c : Hits) (a out : Triple) : Triple :=
  let sign := xor (mask c a.1 a.2) out.1.2
  rowOfSlot c a (out.1, xor out.2 sign)

theorem row_roundtrip (c : Hits) (a r out : Triple) :
    rowOf c a (angle c r a) = r ∧ angle c (rowOf c a out) a = out := by
  simp only [rowOf, angle, rowOfSlot, returned, slot, speedSign, shift,
    Bool.xor_assoc, Bool.xor_self, Bool.xor_false]
  exact ⟨True.intro, True.intro⟩

/-- Opposite shifts of reciprocal speeds, in units of a common denominator. -/
def signed (b : Bool) (x : Int) := if b then -x else x

theorem paired_balance (j σ : Bool) (a b d : Int) :
    (a + signed (xor σ j) d) + (b + signed (xor σ (!j)) d) = a+b := by
  cases σ <;> cases j <;> simp [signed] <;> omega

def sumPair (f : Pair → Int) :=
  (f (false,false) + f (false,true)) + (f (true,false) + f (true,true))

def sumBit (f : Bool → Int) := f false + f true

theorem balanced_given_pair (c : Hits) (w : Pair) (A : Bool → Int) :
    sumBit (fun z => A (mask c w z)) = A false + A true := by
  unfold sumBit mask
  cases (turn c w).1 <;> simp <;> omega

theorem balanced_given_bit (c : Hits) (z : Bool) (A : Bool → Int) :
    sumPair (fun w => A (mask c w z)) = 2*(A false + A true) := by
  cases c <;> cases z <;> simp [sumPair, mask, turn] <;> omega

def sumBlock (f : Triple → Int) :=
  sumPair fun w => sumBit fun z => f (w,z)

/-- The row sum of any function of slot and angle can be tabulated
using the mask alone, with all eight speed slots counted once. -/
theorem block_sum (c : Hits) (a : Triple) (f : Triple → Triple → Int) :
    sumBlock (fun r => f (slot c r a) (angle c r a)) =
    sumBlock (fun s => f s (returned s (speedSign s (mask c a.1 a.2)))) := by
  unfold sumBlock sumPair sumBit angle slot
  rcases h : turn c a.1 with ⟨u,v⟩
  cases u <;> cases v <;> simp only [shift, Bool.false_xor, Bool.true_xor,
    Bool.not_false, Bool.not_true] <;> omega

/-- The block depends on the pair and third bit only through the mask. -/
def probe (c : Hits) (A : Bool → Int) (p : Pair → Bool → Bool) :=
  sumPair fun w => sumBit fun z => signed (p w z) (A (mask c w z))

theorem pair_probe_zero (c d : Hits) (A : Bool → Int) :
    probe c A (fun w _ => (turn d w).1) = 0 := by
  cases c <;> cases d <;> simp [probe, sumPair, sumBit, mask, turn, signed] <;> omega

theorem bit_probe_zero (c : Hits) (A : Bool → Int) :
    probe c A (fun _ z => z) = 0 := by
  cases c <;> simp [probe, sumPair, sumBit, mask, turn, signed] <;> omega

theorem mixed_probe (c d : Hits) (A : Bool → Int) :
    probe c A (mask d) = if c = d then 4*(A false - A true) else 0 := by
  cases c <;> cases d <;> simp [probe, sumPair, sumBit, mask, turn, signed] <;> omega

/-- At unit strength the coincident edges along slots 0 through 4 use
states 1,0,1,0. The signs of harmonic four include the slot parity.
At least one coincident edge has equal signs, for all third-bit rules. -/
theorem forced_reinforcement (a b c d : Bool) :
    (!a) = b ∨ (!b) = c ∨ (!c) = d ∨ (!d) = (!a) := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

#print axioms forced_reinforcement
#print axioms recover_mask
#print axioms recover_sign
#print axioms input_roundtrip
#print axioms angle_roundtrip
#print axioms slot_roundtrip
#print axioms row_roundtrip
#print axioms paired_balance
#print axioms balanced_given_pair
#print axioms balanced_given_bit
#print axioms block_sum
#print axioms pair_probe_zero
#print axioms bit_probe_zero
#print axioms mixed_probe

end PrimeSieve.TwoWayReturn
