import Init

/-!
Shared sieve holes. Each list position is a possible outcome of equal mass.
All covariance and variance identities are multiplied by the square of
the number of outcomes. No probabilistic or asymptotic assertion is used.
-/
namespace PrimeSieve.SharedHole

variable {α : Type}

def total (f : α → Int) : List α → Int
  | [] => 0
  | x :: xs => f x + total f xs

/-- Each unordered pair of positions is included once, even with ties. -/
def pairs (f g : α → Int) : List α → Int
  | [] => 0
  | x :: xs =>
    total (fun y => (f x - f y) * (g x - g y)) xs + pairs f g xs

private theorem row (f g : α → Int) (x : α) (xs : List α) :
    total (fun y => (f x - f y) * (g x - g y)) xs =
      (xs.length : Int) * (f x * g x) - f x * total g xs -
      total f xs * g x + total (fun y => f y * g y) xs := by
  induction xs with
  | nil => simp [total]
  | cons y ys ih =>
    rw [total, ih]
    simp only [List.length_cons, Int.ofNat_succ, total, Int.add_mul, Int.one_mul,
      Int.mul_add, Int.sub_mul, Int.mul_sub]
    omega

theorem covariance (f g : α → Int) (xs : List α) :
    (xs.length : Int) * total (fun x => f x * g x) xs -
      total f xs * total g xs = pairs f g xs := by
  induction xs with
  | nil => simp [total, pairs]
  | cons x xs ih =>
    rw [pairs, row, ← ih]
    simp only [List.length_cons, Int.ofNat_succ, total, Int.add_mul, Int.one_mul,
      Int.mul_add]
    omega

/-- For the list of class weights A, the right side sums (A_i - A_j)^2. -/
theorem variance (weights : List Int) :
    (weights.length : Int) * total (fun a => a * a) weights -
      total id weights * total id weights = pairs id id weights :=
  covariance id id weights

/-- All possible holes, listed from q-1 down to 0. -/
def holes : Nat → List Nat
  | 0 => []
  | q + 1 => q :: holes q

def hit (r hole : Nat) : Int := if hole = r then 1 else 0

theorem hit_total (r q : Nat) :
    total (hit r) (holes q) = if r < q then 1 else 0 := by
  induction q with
  | zero => simp [holes, total, Nat.not_lt_zero]
  | succ q ih =>
    rw [holes, total, ih, hit]
    split <;> split <;> split <;> omega

theorem exclusive {r s : Nat} (h : r ≠ s) (a : Nat) :
    hit r a * hit s a = 0 := by
  by_cases e : a = r
  · simp [hit, e, h]
  · simp [hit, e]

/-- The scaled covariance is q-1 on the diagonal and -1 off it. -/
theorem hole_covariance {q r s : Nat} (hr : r < q) (hs : s < q) :
    (q : Int) * total (fun a => hit r a * hit s a) (holes q) -
      total (hit r) (holes q) * total (hit s) (holes q) =
      if r = s then (q : Int) - 1 else -1 := by
  rw [hit_total, hit_total, if_pos hr, if_pos hs]
  by_cases h : r = s
  · subst s
    have eq : (fun a => hit r a * hit r a) = hit r := by
      funext a
      unfold hit
      split <;> rfl
    rw [eq, hit_total, if_pos hr]
    simp
  · have z : total (fun a => hit r a * hit s a) (holes q) = 0 := by
      generalize holes q = xs
      induction xs with
      | nil => rfl
      | cons a as ih => rw [total, exclusive h, ih, Int.zero_add]
    rw [z, if_neg h]
    simp

#print axioms covariance
#print axioms variance
#print axioms hit_total
#print axioms exclusive
#print axioms hole_covariance

end PrimeSieve.SharedHole
