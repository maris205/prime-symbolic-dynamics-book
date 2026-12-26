import Init

/-!
Cross-layer exchange in a block of four rows. Bits encode signs by
false = +1 and true = -1. Rows and ranks are written high bit first.
The two seed bits are the physical orientations after ranking the hits.
Equal weights on the four seeds are assumed for the moment identities.
-/

namespace PrimeSieve.CrossLayer

abbrev Bits := Bool × Bool

def pick (p : Bits) (j : Bool) := if j then p.2 else p.1
def child (r s : Bits) := xor r.2 (pick s r.1)
def fine (f s : Bits) (j : Bool) := xor (xor s.1 s.2) (pick f j)

/-- f is the pair of prescribed flips, r the row, s the two seed bits. -/
def rank (f r s : Bits) : Bits :=
  let j := child r s
  (j, xor r.1 (fine f s j))

def source (f r v : Bits) : Bits :=
  let own := xor r.2 v.1
  let other := xor own (xor (xor r.1 v.2) (pick f v.1))
  if r.1 then (other, own) else (own, other)

def row (f s v : Bits) : Bits :=
  let side := xor v.2 (fine f s v.1)
  (side, xor v.1 (pick s side))

/-- Each row visits each rank once as the seed ranges over four pairs. -/
theorem uniform_rank (f r s v : Bits) : rank f r s = v ↔ s = source f r v := by
  rcases f with ⟨a,b⟩
  rcases r with ⟨c,d⟩
  rcases s with ⟨x,y⟩
  rcases v with ⟨j,k⟩
  cases a <;> cases b <;> cases c <;> cases d <;>
    cases x <;> cases y <;> cases j <;> cases k <;> decide

/-- For each seed every rank is occupied by precisely one row. -/
theorem rank_permutation (f s r v : Bits) : rank f r s = v ↔ r = row f s v := by
  rcases f with ⟨a,b⟩
  rcases r with ⟨c,d⟩
  rcases s with ⟨x,y⟩
  rcases v with ⟨j,k⟩
  cases a <;> cases b <;> cases c <;> cases d <;>
    cases x <;> cases y <;> cases j <;> cases k <;> decide

/-- Four conditional weights in a common integer unit. Balance given
    either one of the two seed bits leaves one free parameter. -/
theorem checkerboard (a b c d w : Int) :
    a+b=w ∧ c+d=w ∧ a+c=w ∧ b+d=w ↔
    a=d ∧ b=c ∧ b=w-a := by omega

def sign (x : Bool) : Int := if x then -1 else 1

theorem fine_product (f s : Bits) (j : Bool) :
    sign (fine f s j) = sign (pick f j) * sign s.1 * sign s.2 := by
  rcases f with ⟨a,b⟩
  rcases s with ⟨x,y⟩
  cases a <;> cases b <;> cases x <;> cases y <;> cases j <;> decide

/-- Sum over four equally weighted seeds. -/
def mass (g : Bits → Int) :=
  g (false,false) + g (false,true) + g (true,false) + g (true,true)

/-! The second rule borrows two fair bits from another parent. -/

/-- u supplies the two external directions, one per first child. -/
def borrowedRank (r s u : Bits) : Bits :=
  let j := child r s
  (j, xor r.1 (pick u j))

def borrowedRow (s u v : Bits) : Bits :=
  let side := xor v.2 (pick u v.1)
  (side, xor v.1 (pick s side))

theorem borrowed_permutation (s u r v : Bits) :
    borrowedRank r s u = v ↔ r = borrowedRow s u v := by
  rcases s with ⟨x,y⟩
  rcases u with ⟨a,b⟩
  rcases r with ⟨c,d⟩
  rcases v with ⟨j,k⟩
  cases x <;> cases y <;> cases a <;> cases b <;>
    cases c <;> cases d <;> cases j <;> cases k <;> decide

/-- Exactly four of the sixteen joint seeds give any specified rank. -/
theorem borrowed_uniform (r v : Bits) :
    mass (fun s => mass (fun u => if borrowedRank r s u = v then 1 else 0)) = 4 := by
  rcases r with ⟨c,d⟩
  rcases v with ⟨j,k⟩
  cases c <;> cases d <;> cases j <;> cases k <;> decide

/-- Fixed local seeds allow an arbitrary local pair of flips. -/
def mixedRank (mask : Bits → Bits) (r s u : Bits) : Bits :=
  borrowedRank r s (xor u.1 (mask s).1, xor u.2 (mask s).2)

theorem mixed_permutation (mask : Bits → Bits) (s u r v : Bits) :
    mixedRank mask r s u = v ↔
    r = borrowedRow s (xor u.1 (mask s).1, xor u.2 (mask s).2) v :=
  borrowed_permutation _ _ _ _

private theorem flip_mass (f : Bits) (g : Bits → Int) :
    mass (fun u => g (xor u.1 f.1, xor u.2 f.2)) = mass g := by
  rcases f with ⟨a,b⟩
  cases a <;> cases b <;> simp [mass] <;> omega

theorem mixed_uniform (mask : Bits → Bits) (r v : Bits) :
    mass (fun s => mass (fun u =>
      if mixedRank mask r s u = v then 1 else 0)) = 4 := by
  have eq (s : Bits) := flip_mass (mask s)
    (fun u => if borrowedRank r s u = v then 1 else 0)
  unfold mixedRank
  simp only [eq]
  exact borrowed_uniform r v

/-- z0 = external0 XOR y and z1 = external1 XOR x. -/
theorem swapped_uniform (r v : Bits) :
    mass (fun s => mass (fun u =>
      if borrowedRank r s (xor u.1 s.2, xor u.2 s.1) = v then 1 else 0)) = 4 :=
  mixed_uniform (fun s => (s.2,s.1)) r v

def coarseStep (a b : Int) (s : Bits) :=
  sign s.1 * a + sign s.2 * b

def fineStep (c d e : Int) (s : Bits) :=
  sign s.1 * sign s.2 * c + sign s.2 * d + sign s.1 * e

/-- Coarse and fine changes are both centered. -/
theorem centered (a b c d e : Int) :
    mass (coarseStep a b) = 0 ∧ mass (fineStep c d e) = 0 := by
  simp [mass, coarseStep, fineStep, sign, Int.neg_mul]
  omega

theorem cross_term (a b c d e : Int) :
    mass (fun s => coarseStep a b s * fineStep c d e s) = 4*(a*e+b*d) := by
  simp only [mass, coarseStep, fineStep, sign, Bool.false_eq_true, if_false, if_true,
    Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.neg_neg]
  omega

theorem fine_energy (c d e : Int) :
    mass (fun s => fineStep c d e s * fineStep c d e s) = 4*(c*c+d*d+e*e) := by
  simp only [mass, fineStep, sign, Bool.false_eq_true, if_false, if_true,
    Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.neg_neg]
  omega

/-- Completing the square yields the surviving packet energy. -/
theorem packet_energy (a b c d e : Int) :
    mass (fun s => (coarseStep a b s + fineStep c d e s) *
      (coarseStep a b s + fineStep c d e s)) =
      4*(c*c+(b+d)*(b+d)+(a+e)*(a+e)) := by
  have combine (s : Bits) :
      coarseStep a b s + fineStep c d e s = fineStep c (b+d) (a+e) s := by
    simp only [coarseStep, fineStep, Int.mul_add]
    omega
  simp only [combine]
  exact fine_energy _ _ _

/-! A decreasing threshold table with exact cancellation.
    The four rows accept 2,1,1,0 initial ranks respectively. -/

def num (v : Bits) : Nat := (if v.1 then 2 else 0) + (if v.2 then 1 else 0)
def cutoff (r : Bits) : Nat := (if r.1 then 0 else 1) + (if r.2 then 0 else 1)
def test (r v : Bits) : Int := if num v < cutoff r then 1 else 0

def initial4 := mass (fun r => mass (test r))
def middle4 (s : Bits) :=
  mass (fun r => 2*(test r (child r s, false) + test r (child r s, true)))
def final4 (f s : Bits) := mass (fun r => 4*test r (rank f r s))

def first4 (s : Bits) := middle4 s - initial4
def second4 (f s : Bits) := final4 f s - middle4 s

theorem cancellation (g : Bool) (s : Bits) :
    initial4 = 4 ∧ final4 (false,g) s = 4 ∧
    second4 (false,g) s = -first4 s := by
  rcases s with ⟨x,y⟩
  cases g <;> cases x <;> cases y <;> decide

/-- The increments are scaled by 4, and mass is 4 times expectation.
    The covariance after undoing these factors is -8/64 = -1/8. -/
theorem negative_example (g : Bool) :
    mass first4 = 0 ∧ mass (second4 (false,g)) = 0 ∧
    mass (fun s => first4 s * first4 s) = 8 ∧
    mass (fun s => second4 (false,g) s * second4 (false,g) s) = 8 ∧
    mass (fun s => first4 s * second4 (false,g) s) = -8 := by
  cases g <;> decide

theorem positive_example (g : Bool) :
    mass (second4 (true,g)) = 0 ∧
    mass (fun s => first4 s * second4 (true,g) s) = 8 := by
  cases g <;> decide

#print axioms uniform_rank
#print axioms rank_permutation
#print axioms checkerboard
#print axioms fine_product
#print axioms borrowed_permutation
#print axioms borrowed_uniform
#print axioms mixed_permutation
#print axioms mixed_uniform
#print axioms swapped_uniform
#print axioms centered
#print axioms cross_term
#print axioms fine_energy
#print axioms packet_energy
#print axioms cancellation
#print axioms negative_example
#print axioms positive_example

end PrimeSieve.CrossLayer
