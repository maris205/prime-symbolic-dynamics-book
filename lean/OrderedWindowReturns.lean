import Init

/-! The input lists record old surviving offsets in increasing order.
The preservation proof itself needs only their order in the list. -/
namespace PrimeSieve.OrderedWindowReturns

/-- Delete a single residue class without reordering the remaining offsets. -/
def sieve (q a : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs =>
    if x % q = a then sieve q a xs else x :: sieve q a xs

def firstThree : List Nat → Option (Nat × Nat × Nat)
  | x :: y :: z :: _ => some (x, y, z)
  | _ => none

/-- A short finite window has no pair of successive internal gaps. -/
def gaps (xs : List Nat) : Option (Nat × Nat) :=
  (firstThree xs).map (fun (x, y, z) => (y - x, z - y))

private def clean (q a : Nat) : List Nat → Prop
  | [] => True
  | x :: xs => x % q ≠ a ∧ clean q a xs

private theorem sieve_clean (q a : Nat) (xs : List Nat) : clean q a (sieve q a xs) := by
  induction xs with
  | nil => trivial
  | cons x xs ih =>
    by_cases hit : x % q = a
    · simpa [sieve, hit] using ih
    · simpa [sieve, hit, clean] using ih

private theorem first_three_clean {q a x y z : Nat} {xs : List Nat}
    (hc : clean q a xs) (h : firstThree xs = some (x, y, z)) :
    x % q ≠ a ∧ y % q ≠ a ∧ z % q ≠ a := by
  cases xs with
  | nil => cases h
  | cons i xs =>
    cases xs with
    | nil => cases h
    | cons j xs =>
      cases xs with
      | nil => cases h
      | cons k xs =>
        cases h
        exact ⟨hc.1, hc.2.1, hc.2.2.1⟩

/-- This equivalence concerns the triple of positions itself. Different triples
can have the same gap lengths, or the same comparison of those lengths. -/
theorem first_three_preserved_iff (q a x y z : Nat) (tail : List Nat) :
    firstThree (sieve q a (x :: y :: z :: tail)) = some (x, y, z) ↔
    x % q ≠ a ∧ y % q ≠ a ∧ z % q ≠ a := by
  constructor
  · exact first_three_clean (sieve_clean q a _)
  · rintro ⟨hx, hy, hz⟩
    simp [sieve, hx, hy, hz, firstThree]

/-- At the residues of the first three offsets read the filtered list.
At all other residues simply reuse the old gap pair. -/
def gapAnswer (q a : Nat) (xs : List Nat) : Option (Nat × Nat) :=
  match firstThree xs with
  | none => none
  | some (x, y, z) =>
    if x % q = a ∨ y % q = a ∨ z % q = a then gaps (sieve q a xs)
    else some (y - x, z - y)

theorem gap_answer_correct (q a : Nat) (xs : List Nat) :
    gapAnswer q a xs = gaps (sieve q a xs) := by
  cases xs with
  | nil => rfl
  | cons x xs =>
    cases xs with
    | nil =>
      by_cases hx : x % q = a <;> simp [gapAnswer, sieve, firstThree, gaps, hx]
    | cons y xs =>
      cases xs with
      | nil =>
        by_cases hx : x % q = a <;> by_cases hy : y % q = a <;>
          simp [gapAnswer, sieve, firstThree, gaps, hx, hy]
      | cons z tail =>
        by_cases hit : x % q = a ∨ y % q = a ∨ z % q = a
        · simp [gapAnswer, firstThree, hit]
        · have hx : x % q ≠ a := fun h => hit (Or.inl h)
          have hy : y % q ≠ a := fun h => hit (Or.inr (Or.inl h))
          have hz : z % q ≠ a := fun h => hit (Or.inr (Or.inr h))
          simp [gapAnswer, firstThree, hit, gaps, sieve, hx, hy, hz]

/-- Enumerate the actual window [23,32) against gcd before and after adding 5.
The first surviving position stays fixed; the next two gap lengths reverse order. -/
theorem wheel_order_reversal :
    let offsets := fun (m : Nat) => (List.range 9).filter (fun j => Nat.gcd (23+j) m == 1)
    offsets 6 = [0, 2, 6, 8] ∧
    sieve 5 2 (offsets 6) = offsets 30 ∧
    gaps (offsets 6) = some (2, 4) ∧
    gaps (offsets 30) = some (6, 2) := by decide

/-- At length 2q+1, the parity and the entire labelled class-count vector
can agree while the surviving gap orders at the very same hole differ. -/
theorem parity_profile_collision :
    let old := fun (n : Nat) => (List.range 15).filter (fun j => Nat.gcd (n + j) 30 == 1)
    let new := fun (n : Nat) => (List.range 15).filter (fun j => Nat.gcd (n + j) 210 == 1)
    let profile := fun (xs : List Nat) =>
      (List.range 7).map (fun r => (xs.filter (fun j => j % 7 == r)).length)
    old 5 = [2, 6, 8, 12, 14] ∧ old 131 = [0, 2, 6, 8, 12] ∧
    profile (old 5) = [1, 1, 1, 0, 0, 1, 1] ∧ profile (old 131) = profile (old 5) ∧
    sieve 7 2 (old 5) = new 5 ∧ sieve 7 2 (old 131) = new 131 ∧
    gaps (new 5) = some (2, 4) ∧ gaps (new 131) = some (6, 2) := by decide

/-- In a window of length at most 2q, residue mod an odd q and parity
determine an offset. The upper bound H is excluded from the window. -/
theorem parity_residue_injective {q H j k : Nat} (odd : q % 2 = 1)
    (short : H ≤ 2 * q) (hj : j < H) (hk : k < H)
    (sameResidue : j % q = k % q) (sameParity : j % 2 = k % 2) : j = k := by
  have residue (n : Nat) (hn : n < H) :
      n % q = if n < q then n else n - q := by
    split
    · exact Nat.mod_eq_of_lt (by assumption)
    · rename_i large
      have smaller : n - q < q := by omega
      have expand : n = (n - q) + q := by omega
      calc n % q = ((n - q) + q) % q := congrArg (fun t => t % q) expand
           _ = n - q := by simp [Nat.mod_eq_of_lt smaller]
  rw [residue j hj, residue k hk] at sameResidue
  split at sameResidue <;> split at sameResidue <;> omega

/-- A witness that the output is obtained from the input by deletions alone. -/
inductive Selection where
  | nil
  | keep (x : Nat) (tail : Selection)
  | omit (x : Nat) (tail : Selection)

namespace Selection

def input : Selection → List Nat
  | .nil => []
  | .keep x tail | .omit x tail => x :: tail.input

def output : Selection → List Nat
  | .nil => []
  | .keep x tail => x :: tail.output
  | .omit _ tail => tail.output

private def empty : List Nat → Selection
  | [] => .nil
  | x :: xs => .omit x (empty xs)

private theorem empty_spec (xs : List Nat) :
    (empty xs).input = xs ∧ (empty xs).output = [] := by
  induction xs with
  | nil => exact ⟨rfl, rfl⟩
  | cons x xs ih => simpa [empty, input, output] using ih

/-- All of the first k offsets that survive a have been marked for retention. -/
private def covers (q a k : Nat) : Selection → Prop
  | .nil => True
  | .keep x tail => covers q a (if x % q = a then k else k - 1) tail
  | .omit x tail => (k = 0 ∨ x % q = a) ∧ covers q a k tail

private theorem covers_zero (q a : Nat) (p : Selection) : covers q a 0 p := by
  induction p with
  | nil => trivial
  | keep _ _ ih => simpa [covers] using ih
  | omit _ _ ih => simpa [covers] using ih

/-- Retain the earliest previously omitted entry that survives this hole. -/
private def promote (q a : Nat) : Selection → Selection
  | .nil => .nil
  | .keep x tail => .keep x (promote q a tail)
  | .omit x tail => if x % q = a then .omit x (promote q a tail) else .keep x tail

private theorem promote_spec (q a : Nat) (p : Selection) :
    (promote q a p).input = p.input ∧
    (promote q a p).output.length ≤ p.output.length + 1 := by
  induction p with
  | nil => exact ⟨rfl, Nat.zero_le _⟩
  | keep x p ih => simp [promote, input, output, ih.1]; omega
  | omit x p ih =>
    by_cases hit : x % q = a
    · simpa [promote, hit, input, output] using ih
    · simp [promote, hit, input, output]

private theorem promote_keeps (q a b k : Nat) (p : Selection)
    (h : covers q b k p) : covers q b k (promote q a p) := by
  induction p generalizing k with
  | nil => trivial
  | keep x p ih => exact ih _ h
  | omit x p ih =>
    by_cases hit : x % q = a
    · simpa only [promote, if_pos hit, covers] using And.intro h.1 (ih _ h.2)
    · simp only [promote, if_neg hit, covers]
      rcases h.1 with zero | hb
      · subst k; simpa using covers_zero q b p
      · simpa [hb] using h.2

private theorem promote_adds (q a k : Nat) (p : Selection)
    (h : covers q a k p) : covers q a (k+1) (promote q a p) := by
  induction p generalizing k with
  | nil => trivial
  | keep x p ih =>
    by_cases hit : x % q = a
    · simp [covers, promote, hit] at h ⊢
      exact ih _ h
    · simp [covers, promote, hit] at h ⊢
      cases k with
      | zero => exact covers_zero q a _
      | succ k => exact ih k h
  | omit x p ih =>
    by_cases hit : x % q = a
    · simp [promote, hit, covers]
      exact ih _ h.2
    · simp [promote, hit, covers]
      exact h.2

private theorem covers_readout (q a k : Nat) (p : Selection) (h : covers q a k p) :
    (sieve q a p.output).take k = (sieve q a p.input).take k := by
  induction p generalizing k with
  | nil => rfl
  | keep x p ih =>
    by_cases hit : x % q = a
    · simp [covers, hit] at h
      simpa [input, output, sieve, hit] using ih k h
    · cases k with
      | zero => rfl
      | succ k =>
        simp [covers, hit] at h
        simpa only [input, output, sieve, if_neg hit, List.take] using
          congrArg (x :: ·) (ih k h)
  | omit x p ih =>
    rcases h.1 with zero | hit
    · subst k; rfl
    · simpa [input, output, sieve, hit] using ih k h.2

private theorem exists_cover (q k : Nat) (xs : List Nat) :
    ∃ p : Selection, p.input = xs ∧ p.output.length ≤ 2*k ∧ ∀ a, covers q a k p := by
  induction k generalizing xs with
  | zero =>
    refine ⟨empty xs, (empty_spec xs).1, ?_, fun a => covers_zero q a _⟩
    simp [(empty_spec xs).2]
  | succ k ih =>
    cases xs with
    | nil => exact ⟨.nil, rfl, Nat.zero_le _, fun _ => trivial⟩
    | cons x xs =>
      obtain ⟨p, orig, size, allHoles⟩ := ih xs
      obtain ⟨src, bound⟩ := promote_spec q (x % q) p
      refine ⟨.keep x (promote q (x % q) p), ?_, ?_, ?_⟩
      · simp [input, src, orig]
      · simp only [output, List.length_cons]; omega
      · intro a
        by_cases hit : x % q = a
        · subst a; simpa [covers] using promote_adds q (x % q) k p (allHoles _)
        · simpa [covers, hit] using promote_keeps q (x % q) a k p (allHoles a)

end Selection

/-- One order-preserving subsequence of length at most 2k reproduces the first
k surviving positions for every hole, even when fewer than k positions survive. -/
theorem common_subsequence (q k : Nat) (xs : List Nat) :
    ∃ p : Selection, p.input = xs ∧ p.output.length ≤ 2*k ∧
    ∀ a, (sieve q a p.output).take k = (sieve q a xs).take k := by
  obtain ⟨p, orig, size, allHoles⟩ := Selection.exists_cover q k xs
  refine ⟨p, orig, size, fun a => ?_⟩
  rw [← orig]
  exact Selection.covers_readout q a k p (allHoles a)

#print axioms common_subsequence
#print axioms parity_residue_injective
#print axioms first_three_preserved_iff
#print axioms gap_answer_correct
#print axioms wheel_order_reversal
#print axioms parity_profile_collision

end PrimeSieve.OrderedWindowReturns
