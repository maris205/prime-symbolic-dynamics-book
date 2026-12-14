import Init

/-!
The deterministic step in §12.24. Windows are indexed from their common
left endpoint. Each track keeps its own entrance phase. A phase is sampled
before the bit at that site, with false for +1 and true for -1.
-/
namespace PrimeSieve.PhaseWindow

abbrev Mask := Nat → Bool

def Agree (b c : Mask) (H : Nat) : Prop := ∀ i, i < H → b i = c i

def phase (b : Mask) (s : Bool) : Nat → Bool
  | 0 => s
  | i+1 => (phase b s i).xor (b i)

def sign (s : Bool) : Int := if s then -1 else 1

def R (s t : Bool) : Int := sign t * sign s

theorem ratio_unit (s t : Bool) : R s t * R s t = 1 := by
  cases s <;> cases t <;> rfl

private theorem xor_assoc (a b c : Bool) :
    (a.xor b).xor c = a.xor (b.xor c) := by
  cases a <;> cases b <;> cases c <;> rfl

/-- The terminal phase is included, even though the bit at H is unrestricted. -/
theorem phase_transport {b c : Mask} {H : Nat} (h : Agree b c H)
    (s t : Bool) (i : Nat) (hi : i ≤ H) :
    phase c t i = (s.xor t).xor (phase b s i) := by
  induction i with
  | zero => cases s <;> cases t <;> rfl
  | succ i ih =>
    rw [phase, phase, ih (Nat.le_of_succ_le hi), h i hi, xor_assoc]

theorem ratio_constant {b c : Mask} {H : Nat} (h : Agree b c H)
    (s t : Bool) (i : Nat) (hi : i ≤ H) :
    R (phase b s i) (phase c t i) = R s t := by
  rw [phase_transport h s t i hi]
  cases phase b s i <;> cases s <;> cases t <;> rfl

def signed {A : Type} [Neg A] (s : Bool) (x : A) : A :=
  if s then -x else x

/-- All dependence on the shared mask can be absorbed into the weights. -/
def weighted {A : Type} [OfNat A 0] [Add A] [Neg A]
    (b : Mask) (s : Bool) (w : Nat → A) : Nat → A
  | 0 => 0
  | i+1 => weighted b s w i + signed (phase b s i) (w i)

/-- The abstract identity also applies to real weights. It needs only the
    displayed negation laws, with neither multiplication nor division. -/
theorem weighted_transport {A : Type} [OfNat A 0] [Add A] [Neg A]
    (zero : -(0 : A) = 0) (twice : ∀ x : A, - -x = x)
    (add : ∀ x y : A, -(x+y) = -x + -y)
    {b c : Mask} {H : Nat} (h : Agree b c H)
    (s t : Bool) (w : Nat → A) :
    weighted c t w H = signed (s.xor t) (weighted b s w H) := by
  have comp (u v : Bool) (x : A) :
      signed (u.xor v) x = signed u (signed v x) := by
    cases u <;> cases v
    · rfl
    · rfl
    · rfl
    · exact (twice x).symm
  have dist (u : Bool) (x y : A) :
      signed u (x+y) = signed u x + signed u y := by
    cases u with
    | false => rfl
    | true => exact add x y
  induction H with
  | zero =>
    rw [weighted, weighted]
    cases s.xor t with
    | false => rfl
    | true => exact zero.symm
  | succ i ih =>
    have prefixAgree : Agree b c i :=
      fun j hj => h j (Nat.lt_trans hj (Nat.lt_succ_self i))
    rw [weighted, weighted, ih prefixAgree,
        phase_transport prefixAgree s t i (Nat.le_refl i),
        comp (s.xor t) (phase b s i), dist]

/-- Any even observable, in particular a square, forgets the entrance sign. -/
theorem even_eq {A B : Type} [OfNat A 0] [Add A] [Neg A]
    (zero : -(0 : A) = 0) (twice : ∀ x : A, - -x = x)
    (add : ∀ x y : A, -(x+y) = -x + -y)
    (f : A → B) (even : ∀ x : A, f (-x) = f x)
    {b c : Mask} {H : Nat} (h : Agree b c H)
    (s t : Bool) (w : Nat → A) :
    f (weighted c t w H) = f (weighted b s w H) := by
  rw [weighted_transport zero twice add h s t]
  cases s.xor t with
  | false => rfl
  | true => exact even _

private theorem signed_mul (s t : Bool) (x : Int) :
    signed (s.xor t) x = R s t * x := by
  have plus : x = (1 : Int) * x := (Int.one_mul x).symm
  have minus : -x = (-1 : Int) * x := by rw [Int.neg_mul, Int.one_mul]
  cases s <;> cases t
  · exact plus
  · exact minus
  · exact minus
  · exact plus

theorem weighted_eq {b c : Mask} {H : Nat} (h : Agree b c H)
    (s t : Bool) (w : Nat → Int) :
    weighted c t w H = R s t * weighted b s w H := by
  rw [weighted_transport Int.neg_zero Int.neg_neg (fun _ _ => Int.neg_add) h s t,
      signed_mul]

theorem square_eq {b c : Mask} {H : Nat} (h : Agree b c H)
    (s t : Bool) (w : Nat → Int) :
    weighted c t w H * weighted c t w H =
      weighted b s w H * weighted b s w H := by
  exact even_eq Int.neg_zero Int.neg_neg (fun _ _ => Int.neg_add)
    (fun x => x * x) (fun x => Int.neg_mul_neg x x) h s t w

/-- Twice the fair-sign averaging operator, so no division is needed. -/
def symmSum (f : Int → Int) (x : Int) : Int := f x + f (-x)

theorem symm_even (f : Int → Int) (x : Int) : symmSum f (-x) = symmSum f x := by
  unfold symmSum
  rw [Int.neg_neg, Int.add_comm]

theorem symm_twice (f : Int → Int) (x : Int) :
    symmSum (symmSum f) x = symmSum f x + symmSum f x := by
  change symmSum f x + symmSum f (-x) = _
  rw [symm_even]

#print axioms ratio_unit
#print axioms phase_transport
#print axioms ratio_constant
#print axioms weighted_transport
#print axioms even_eq
#print axioms weighted_eq
#print axioms square_eq
#print axioms symm_even
#print axioms symm_twice

end PrimeSieve.PhaseWindow
