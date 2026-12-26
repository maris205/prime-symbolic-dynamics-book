import Init

/-!
One depth of the shared phase tree, conditional on its prefixes.
Every address receives a Walsh sign from the same random mask and the
same extra fair bit.  The two groups at that address take opposite signs.
Integer weights allow a common denominator to be cleared before averaging.
All cube sums below use counting measure.
-/

namespace PrimeSieve.PhaseMemory

abbrev Word := List Bool

def cube : Nat → (Word → Int) → Int
  | 0, f => f []
  | m+1, f => cube m (fun x => f (false :: x)) + cube m (fun x => f (true :: x))

def walsh : Word → Word → Int
  | [], _ => 1
  | _ :: _, [] => 1
  | b :: u, c :: x => if b && c then -walsh u x else walsh u x

private theorem cube_add (m : Nat) (f g : Word → Int) :
    cube m (fun x => f x + g x) = cube m f + cube m g := by
  induction m generalizing f g with
  | zero => rfl
  | succ m ih =>
    simp only [cube]
    rw [ih (fun x => f (false :: x)) (fun x => g (false :: x)),
        ih (fun x => f (true :: x)) (fun x => g (true :: x))]
    omega

private theorem cube_scale (m : Nat) (c : Int) (f : Word → Int) :
    cube m (fun x => c * f x) = c * cube m f := by
  induction m generalizing f with
  | zero => rfl
  | succ m ih =>
    simp only [cube, Int.mul_add]
    rw [ih (fun x => f (false :: x)), ih (fun x => f (true :: x))]

private theorem cube_neg (m : Nat) (f : Word → Int) :
    cube m (fun x => -f x) = -cube m f := by
  simpa [Int.neg_mul] using cube_scale m (-1) f

theorem walsh_diag (u : Word) :
    cube u.length (fun x => walsh u x * walsh u x) = (2 : Int)^u.length := by
  induction u with
  | nil => rfl
  | cons b u ih =>
    cases b <;> simp [cube, walsh, Int.neg_mul, Int.mul_neg, ih, Int.pow_succ] <;> omega

theorem walsh_off (u v : Word) (len : u.length = v.length) (diff : u ≠ v) :
    cube u.length (fun x => walsh u x * walsh v x) = 0 := by
  induction u generalizing v with
  | nil =>
    cases v <;> simp_all
  | cons b u ih =>
    cases v with
    | nil => simp at len
    | cons c v =>
      simp at len
      cases b <;> cases c
      · simp at diff
        simp [cube, walsh, ih v len diff]
      · simp [cube, walsh, Int.mul_neg, cube_neg]
        omega
      · simp [cube, walsh, Int.neg_mul, cube_neg]
        omega
      · simp at diff
        simp [cube, walsh, Int.neg_mul, Int.mul_neg, ih v len diff]

structure Pair where
  address : Word
  left : Int
  right : Int

def Valid (m : Nat) : List Pair → Prop
  | [] => True
  | t :: ts => t.address.length = m ∧
      (∀ s ∈ ts, t.address ≠ s.address) ∧ Valid m ts

def response : List Pair → Word → Int
  | [], _ => 0
  | t :: ts, x => (t.left - t.right) * walsh t.address x + response ts x

def cost : List Pair → Int
  | [] => 0
  | t :: ts => (t.left - t.right) * (t.left - t.right) + cost ts

private theorem cube_zero (m : Nat) : cube m (fun _ => 0) = 0 := by
  induction m <;> simp_all [cube]

private theorem cross_zero (u : Word) (ts : List Pair)
    (valid : Valid u.length ts) (fresh : ∀ s ∈ ts, u ≠ s.address) :
    cube u.length (fun x => walsh u x * response ts x) = 0 := by
  induction ts with
  | nil => simp [response, cube_zero]
  | cons t ts ih =>
    obtain ⟨len, _, rest⟩ := valid
    have off := walsh_off u t.address len.symm (fresh t (by simp))
    have tail := ih rest (fun s hs => fresh s (by simp [hs]))
    simp only [response, Int.mul_add, Int.mul_left_comm (walsh u _) (t.left - t.right)]
    rw [cube_add _ (fun x => (t.left - t.right) * (walsh u x * walsh t.address x))
          (fun x => walsh u x * response ts x),
        cube_scale _ _ (fun x => walsh u x * walsh t.address x), off, tail]
    simp

private theorem expand (a b c : Int) :
    (a*b + c) * (a*b + c) = (a*a)*(b*b) + (2*a)*(b*c) + c*c := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm c (a*b),
      Int.mul_assoc a b c, Int.mul_assoc a b (a*b), Int.mul_left_comm b a b,
      Int.mul_assoc a a, Int.mul_assoc 2 a]
  omega

private theorem response_energy (m : Nat) (ts : List Pair) (valid : Valid m ts) :
    cube m (fun x => response ts x * response ts x) = (2 : Int)^m * cost ts := by
  induction ts with
  | nil => simp [response, cost, cube_zero]
  | cons t ts ih =>
    obtain ⟨len, fresh, rest⟩ := valid
    subst m
    simp only [response, expand]
    rw [cube_add, cube_add, cube_scale, cube_scale, walsh_diag,
        cross_zero t.address ts rest fresh, ih rest, cost, Int.mul_add]
    rw [Int.mul_comm ((t.left-t.right)*(t.left-t.right)) _]
    simp

/-- Prepend the shared fair bit so even the zero address is balanced. -/
def readout (ts : List Pair) : Word → Int
  | [] => 0
  | b :: x => if b then -response ts x else response ts x

theorem mean_zero (m : Nat) (ts : List Pair) :
    cube (m+1) (readout ts) = 0 := by
  simp [cube, readout, cube_neg]
  omega

theorem layer_energy (m : Nat) (ts : List Pair) (valid : Valid m ts) :
    cube (m+1) (fun x => readout ts x * readout ts x) =
      (2 : Int)^(m+1) * cost ts := by
  simp only [cube, readout, Bool.false_eq_true, ↓reduceIte, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, response_energy m ts valid, Int.pow_succ]
  rw [Int.mul_comm ((2 : Int)^m) 2, Int.mul_assoc]
  omega

theorem opposite_cost (a b : Int) :
    (a-b)*(a-b) = a*a + b*b - 2*(a*b) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  omega

/-- Summing the two equally likely orientations before dividing by two. -/
theorem opposite_pair (a b : Int) :
    (a + -b) * (a + -b) + (-a + b) * (-a + b) = 2*((a-b)*(a-b)) := by
  rw [show -a + b = -(a-b) by omega, show a + -b = a-b by omega,
      Int.neg_mul, Int.mul_neg]
  omega

#print axioms walsh_diag
#print axioms walsh_off
#print axioms mean_zero
#print axioms layer_energy
#print axioms opposite_cost
#print axioms opposite_pair

end PrimeSieve.PhaseMemory
