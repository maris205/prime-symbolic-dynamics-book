import Init

namespace PrimeSieve.RefillBitBudget

/-- One response bit selects a branch, possibly using a threshold chosen
    from the previous responses. -/
inductive DecisionTree where
  | leaf
  | split (below above : DecisionTree)

def leaves : DecisionTree → Nat
  | .leaf => 1
  | .split below above => leaves below + leaves above

def fits : DecisionTree → Nat → Prop
  | .leaf, _ => True
  | .split _ _, 0 => False
  | .split below above, budget + 1 => fits below budget ∧ fits above budget

private theorem one_le_two_pow (budget : Nat) : 1 ≤ 2 ^ budget := by
  induction budget with
  | zero => decide
  | succ budget ih =>
    rw [Nat.pow_succ]
    omega

/-- Every exact decoder needs a different leaf for each candidate layout. -/
theorem leaves_bound (tree : DecisionTree) (budget : Nat) (h : fits tree budget) :
    leaves tree ≤ 2 ^ budget := by
  induction tree generalizing budget with
  | leaf => exact one_le_two_pow budget
  | split below above ihBelow ihAbove =>
    cases budget with
    | zero => exact False.elim h
    | succ budget =>
      have lb := ihBelow budget h.1
      have ub := ihAbove budget h.2
      simp only [leaves, Nat.pow_succ]
      omega

#print axioms leaves_bound

end PrimeSieve.RefillBitBudget
