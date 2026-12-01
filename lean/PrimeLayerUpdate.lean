import Init

/-! A finite prime-layer update, expressed in the old and new CRT coordinates. -/
namespace PrimeSieve
namespace PrimeLayer

/-- Number of indices from zero through n-1 selected by a Boolean observation. -/
def countBelow : Nat → (Nat → Bool) → Nat
  | 0, _ => 0
  | n + 1, test => countBelow n test + (if test n then 1 else 0)

/-- In the new coordinate r, the new hole kills at least one required offset. -/
def forbidden (q : Nat) (offsets : List Nat) (r : Nat) : Bool :=
  offsets.any fun h => (r + h) % q == 0

def badPhaseCount (q : Nat) (offsets : List Nat) : Nat :=
  countBelow q (forbidden q offsets)

/-- Count pairs directly, testing each row and column jointly. -/
def countPairs : Nat → Nat → (Nat → Nat → Bool) → Nat
  | 0, _, _ => 0
  | n + 1, q, test => countPairs n q test + countBelow q (test n)

private theorem count_complement (n : Nat) (test : Nat → Bool) :
    countBelow n (fun i => !(test i)) + countBelow n test = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    cases answer : test n <;> simp [countBelow, answer] <;> omega

private theorem count_false (n : Nat) : countBelow n (fun _ => false) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [countBelow, ih]

/-- For an arbitrary set of old roots and any pattern of required survivors,
the count in CRT coordinates is the old count times the number of good phases.
In the arithmetic application q is a prime coprime to the old modulus M. -/
theorem layer_count (M q : Nat) (old : Nat → Bool) (offsets : List Nat) :
    countPairs M q (fun x r => old x && !(forbidden q offsets r)) =
      countBelow M old * (q - badPhaseCount q offsets) := by
  have good : countBelow q (fun r => !(forbidden q offsets r)) =
      q - badPhaseCount q offsets := by
    have eq := count_complement q (forbidden q offsets)
    unfold badPhaseCount
    omega
  induction M with
  | zero => simp [countPairs, countBelow]
  | succ n ih =>
    cases active : old n <;>
      simp [countPairs, countBelow, active, ih, count_false, good, Nat.add_mul]

/-- A concrete check of discarded phases. A collision of offsets only counts once. -/
theorem pair_local_counts :
    [2, 6, 10, 30].map (fun h => 3 - badPhaseCount 3 [0, h]) = [1, 2, 1, 2] ∧
    [2, 6, 10, 30].map (fun h => 5 - badPhaseCount 5 [0, h]) = [3, 3, 4, 4] := by
  decide

/-- Offset positions [0,2,6] above the surviving old class mod 2.
The unique lifts with a given new phase r share the same output word. -/
def liftedTriple (r : Nat) : List Bool :=
  [0, 2, 6].map fun h => (r + h) % 3 != 0

theorem mixed_triple :
    [0, 1, 2].map liftedTriple =
      [[false, true, false], [true, false, true], [true, true, true]] ∧
    countBelow 3 (fun r => liftedTriple r == [true, false, true]) = 1 ∧
    countBelow 3 (fun r => liftedTriple r == [true, true, false]) = 0 := by
  decide

/-- Start an eleven-position window at c + 6t for each of the five lifts.
Both old windows have four survivors. Their new survivor counts have different
frequencies after sieving by 5. -/
theorem window_count_frequencies :
    let survivors := fun (modulus c t : Nat) =>
      countBelow 11 (fun j => Nat.gcd (c + 6 * t + j) modulus == 1)
    let frequencies := fun (c : Nat) =>
      [2, 3, 4].map (fun k => countBelow 5 (fun t => survivors 30 c t == k))
    countBelow 5 (fun t => survivors 6 1 t == 4) = 5 ∧
    countBelow 5 (fun t => survivors 6 3 t == 4) = 5 ∧
    frequencies 1 = [1, 2, 2] ∧ frequencies 3 = [0, 4, 1] := by
  decide

#print axioms layer_count
#print axioms pair_local_counts
#print axioms mixed_triple
#print axioms window_count_frequencies

end PrimeLayer
end PrimeSieve
