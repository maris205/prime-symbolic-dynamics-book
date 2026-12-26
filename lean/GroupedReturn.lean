import Init

/-!
Two-bit groups.  A row is a sequence of gates fixed before reading the
input.  Each gate uses the multiplicity of the two sieve hits and a pair
of row bits, in low-to-high order.  A final half-group is represented by
one visible bit and an entire two-bit input.
-/

namespace PrimeSieve.GroupedReturn

abbrev Bits := Bool × Bool
abbrev Word := List Bits

inductive Hits where
  | zero | one | two
  deriving DecidableEq

def multiplicity : Bool → Bool → Hits
  | false, false => .zero
  | true, true => .two
  | _, _ => .one

def next : Hits → Hits
  | .zero => .one
  | .one => .two
  | .two => .zero

def rotate (c : Hits) (u : Bits) : Bits :=
  match c with
  | .zero => u
  | .one => (u.2, xor u.1 u.2)
  | .two => (xor u.1 u.2, u.1)

theorem rotate_next (c : Hits) (u : Bits) :
    rotate .one (rotate c u) = rotate (next c) u := by
  rcases u with ⟨x, y⟩
  cases c <;> cases x <;> cases y <;> rfl

theorem rotate_cycle (u : Bits) :
    rotate .one (rotate .one (rotate .one u)) = u := by
  rw [rotate_next .one u, rotate_next]
  rfl

def inverse : Hits → Hits
  | .zero => .zero
  | .one => .two
  | .two => .one

theorem rotate_inverse (c : Hits) (u : Bits) :
    rotate (inverse c) (rotate c u) = u := by
  rcases u with ⟨x, y⟩
  cases c <;> cases x <;> cases y <;> rfl

def shift (a b : Bits) : Bits := (xor a.1 b.1, xor a.2 b.2)

theorem unshift (a b : Bits) : shift a (shift a b) = b := by
  simp only [shift, ← Bool.xor_assoc, Bool.xor_self, Bool.false_xor]

structure Gate where
  hits : Hits
  row : Bits

def visible (g : Gate) (u : Bits) := shift g.row (rotate g.hits u)
def recover (g : Gate) (v : Bits) := rotate (inverse g.hits) (shift g.row v)

theorem recover_visible (g : Gate) (u : Bits) : recover g (visible g u) = u := by
  rw [recover, visible, unshift, rotate_inverse]

theorem visible_recover (g : Gate) (v : Bits) : visible g (recover g v) = v := by
  have h : inverse (inverse g.hits) = g.hits := by cases g.hits <;> rfl
  have e := rotate_inverse (inverse g.hits) (shift g.row v)
  rw [h] at e
  rw [visible, recover, e, unshift]

/-- For the same hit count and common input, all four row offsets
give the four distinct two-bit outputs. -/
theorem four_rows (c : Hits) (u v : Bits) :
    ∃ r, visible ⟨c, r⟩ u = v ∧ ∀ s, visible ⟨c, s⟩ u = v → s = r := by
  have h (r : Bits) : visible ⟨c, r⟩ u = shift (rotate c u) r := by
    simp only [visible, shift, Bool.xor_comm]
  refine ⟨shift (rotate c u) v, ?_, ?_⟩
  · rw [h, unshift]
  · intro s e
    rw [h] at e
    rw [← e, unshift]

def first (g : Gate) (u : Bits) : Bool := (visible g u).1

theorem same_first (a b : Gate) (h : a.hits = b.hits) (u : Bits) :
    first b u = xor b.row.1 (xor a.row.1 (first a u)) := by
  simp only [first, visible, shift, h, ← Bool.xor_assoc, Bool.xor_self, Bool.false_xor]

/-- Undo two different linear probes before applying any row shifts. -/
def join (c d : Hits) (x y : Bool) : Bits :=
  rotate (inverse c) (x, if d = next c then y else xor x y)

private theorem join_left (c d : Hits) (h : c ≠ d) (u : Bits) :
    join c d (rotate c u).1 (rotate d u).1 = u := by
  rcases u with ⟨x, y⟩
  cases c <;> cases d <;> first | exact False.elim (h rfl) | cases x <;> cases y <;> rfl

private theorem join_right (c d : Hits) (h : c ≠ d) (x y : Bool) :
    (rotate c (join c d x y)).1 = x ∧ (rotate d (join c d x y)).1 = y := by
  cases c <;> cases d <;> first | exact False.elim (h rfl) | cases x <;> cases y <;> exact ⟨rfl, rfl⟩

/-- Every joint value occurs exactly once. -/
theorem different_first (a b : Gate) (h : a.hits ≠ b.hits) (x y : Bool) :
    ∃ u, first a u = x ∧ first b u = y ∧
      ∀ v, first a v = x → first b v = y → v = u := by
  obtain ⟨ha, hb⟩ := join_right a.hits b.hits h (xor a.row.1 x) (xor b.row.1 y)
  refine ⟨join a.hits b.hits (xor a.row.1 x) (xor b.row.1 y), ?_, ?_, ?_⟩
  · simp only [first, visible, shift, ha, ← Bool.xor_assoc, Bool.xor_self, Bool.false_xor]
  · simp only [first, visible, shift, hb, ← Bool.xor_assoc, Bool.xor_self, Bool.false_xor]
  · intro v hx hy
    rw [← hx, ← hy]
    simp only [first, visible, shift, ← Bool.xor_assoc, Bool.xor_self, Bool.false_xor,
               join_left _ _ h]

theorem no_common_bit (a b : Gate) (h : a.hits ≠ b.hits) :
    ¬ ∃ f : Bool → Bool, ∀ u, f (first a u) = first b u := by
  rintro ⟨f, hf⟩
  obtain ⟨u, hu, ku, _⟩ := different_first a b h false false
  obtain ⟨v, hv, kv, _⟩ := different_first a b h false true
  have p := hf u
  have q := hf v
  rw [hu, ku] at p
  rw [hv, kv, p] at q
  cases q

abbrev Row := Nat → Gate

def encode (a : Row) (j : Nat) : Word → Word
  | [] => []
  | u :: us => visible (a j) u :: encode a (j+1) us

def decode (a : Row) (j : Nat) : Word → Word
  | [] => []
  | y :: ys => recover (a j) y :: decode a (j+1) ys

theorem encode_length (a : Row) (j : Nat) (us : Word) :
    (encode a j us).length = us.length := by
  induction us generalizing j with
  | nil => rfl
  | cons _ us ih => simp only [encode, List.length_cons, ih]

theorem decode_encode (a : Row) (j : Nat) (us : Word) :
    decode a j (encode a j us) = us := by
  induction us generalizing j with
  | nil => rfl
  | cons u us ih => simp only [encode, decode, recover_visible, ih]

theorem encode_decode (a : Row) (j : Nat) (ys : Word) :
    encode a j (decode a j ys) = ys := by
  induction ys generalizing j with
  | nil => rfl
  | cons y ys ih => simp only [encode, decode, visible_recover, ih]

theorem encode_take (a : Row) (j : Nat) (us : Word) (k : Nat) :
    (encode a j us).take k = encode a j (us.take k) := by
  induction us generalizing j k with
  | nil => cases k <;> rfl
  | cons u us ih =>
    cases k with
    | zero => rfl
    | succ k => simp only [encode, List.take, ih]

def transfer (a b : Row) (ys : Word) := encode b 0 (decode a 0 ys)

theorem transfer_prefix (a b : Row) (us : Word) (k : Nat) :
    transfer a b ((encode a 0 us).take k) = (encode b 0 us).take k := by
  rw [transfer, encode_take, encode_take, decode_encode]

theorem transfer_inverse (a b : Row) (ys : Word) :
    transfer b a (transfer a b ys) = ys := by
  rw [transfer, transfer, decode_encode, encode_decode]

/-- The visible prefix with one bit of the next group. -/
def odd (a : Row) (us : Word) (u : Bits) : Word × Bool :=
  (encode a 0 us, first (a us.length) u)

theorem odd_two_seeds (a : Row) (ys : Word) (x : Bool) :
    ∃ u v, u ≠ v ∧ ∀ us w, odd a us w = (ys, x) ↔
      us = decode a 0 ys ∧ (w = u ∨ w = v) := by
  let g := a (decode a 0 ys).length
  refine ⟨recover g (x, false), recover g (x, true), ?_, ?_⟩
  · intro he
    have h := congrArg (visible g) he
    rw [visible_recover, visible_recover] at h
    cases h
  intro us w
  constructor
  · intro he
    have hh : encode a 0 us = ys := congrArg Prod.fst he
    have hu : us = decode a 0 ys := by rw [← hh, decode_encode]
    refine ⟨hu, ?_⟩
    subst us
    have hw : (visible g w).1 = x := congrArg Prod.snd he
    rw [← recover_visible g w]
    cases hv : visible g w with
    | mk f s =>
      rw [hv] at hw
      change f = x at hw
      subst f
      cases s with
      | false => exact Or.inl rfl
      | true => exact Or.inr rfl
  · rintro ⟨rfl, h⟩
    rcases h with rfl | rfl <;>
      simp only [odd, first, g, encode_decode, visible_recover]

/-- The other row's complete groups are forced at every odd depth. -/
theorem odd_transfer (a b : Row) (us : Word) (u : Bits) :
    (odd b us u).1 = transfer a b (odd a us u).1 := by
  simp only [odd, transfer, decode_encode]

theorem odd_same (a b : Row) (us : Word) (u : Bits)
    (h : (a us.length).hits = (b us.length).hits) :
    (odd b us u).2 = xor (b us.length).row.1
      (xor (a us.length).row.1 (odd a us u).2) :=
  same_first _ _ h u

theorem odd_different (a b : Row) (ys : Word) (x y : Bool)
    (h : (a ys.length).hits ≠ (b ys.length).hits) :
    ∃ u, odd a (decode a 0 ys) u = (ys, x) ∧
      odd b (decode a 0 ys) u = (transfer a b ys, y) ∧
      ∀ v, odd a (decode a 0 ys) v = (ys, x) →
        odd b (decode a 0 ys) v = (transfer a b ys, y) → v = u := by
  have len : (decode a 0 ys).length = ys.length := by
    rw [← encode_length a 0 (decode a 0 ys), encode_decode]
  obtain ⟨u, p, q, hu⟩ := different_first _ _ h x y
  refine ⟨u, ?_, ?_, ?_⟩
  · simp only [odd, len, encode_decode, p]
  · simp only [odd, len, transfer, q]
  · intro v hv kv
    apply hu v
    · rw [← len]
      exact congrArg Prod.snd hv
    · rw [← len]
      exact congrArg Prod.snd kv

#print axioms rotate_next
#print axioms rotate_cycle
#print axioms rotate_inverse
#print axioms unshift
#print axioms recover_visible
#print axioms visible_recover
#print axioms four_rows
#print axioms same_first
#print axioms different_first
#print axioms no_common_bit
#print axioms encode_length
#print axioms decode_encode
#print axioms encode_decode
#print axioms encode_take
#print axioms transfer_prefix
#print axioms transfer_inverse
#print axioms odd_two_seeds
#print axioms odd_transfer
#print axioms odd_same
#print axioms odd_different

end PrimeSieve.GroupedReturn
