import Init

/-!
Finite triangular return for a fixed row and an arbitrary fixed mask.
The seed and output lists are written in chronological order. Internally the
past output is stored in reverse order, so its head is the low bit of the
current parent angle. The initial past is empty and the previous seed is 0.
-/

namespace PrimeSieve.TriangularReturn

abbrev Word := List Bool
abbrev Mask := Word → Bool

/-- B may depend on the whole past, including its length. The row bit at
    level ℓ is fixed before the direction is sampled. -/
def rowMask (B : Mask) (rowBit : Nat → Bool) : Mask :=
  fun a => xor (rowBit (a.length+1)) (B a)

def step (B : Mask) (a : Word) (prev cur : Bool) : Bool :=
  xor (xor (B a) (a.headD false && prev)) cur

theorem row_step (B : Mask) (rowBit : Nat → Bool) (a : Word) (prev cur : Bool) :
    step (rowMask B rowBit) a prev cur =
      xor (rowBit (a.length+1)) (step B a prev cur) := by
  simp only [step, rowMask, Bool.xor_assoc]

theorem step_inverse (B : Mask) (a : Word) (prev cur : Bool) :
    step B a prev (step B a prev cur) = cur := by
  unfold step
  rw [← Bool.xor_assoc, Bool.xor_self, Bool.false_xor]

/-- The two gates differ by their fixed masks and the preceding input. -/
theorem sibling_previous (B : Mask) (a : Word) (prev cur : Bool) :
    xor (xor (step B (false::a) prev cur) (step B (true::a) prev cur))
        (xor (B (false::a)) (B (true::a))) = prev := by
  unfold step
  cases B (false::a) <;> cases B (true::a) <;> cases prev <;> cases cur <;> rfl

theorem even_current (B : Mask) (a : Word) (prev cur : Bool) :
    xor (step B (false::a) prev cur) (B (false::a)) = cur := by
  unfold step
  cases B (false::a) <;> cases cur <;> rfl

def encodeFrom (B : Mask) (a : Word) (prev : Bool) : Word → Word
  | [] => []
  | u :: us =>
    let y := step B a prev u
    y :: encodeFrom B (y::a) u us

def decodeFrom (B : Mask) (a : Word) (prev : Bool) : Word → Word
  | [] => []
  | y :: ys =>
    let u := step B a prev y
    u :: decodeFrom B (y::a) u ys

def encode (B : Mask) (us : Word) : Word := encodeFrom B [] false us
def decode (B : Mask) (ys : Word) : Word := decodeFrom B [] false ys

private theorem encodeFrom_length (B : Mask) (a : Word) (prev : Bool) (us : Word) :
    (encodeFrom B a prev us).length = us.length := by
  induction us generalizing a prev with
  | nil => rfl
  | cons u us ih => simp only [encodeFrom, List.length_cons, ih]

private theorem decodeFrom_length (B : Mask) (a : Word) (prev : Bool) (ys : Word) :
    (decodeFrom B a prev ys).length = ys.length := by
  induction ys generalizing a prev with
  | nil => rfl
  | cons y ys ih => simp only [decodeFrom, List.length_cons, ih]

theorem encode_length (B : Mask) (us : Word) : (encode B us).length = us.length :=
  encodeFrom_length B [] false us

theorem decode_length (B : Mask) (ys : Word) : (decode B ys).length = ys.length :=
  decodeFrom_length B [] false ys

theorem decode_encode_from (B : Mask) (a : Word) (prev : Bool) (us : Word) :
    decodeFrom B a prev (encodeFrom B a prev us) = us := by
  induction us generalizing a prev with
  | nil => rfl
  | cons u us ih => simp only [encodeFrom, decodeFrom, step_inverse, ih]

theorem encode_decode_from (B : Mask) (a : Word) (prev : Bool) (ys : Word) :
    encodeFrom B a prev (decodeFrom B a prev ys) = ys := by
  induction ys generalizing a prev with
  | nil => rfl
  | cons y ys ih => simp only [decodeFrom, encodeFrom, step_inverse, ih]

theorem decode_encode (B : Mask) (us : Word) : decode B (encode B us) = us :=
  decode_encode_from B [] false us

theorem encode_decode (B : Mask) (ys : Word) : encode B (decode B ys) = ys :=
  encode_decode_from B [] false ys

/-- Each output word has exactly one seed word of its own length. -/
theorem unique_seed (B : Mask) (ys : Word) :
    ∃ us, us.length = ys.length ∧ encode B us = ys ∧
      ∀ vs, encode B vs = ys → vs = us := by
  refine ⟨decode B ys, decode_length B ys, encode_decode B ys, ?_⟩
  intro vs eq
  rw [← eq, decode_encode]

private theorem encodeFrom_take (B : Mask) (a : Word) (prev : Bool) (us : Word) (k : Nat) :
    (encodeFrom B a prev us).take k = encodeFrom B a prev (us.take k) := by
  induction us generalizing a prev k with
  | nil => cases k <;> rfl
  | cons u us ih =>
    cases k with
    | zero => rfl
    | succ k => simp only [encodeFrom, List.take, ih]

theorem encode_take (B : Mask) (us : Word) (k : Nat) :
    (encode B us).take k = encode B (us.take k) :=
  encodeFrom_take B [] false us k

/-- Transfer a path from row B to row C, with both masks fixed. -/
def transfer (B C : Mask) (ys : Word) : Word := encode C (decode B ys)

theorem transfer_length (B C : Mask) (ys : Word) :
    (transfer B C ys).length = ys.length := by
  rw [transfer, encode_length, decode_length]

theorem transfer_inverse (B C : Mask) (ys : Word) :
    transfer C B (transfer B C ys) = ys := by
  rw [transfer, transfer, decode_encode, encode_decode]

theorem transfer_path (B C : Mask) (us : Word) :
    transfer B C (encode B us) = encode C us := by
  rw [transfer, decode_encode]

/-- Knowing a prefix determines the same-depth prefix of every other row. -/
theorem transfer_prefix (B C : Mask) (us : Word) (k : Nat) :
    transfer B C ((encode B us).take k) = (encode C us).take k := by
  rw [encode_take, encode_take, transfer_path]

theorem prefix_determined (B C : Mask) (us vs : Word) (k : Nat)
    (h : (encode B us).take k = (encode B vs).take k) :
    (encode C us).take k = (encode C vs).take k := by
  rw [← transfer_prefix B C, ← transfer_prefix B C vs, h]

#print axioms row_step
#print axioms step_inverse
#print axioms sibling_previous
#print axioms even_current
#print axioms encode_length
#print axioms decode_length
#print axioms decode_encode_from
#print axioms encode_decode_from
#print axioms decode_encode
#print axioms encode_decode
#print axioms unique_seed
#print axioms encode_take
#print axioms transfer_length
#print axioms transfer_inverse
#print axioms transfer_path
#print axioms transfer_prefix
#print axioms prefix_determined

end PrimeSieve.TriangularReturn
