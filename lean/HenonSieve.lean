import Init

namespace PrimeSieve.HenonSieve

/-! A site carries the old and the new sieve bits, in that order.
    At a common survivor each phase is visible in the choice A or B.
    For two visits i < j a block contains sites i,...,j-1, so successive
    blocks pass the actual terminal phases to the next block. -/

abbrev Site := Bool × Bool
abbrev Word := List Site
abbrev Phase := Bool × Bool

def nested : Word → Prop
  | [] => True
  | a :: w => (a.2 = true → a.1 = true) ∧ nested w

def advance (s : Phase) (a : Site) : Phase :=
  (if a.1 then !s.1 else s.1, if a.2 then !s.2 else s.2)

def run : Phase → Word → Phase
  | s, [] => s
  | s, a :: w => run (advance s a) w

def relative (s : Phase) : Bool := s.1.xor s.2

def changed (s : Phase) (w : Word) : Bool :=
  (relative (run s w)).xor (relative s)

def deleted : Word → Nat
  | [] => 0
  | (true, false) :: w => deleted w + 1
  | (false, _) :: w => deleted w
  | (true, true) :: w => deleted w

def odd : Nat → Bool
  | 0 => false
  | n+1 => !(odd n)

/-- Counting complete deletion pairs, keeping a possible leftover bit. -/
def pairs : Nat → Nat
  | 0 => 0
  | n+1 => pairs n + (odd n).toNat

theorem run_append (s : Phase) (v w : Word) :
    run s (v ++ w) = run (run s v) w := by
  induction v generalizing s with
  | nil => rfl
  | cons a v ih => rw [List.cons_append, run, run, ih]

theorem changed_eq (s : Phase) (w : Word) (h : nested w) :
    changed s w = odd (deleted w) := by
  induction w generalizing s with
  | nil =>
      obtain ⟨e, f⟩ := s
      cases e <;> cases f <;> rfl
  | cons a w ih =>
      obtain ⟨u, v⟩ := a
      obtain ⟨e, f⟩ := s
      have tail := ih (advance (e,f) (u,v)) h.2
      unfold changed at *
      rw [run]
      cases u <;> cases v
      · exact tail
      · exact False.elim (Bool.false_ne_true (h.1 rfl))
      · rw [deleted, odd, ← tail]
        cases relative (run (advance (e,f) (true,false)) w) <;>
          cases e <;> cases f <;> rfl
      · rw [deleted, ← tail]
        cases e <;> cases f <;> rfl

theorem split_pairs (n : Nat) :
    n = (odd n).toNat + 2 * pairs n := by
  induction n with
  | zero => rfl
  | succ n ih =>
      rw [pairs, odd, Nat.mul_add, Nat.add_comm (2 * pairs n), ← Nat.add_assoc]
      calc
        n+1 = ((odd n).toNat + 2 * pairs n) + 1 := congrArg Nat.succ ih
        _ = _ := by
          rw [Nat.add_comm _ 1, ← Nat.add_assoc]
          cases odd n <;> rfl

theorem pairs_bounds (n : Nat) :
    2 * pairs n ≤ n ∧ n < 2 * (pairs n + 1) := by
  have rem : (odd n).toNat < 2 := by cases odd n <;> exact Nat.lt_succ_of_le (by decide)
  constructor
  · exact Nat.le_trans (Nat.le_add_left _ _) (Nat.le_of_eq (split_pairs n).symm)
  · rw [Nat.mul_succ, Nat.add_comm _ 2]
    exact Nat.lt_of_le_of_lt (Nat.le_of_eq (split_pairs n)) (Nat.add_lt_add_right rem _)

private theorem odd_iff (n : Nat) :
    odd n = true ↔ ∃ k, n = 2 * k + 1 := by
  constructor
  · intro h
    have eq := split_pairs n
    rw [h, Nat.add_comm] at eq
    exact ⟨pairs n, eq⟩
  · rintro ⟨k, rfl⟩
    induction k with
    | zero => rfl
    | succ k ih =>
        rw [Nat.mul_succ]
        change (!(!(odd (2*k+1)))) = true
        rw [Bool.not_not, ih]

private theorem xor_true_iff (a b : Bool) :
    a ≠ b ↔ a.xor b = true := by
  cases a <;> cases b <;> decide

theorem phase_change_iff (s : Phase) (w : Word) (h : nested w) :
    relative (run s w) ≠ relative s ↔ ∃ k, deleted w = 2 * k + 1 := by
  apply (xor_true_iff _ _).trans
  change changed s w = true ↔ _
  rw [changed_eq s w h]
  exact odd_iff _

def nestedBlocks : List Word → Prop
  | [] => True
  | w :: ws => nested w ∧ nestedBlocks ws

def flips : Phase → List Word → Nat
  | _, [] => 0
  | s, w :: ws => (changed s w).toNat + flips (run s w) ws

def hidden : List Word → Nat
  | [] => 0
  | w :: ws => pairs (deleted w) + hidden ws

def excess : List Word → Nat
  | [] => 0
  | w :: ws => (deleted w - 1) + excess ws

theorem deleted_append (v w : Word) :
    deleted (v ++ w) = deleted v + deleted w := by
  induction v with
  | nil => rw [List.nil_append, deleted, Nat.zero_add]
  | cons a v ih =>
      obtain ⟨u, b⟩ := a
      rw [List.cons_append]
      cases u <;> cases b <;> rw [deleted, deleted, ih]
      exact (Nat.succ_add _ _).symm

/-- Each pair of deletions inside a block is invisible to its boundary phases. -/
theorem deletion_balance (s : Phase) (ws : List Word) (h : nestedBlocks ws) :
    deleted ws.join = flips s ws + 2 * hidden ws := by
  induction ws generalizing s with
  | nil => rfl
  | cons w ws ih =>
      change deleted (w ++ ws.join) = _
      rw [deleted_append, flips, hidden, Nat.mul_add, changed_eq s w h.1,
          Nat.add_add_add_comm, ← split_pairs, ih (run s w) h.2]

private theorem pairs_le_excess (n : Nat) : pairs n ≤ n - 1 := by
  cases n with
  | zero => exact Nat.le_refl _
  | succ n =>
      have h := (pairs_bounds (n+1)).1
      rw [Nat.two_mul] at h
      change pairs (n+1) ≤ n
      cases e : pairs (n+1) with
      | zero => exact Nat.zero_le _
      | succ k =>
          rw [e, Nat.succ_add] at h
          exact Nat.le_trans (Nat.le_add_left _ _) (Nat.le_of_succ_le_succ h)

private theorem hidden_le_excess (ws : List Word) : hidden ws ≤ excess ws := by
  induction ws with
  | nil => exact Nat.le_refl _
  | cons w ws ih =>
      rw [hidden, excess]
      exact Nat.add_le_add (pairs_le_excess _) ih

private theorem excess_le_twice_pairs (n : Nat) : n - 1 ≤ 2 * pairs n := by
  cases n with
  | zero => exact Nat.zero_le _
  | succ n =>
      have h := (pairs_bounds (n+1)).2
      rw [Nat.mul_succ] at h
      exact Nat.le_of_succ_le_succ (Nat.le_of_succ_le_succ h)

private theorem excess_le_twice_hidden (ws : List Word) :
    excess ws ≤ 2 * hidden ws := by
  induction ws with
  | nil => exact Nat.le_refl _
  | cons w ws ih =>
      rw [excess, hidden, Nat.mul_add]
      exact Nat.add_le_add (excess_le_twice_pairs _) ih

/-- Between consecutive common survivors a block of k deletions has
    exactly max(k-1,0) adjacent pairs in the ordered list of old survivors. -/
theorem deletion_bounds (s : Phase) (ws : List Word) (h : nestedBlocks ws) :
    flips s ws + excess ws ≤ deleted ws.join ∧
    deleted ws.join ≤ flips s ws + 2 * excess ws := by
  rw [deletion_balance s ws h]
  exact ⟨Nat.add_le_add_left (excess_le_twice_hidden ws) _, Nat.add_le_add_left
    (Nat.mul_le_mul_left 2 (hidden_le_excess ws)) _⟩

/-- Every deletion is counted precisely when no block has a second deletion. -/
theorem exact_iff (s : Phase) (ws : List Word) (h : nestedBlocks ws) :
    flips s ws = deleted ws.join ↔ ∀ w ∈ ws, deleted w ≤ 1 := by
  have aux : excess ws = 0 ↔ ∀ w ∈ ws, deleted w ≤ 1 := by
    clear h
    induction ws with
    | nil => exact ⟨fun _ w hw => False.elim (List.not_mem_nil _ hw), fun _ => rfl⟩
    | cons w ws ih =>
        rw [excess]
        constructor
        · intro h u hu
          cases hu with
          | head => exact Nat.le_of_sub_eq_zero (Nat.eq_zero_of_add_eq_zero_right h)
          | tail _ hu => exact ih.mp (Nat.eq_zero_of_add_eq_zero_left h) u hu
        · intro h
          have tail := ih.mpr (fun u hu => h u (List.Mem.tail _ hu))
          have head := h w (List.Mem.head _)
          rw [tail, Nat.add_zero]
          cases e : deleted w with
          | zero => rfl
          | succ n =>
              rw [e] at head
              exact Nat.eq_zero_of_le_zero (Nat.le_of_succ_le_succ head)
  obtain ⟨lo, hi⟩ := deletion_bounds s ws h
  apply Iff.trans _ aux
  constructor
  · intro he
    rw [← he] at lo
    cases e : excess ws with
    | zero => rfl
    | succ n =>
        rw [e, Nat.add_succ] at lo
        exact False.elim (Nat.not_succ_le_self _
          (Nat.le_trans (Nat.succ_le_succ (Nat.le_add_right _ _)) lo))
  · intro hz
    rw [hz] at lo hi
    exact Nat.le_antisymm lo hi

#print axioms run_append
#print axioms changed_eq
#print axioms split_pairs
#print axioms pairs_bounds
#print axioms phase_change_iff
#print axioms deleted_append
#print axioms deletion_balance
#print axioms deletion_bounds
#print axioms exact_iff

end PrimeSieve.HenonSieve
