import Init

namespace PrimeSieve.HenonPhase

/-! Section 6.17. A letter is a pair of signs, in time order.
    O = (--), A = (+-), B = (-+). The bit true requests A or B.
    Rule every toggles the phase at every pair; onOne only at a true bit.
    This file concerns finite symbolic words, not existence of real orbits. -/

inductive Letter where
  | O | A | B

inductive Rule where
  | every | onOne

def emit (phase : Bool) : Bool → Letter
  | false => .O
  | true => if phase then .B else .A

def readBit : Letter → Bool
  | .O => false
  | .A | .B => true

def advance : Rule → Bool → Bool → Bool
  | .every, e, _ => !e
  | .onOne, e, false => e
  | .onOne, e, true => !e

def encode (r : Rule) : Bool → List Bool → List Letter
  | _, [] => []
  | e, bit :: w => emit e bit :: encode r (advance r e bit) w

def finish (r : Rule) : Bool → List Bool → Bool
  | e, [] => e
  | e, bit :: w => finish r (advance r e bit) w

theorem decode_encode (r : Rule) (e : Bool) (w : List Bool) :
    (encode r e w).map readBit = w := by
  induction w generalizing e with
  | nil => rfl
  | cons bit w ih =>
      rw [encode, List.map_cons, ih]
      cases bit <;> cases e <;> rfl

/-- The two possible violations of the distance-two rule. -/
def fits : Letter → Letter → Prop
  | .A, .A => False
  | .B, .B => False
  | _, _ => True

/-- Check successive transitions. A fictitious O before the first
    letter imposes no extra restriction. -/
def legal : Letter → List Letter → Prop
  | _, [] => True
  | prev, a :: w => fits prev a ∧ legal a w

private theorem legal_from (r : Rule) (prev : Letter) (e : Bool) (w : List Bool)
    (h : fits prev (emit e true)) : legal prev (encode r e w) := by
  induction w generalizing prev e with
  | nil => exact True.intro
  | cons bit w ih =>
      rw [encode, legal]
      constructor
      · cases bit with
        | false => cases prev <;> exact True.intro
        | true => exact h
      · apply ih
        cases bit <;> cases e <;> cases r <;> exact True.intro

theorem legal_encode (r : Rule) (e : Bool) (w : List Bool) :
    legal .O (encode r e w) := by
  apply legal_from
  cases e <;> exact True.intro

private theorem advance_inj (r : Rule) (e f : Bool) :
    advance r e false = advance r f false → e = f := by
  cases r <;> cases e <;> cases f <;> intro h <;> first | rfl | cases h

/-- Distinct starting phases have identical outputs exactly on all-zero words.
    For the empty word both phases also give the same output. -/
theorem same_word_iff (r : Rule) (e f : Bool) (w : List Bool) :
    encode r e w = encode r f w ↔ e = f ∨ true ∉ w := by
  induction w generalizing e f with
  | nil => exact ⟨fun _ => Or.inr (List.not_mem_nil _), fun _ => rfl⟩
  | cons bit w ih =>
      rw [encode, encode]
      constructor
      · intro h
        obtain ⟨head, tail⟩ := List.cons.inj h
        cases bit with
        | true =>
            left
            cases e <;> cases f <;> first | rfl | cases head
        | false =>
            cases (ih _ _).mp tail with
            | inl eq => exact Or.inl (advance_inj r e f eq)
            | inr zero =>
                right
                intro mem
                cases mem with
                | tail _ m => exact zero m
      · intro h
        cases h with
        | inl eq => rw [eq]
        | inr zero =>
            have rest : true ∉ w := fun m => zero (List.Mem.tail _ m)
            cases bit with
            | true => exact False.elim (zero (List.Mem.head _))
            | false =>
                rw [(ih (advance r e false) (advance r f false)).mpr (Or.inr rest)]
                rfl

def ones : List Bool → Nat
  | [] => 0
  | false :: w => ones w
  | true :: w => ones w + 1

private def flips : Nat → Bool → Bool
  | 0, e => e
  | k+1, e => flips k (!e)

private theorem flips_even (e : Bool) (k : Nat) : flips (k+k) e = e := by
  induction k with
  | zero => rfl
  | succ k ih =>
      rw [Nat.succ_add]
      change flips (k+k) (!!e) = e
      rw [Bool.not_not, ih]

private theorem parity (n : Nat) : ∃ k, n = k+k ∨ n = k+k+1 := by
  induction n with
  | zero => exact ⟨0, Or.inl rfl⟩
  | succ n ih =>
      obtain ⟨k, hk⟩ := ih
      cases hk with
      | inl h => exact ⟨k, Or.inr (congrArg Nat.succ h)⟩
      | inr h =>
          refine ⟨k+1, Or.inl ?_⟩
          rw [h]
          exact (Nat.succ_add k (k+1)).symm

private theorem flips_close (n : Nat) (e : Bool) :
    flips n e = e ↔ ∃ k, n = k+k := by
  constructor
  · intro h
    obtain ⟨k, hk⟩ := parity n
    cases hk with
    | inl eq => exact ⟨k, eq⟩
    | inr eq =>
        rw [eq, flips, flips_even] at h
        cases e <;> cases h
  · intro h
    obtain ⟨k, hk⟩ := h
    rw [hk, flips_even]

theorem closes_every (e : Bool) (w : List Bool) :
    finish .every e w = e ↔ ∃ k, w.length = k+k := by
  have aux : finish .every e w = flips w.length e := by
    induction w generalizing e with
    | nil => rfl
    | cons bit w ih => rw [finish, List.length_cons, flips, advance, ih]
  rw [aux]
  exact flips_close _ _

theorem closes_onOne (e : Bool) (w : List Bool) :
    finish .onOne e w = e ↔ ∃ k, ones w = k+k := by
  have aux : finish .onOne e w = flips (ones w) e := by
    induction w generalizing e with
    | nil => rfl
    | cons bit w ih =>
        cases bit with
        | false => rw [finish, advance, ones, ih]
        | true => rw [finish, advance, ones, flips, ih]
  rw [aux]
  exact flips_close _ _

theorem encode_append (r : Rule) (e : Bool) (u v : List Bool) :
    encode r e (u ++ v) = encode r e u ++ encode r (finish r e u) v := by
  induction u generalizing e with
  | nil => rfl
  | cons bit w ih =>
      rw [List.cons_append, encode, encode, List.cons_append, finish, ih]

/-- For a repeated block the all-zero exception matters: its output
    repeats even when its unobserved phase has changed. -/
theorem repeat_iff (r : Rule) (e : Bool) (w : List Bool) :
    encode r e (w ++ w) = encode r e w ++ encode r e w ↔
      finish r e w = e ∨ true ∉ w := by
  rw [encode_append]
  constructor
  · intro h
    exact (same_word_iff _ _ _ _).mp (List.append_cancel_left h)
  · intro h
    rw [(same_word_iff _ _ _ _).mpr h]

#print axioms decode_encode
#print axioms legal_encode
#print axioms same_word_iff
#print axioms closes_every
#print axioms closes_onOne
#print axioms encode_append
#print axioms repeat_iff

end PrimeSieve.HenonPhase
