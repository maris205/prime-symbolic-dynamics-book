import Init

/-!
§6.21. Concrete AND words on the 105-wheel and their reflecting cuts.
These checks use kernel reduction, without a native compiler oracle.
-/
namespace PrimeSieve.SieveReversal

def plus : List Nat := [0, 3, 4, 7]
def minus : List Nat := [0, 1, 3, 7]

def occupied (J : List Nat) (p : Nat) : List Nat :=
  (List.range p).filter fun x => J.any fun j => j % p == x

def pulse (J : List Nat) (t : Nat) : Bool :=
  J.all fun j => [3,5,7].all fun p => (2*(t+j)+1) % p != 0

def supports (J : List Nat) : List Nat :=
  (List.range 105).filter (pulse J)

def cuts (xs : List Nat) : List Nat :=
  (List.range 105).filter fun k =>
    xs.all fun t => xs.contains ((2*k+209-t) % 105)

-- At the cut k the reflected time is 2*k-1-t mod 105.
theorem reflected_time {k t : Nat} (ht : t < 105) :
    ((2*k+209-t) % 105 + t + 1) % 105 = (2*k) % 105 := by
  omega

theorem same_counts :
    ([3,5,7].map fun p => (occupied plus p).length) = [2,4,3] ∧
    ([3,5,7].map fun p => (occupied minus p).length) = [2,4,3] := by
  decide

set_option maxRecDepth 4096
set_option maxHeartbeats 1000000

theorem support_plus : supports plus = [11,26,71,86] := by decide
theorem support_minus : supports minus = [8,53,68,83] := by decide

theorem cuts_plus : cuts (supports plus) = [49] := by
  rw [support_plus]
  decide

theorem cuts_minus : cuts (supports minus) = [] := by
  rw [support_minus]
  decide

#print axioms reflected_time
#print axioms same_counts
#print axioms support_plus
#print axioms support_minus
#print axioms cuts_plus
#print axioms cuts_minus

end PrimeSieve.SieveReversal
