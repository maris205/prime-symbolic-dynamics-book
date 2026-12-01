import Init

namespace PrimeSieve.TwoSieveMemory

/-- An offset is deleted if it lies in either specified residue class. -/
def hit (q r a b x : Nat) : Prop := x % q = a ∨ x % r = b

instance (q r a b x : Nat) : Decidable (hit q r a b x) :=
  inferInstanceAs (Decidable (x % q = a ∨ x % r = b))

def sieve (q r a b : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => if hit q r a b x then sieve q r a b xs else x :: sieve q r a b xs

/- These are the possible families of hole pairs which have killed every
   position seen so far in a single pass through the omitted entries. -/
private inductive Region where
  | all | cross (i j : Nat) | row (i : Nat) | col (j : Nat)
  | pair (i j u v : Nat) | point (i j : Nat) | empty

namespace Region

private def admits (a b : Nat) : Region → Prop
  | .all => True
  | .cross i j => a = i ∨ b = j
  | .row i => a = i
  | .col j => b = j
  | .pair i j u v => (a = i ∧ b = j) ∨ (a = u ∧ b = v)
  | .point i j => a = i ∧ b = j
  | .empty => False

private def credit : Region → Nat
  | .all => 4
  | .cross .. => 3
  | .row .. | .col .. | .pair .. => 2
  | .point .. => 1
  | .empty => 0

private def advance (u v : Nat) : Region → Region
  | .all => .cross u v
  | .cross i j =>
    if i = u then (if j = v then .cross i j else .row i)
    else (if j = v then .col j else .pair i v u j)
  | .row i => if i = u then .row i else .point i v
  | .col j => if j = v then .col j else .point u j
  | .pair i j h l =>
    if i = u ∨ j = v then
      (if h = u ∨ l = v then .pair i j h l else .point i j)
    else (if h = u ∨ l = v then .point h l else .empty)
  | .point i j => if i = u ∨ j = v then .point i j else .empty
  | .empty => .empty

private theorem advance_spec (s : Region) (u v a b : Nat) :
    let t := advance u v s
    (admits a b t ↔ admits a b s ∧ (u = a ∨ v = b)) ∧
    credit t ≤ credit s ∧
    (credit s ≤ credit t → admits a b s → u = a ∨ v = b) := by
  cases s <;> simp only [advance] <;>
    repeat' split
  all_goals simp [admits, credit] <;> omega

end Region

/-- Each original offset can only be kept in place or omitted. -/
inductive Selection where
  | nil
  | keep (x : Nat) (tail : Selection)
  | omit (x : Nat) (tail : Selection)

namespace Selection

def input : Selection → List Nat
  | .nil => []
  | .keep x p | .omit x p => x :: input p

def output : Selection → List Nat
  | .nil => []
  | .keep x p => x :: output p
  | .omit _ p => output p

private def empty : List Nat → Selection
  | [] => .nil
  | x :: xs => .omit x (empty xs)

private theorem empty_spec (xs : List Nat) :
    (empty xs).input = xs ∧ (empty xs).output = [] := by
  induction xs with
  | nil => exact ⟨rfl, rfl⟩
  | cons x xs ih => simpa [empty, input, output] using ih

/-- Every one of the first k surviving entries has its keep bit set. -/
private def covers (q r a b k : Nat) : Selection → Prop
  | .nil => True
  | .keep x p => covers q r a b (if hit q r a b x then k else k - 1) p
  | .omit x p => (k = 0 ∨ hit q r a b x) ∧ covers q r a b k p

private theorem covers_zero (q r a b : Nat) (p : Selection) :
    covers q r a b 0 p := by
  induction p with
  | nil => trivial
  | keep _ _ ih => simpa [covers] using ih
  | omit _ _ ih => simpa [covers] using ih

/-- Augment only previously omitted positions. A credit decrease means that
    this offset is the earliest surviving omission for at least one open pair. -/
private def augment (q r : Nat) (s : Region) : Selection → Selection
  | .nil => .nil
  | .keep x p => .keep x (augment q r s p)
  | .omit x p =>
    let t := Region.advance (x % q) (x % r) s
    if Region.credit t < Region.credit s then .keep x (augment q r t p)
    else .omit x (augment q r t p)

private theorem augment_spec (q r : Nat) (p : Selection) (s : Region) :
    (augment q r s p).input = p.input ∧
    (augment q r s p).output.length ≤ p.output.length + s.credit := by
  induction p generalizing s with
  | nil => exact ⟨rfl, Nat.zero_le _⟩
  | keep x p ih =>
    obtain ⟨hi, hl⟩ := ih s
    simp [augment, input, output, hi]
    omega
  | omit x p ih =>
    let t := Region.advance (x % q) (x % r) s
    obtain ⟨hi, hl⟩ := ih t
    have le : t.credit ≤ s.credit := (Region.advance_spec s _ _ 0 0).2.1
    by_cases h : t.credit < s.credit
    · change input (if t.credit < s.credit then _ else _) = _ ∧
        (output (if t.credit < s.credit then _ else _)).length ≤ _
      simp only [if_pos h, input, output, hi, List.length_cons, true_and]
      dsimp [t] at hl h
      omega
    · change input (if t.credit < s.credit then _ else _) = _ ∧
        (output (if t.credit < s.credit then _ else _)).length ≤ _
      simp only [if_neg h, input, output, hi, true_and]
      dsimp [t] at hl le
      omega

private theorem augment_keeps (q r a b : Nat) (p : Selection) (s : Region) (k : Nat)
    (hc : covers q r a b k p) : covers q r a b k (augment q r s p) := by
  induction p generalizing s k with
  | nil => trivial
  | keep x p ih => exact ih _ _ hc
  | omit x p ih =>
    let t := Region.advance (x % q) (x % r) s
    by_cases less : t.credit < s.credit
    · change covers q r a b k (if t.credit < s.credit then _ else _)
      rw [if_pos less]
      rcases hc.1 with hk | hx
      · subst k; exact covers_zero _ _ _ _ _
      · simp only [covers, if_pos hx]
        exact ih _ _ hc.2
    · change covers q r a b k (if t.credit < s.credit then _ else _)
      rw [if_neg less]
      exact ⟨hc.1, ih _ _ hc.2⟩

private theorem augment_adds (q r a b : Nat) (p : Selection) (s : Region) (k : Nat)
    (openPair : s.admits a b) (hc : covers q r a b k p) :
    covers q r a b (k+1) (augment q r s p) := by
  induction p generalizing s k with
  | nil => trivial
  | keep x p ih =>
    by_cases hx : hit q r a b x
    · simp [covers, augment, hx] at hc ⊢
      exact ih _ _ openPair hc
    · simp [covers, augment, hx] at hc ⊢
      cases k with
      | zero => exact covers_zero _ _ _ _ _
      | succ k => exact ih _ _ openPair hc
  | omit x p ih =>
    let t := Region.advance (x % q) (x % r) s
    have step := Region.advance_spec s (x % q) (x % r) a b
    by_cases less : t.credit < s.credit
    · change covers q r a b (k+1) (if t.credit < s.credit then _ else _)
      rw [if_pos less]
      by_cases hx : hit q r a b x
      · simp only [covers, if_pos hx]
        exact ih _ _ (step.1.mpr ⟨openPair, hx⟩) hc.2
      · simp only [covers, if_neg hx, Nat.succ_sub_one]
        exact augment_keeps _ _ _ _ _ _ _ hc.2
    · change covers q r a b (k+1) (if t.credit < s.credit then _ else _)
      rw [if_neg less]
      have hx : hit q r a b x := step.2.2 (Nat.le_of_not_lt less) openPair
      exact ⟨Or.inr hx, ih _ _ (step.1.mpr ⟨openPair, hx⟩) hc.2⟩

private theorem readout (q r a b k : Nat) (p : Selection) (hc : covers q r a b k p) :
    (sieve q r a b p.output).take k = (sieve q r a b p.input).take k := by
  induction p generalizing k with
  | nil => rfl
  | keep x p ih =>
    by_cases hx : hit q r a b x
    · simp [covers, hx] at hc
      simpa [input, output, sieve, hx] using ih k hc
    · cases k with
      | zero => rfl
      | succ k =>
        simp [covers, hx] at hc
        simpa only [input, output, sieve, if_neg hx, List.take] using congrArg (x :: ·) (ih k hc)
  | omit x p ih =>
    rcases hc.1 with hk | hx
    · subst k; rfl
    · simpa [input, output, sieve, hx] using ih k hc.2

private theorem exists_cover (q r k : Nat) (xs : List Nat) :
    ∃ p : Selection, p.input = xs ∧ p.output.length ≤ 4*k ∧ ∀ a b, covers q r a b k p := by
  induction k with
  | zero =>
    refine ⟨empty xs, (empty_spec xs).1, ?_, fun a b => covers_zero q r a b _⟩
    simp [(empty_spec xs).2]
  | succ k ih =>
    obtain ⟨p, hi, hl, hc⟩ := ih
    obtain ⟨same, cost⟩ := augment_spec q r p .all
    refine ⟨augment q r .all p, same.trans hi, ?_, fun a b =>
      augment_adds q r a b p .all k trivial (hc a b)⟩
    simp only [Region.credit] at cost
    omega

end Selection

/-- One common ordered subsequence answers every pair of hole residues.
    If fewer than k positions survive both sieves the entire surviving list
    is recovered. No assumptions on order, distinctness, or primality are needed. -/
theorem common_subsequence (q r k : Nat) (xs : List Nat) :
    ∃ p : Selection, p.input = xs ∧ p.output.length ≤ 4*k ∧ ∀ a b,
      (sieve q r a b p.output).take k = (sieve q r a b xs).take k := by
  obtain ⟨p, hi, hl, hc⟩ := Selection.exists_cover q r k xs
  exact ⟨p, hi, hl, fun a b => hi ▸ Selection.readout q r a b k p (hc a b)⟩

#print axioms common_subsequence

end PrimeSieve.TwoSieveMemory

namespace PrimeSieve.TwoSieveExample

/-- The one-hole records agree in two actual length-19 integer windows.
With the same two successive holes they must refill from different offsets,
and even the comparisons of their final gap lengths disagree. -/
theorem refresh_collision :
    let offsets := fun (n m : Nat) =>
      (List.range 19).filter (fun j => Nat.gcd (n + j) m == 1)
    let sift := fun (xs : List Nat) (p a : Nat) =>
      xs.filter (fun j => j % p != a)
    -- Union of all first-three replies, listed in the original order.
    let record := fun (xs : List Nat) (p : Nat) =>
      xs.filter (fun j => (List.range p).any (fun a => ((sift xs p a).take 3).contains j))
    let left := offsets 7 30
    let right := offsets 1393 30
    let carry := sift (record left 7) 7 0
    let nextL := offsets 7 210
    let nextR := offsets 1393 210
    let lastL := offsets 7 2310
    let lastR := offsets 1393 2310
    let missing := fun (target : List Nat) => target.filter (fun j => !carry.contains j)
    left = [0,4,6,10,12,16] ∧ right = [0,4,6,10,16,18] ∧
    record left 7 = [0,4,6,10] ∧ record right 7 = record left 7 ∧
    sift left 7 0 = nextL ∧ sift right 7 0 = nextR ∧
    carry = [4,6,10] ∧
    record nextL 11 = [4,6,10,12] ∧ record nextR 11 = [4,6,10,16] ∧
    missing (record nextL 11) = [12] ∧ missing (record nextR 11) = [16] ∧
    sift nextL 11 4 = lastL ∧ sift nextR 11 4 = lastR ∧
    lastL.take 3 = [6,10,12] ∧ lastR.take 3 = [6,10,16] := by
  decide

#print axioms refresh_collision

end PrimeSieve.TwoSieveExample
