import Init

/-!
Finite arithmetic for a return rule with a position-dependent angular shift.
A source at angular index a is used at a+k*b modulo d in block b. Block
indices are integers, so the same calculation applies to local coordinates
within a consecutive group. All weighted comparisons use integer units.
-/

namespace PrimeSieve.ShearedIntersections

/-- The alternating area form is preserved on the integer lift. -/
theorem lifted_area (k b a c z : Int) :
    b * (z + k*c) - c * (a + k*b) = b*z - c*a := by
  rw [Int.mul_add, Int.mul_add, Int.mul_left_comm b k,
      Int.mul_left_comm c k, Int.mul_comm b c]
  omega

abbrev Cell (d : Int) := {a : Int // 0 ≤ a ∧ a < d}

section
variable {d : Int} (hd : 0 < d)

def shift (a : Cell d) (t : Int) : Cell d :=
  ⟨(a.val + t) % d, Int.emod_nonneg _ (by omega), Int.emod_lt_of_pos _ hd⟩

theorem shift_add (a : Cell d) (t u : Int) :
    shift hd (shift hd a t) u = shift hd a (t+u) := by
  apply Subtype.eq
  change ((a.val+t) % d + u) % d = (a.val + (t+u)) % d
  rw [Int.emod_add_emod, Int.add_assoc]

theorem shift_zero (a : Cell d) : shift hd a 0 = a := by
  apply Subtype.eq
  change (a.val+0) % d = a.val
  rw [Int.add_zero, Int.emod_eq_of_lt a.property.1 a.property.2]

theorem shift_fixed (a : Cell d) (t : Int) :
    shift hd a t = a ↔ t % d = 0 := by
  constructor
  · intro h
    have h' : (a.val+t) % d = a.val := congrArg Subtype.val h
    have e := Int.emod_add_emod (a.val+t) d (-a.val)
    rw [h', show a.val + -a.val = 0 by omega, Int.zero_emod,
        show a.val + t + -a.val = t by omega] at e
    exact e.symm
  · intro h
    apply Subtype.eq
    change (a.val+t) % d = a.val
    rw [← Int.add_emod_emod, h, Int.add_zero,
        Int.emod_eq_of_lt a.property.1 a.property.2]

def shear (k : Int) (p : Int × Cell d) : Int × Cell d :=
  (p.1, shift hd p.2 (k*p.1))

theorem shear_add (k l : Int) (p : Int × Cell d) :
    shear hd l (shear hd k p) = shear hd (k+l) p := by
  simp only [shear, shift_add, Int.add_mul]

theorem shear_inverse (k : Int) (p : Int × Cell d) :
    shear hd (-k) (shear hd k p) = p ∧ shear hd k (shear hd (-k) p) = p := by
  rw [shear_add, shear_add, show k + -k = 0 by omega, show -k + k = 0 by omega]
  cases p
  simp only [shear, Int.zero_mul, shift_zero, and_self]

/-- Read off the fresh-sign index associated to a physical angular cell. -/
def source (k b : Int) (a : Cell d) := shift hd a (-(k*b))

theorem source_match (k b h : Int) (a : Cell d) :
    source hd k (b+h) (shift hd a (k*h)) = source hd k b a := by
  unfold source
  rw [shift_add, Int.mul_add, show k*h + -(k*b+k*h) = -(k*b) by omega]

theorem source_collision (k b h : Int) (a : Cell d) :
    source hd k (b+h) a = source hd k b a ↔ (k*h) % d = 0 := by
  have step : shift hd (source hd k (b+h) a) (k*h) = source hd k b a := by
    unfold source
    rw [shift_add, Int.mul_add, show -(k*b+k*h) + k*h = -(k*b) by omega]
  rw [← step, eq_comm, shift_fixed]

theorem adjacent_distinct (k b : Int) (a : Cell d) (hk : k % d ≠ 0) :
    source hd k (b+1) a ≠ source hd k b a := by
  rw [Ne, source_collision, Int.mul_one]
  exact hk

end

/-- True represents direction +1; false represents -1. The two arguments
    of direct are the prescribed relative sign and the fresh fair sign. -/
def direct (r x : Bool) := if r then x else !x
def sign (x : Bool) : Int := if x then 1 else -1
def mass (f : Bool → Bool → Int) :=
  f false false + f false true + f true false + f true true

theorem fresh_pair (f : Bool → Bool → Int) (r s : Bool) :
    mass (fun x y => f (direct r x) (direct s y)) = mass f := by
  cases r <;> cases s <;> simp [mass, direct] <;> omega

theorem signed_product (r s x : Bool) :
    sign (direct r x) * sign (direct s x) = sign r * sign s := by
  cases r <;> cases s <;> cases x <;> rfl

def contrast (w02 w03 w12 w13 : Int) := w02 + w13 - w03 - w12

theorem four_row (a b c e : Int) :
    (a-b)*(c-e) = contrast (a*c) (a*e) (b*c) (b*e) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  unfold contrast
  omega

/-- Squared increment for one prescribed pair of directions. -/
def energy (a b c e : Int) (x y : Bool) :=
  let t := sign x * (a-b) + sign y * (c-e)
  t*t

private theorem expand (u v : Int) (x y : Bool) :
    (sign x * u + sign y * v) * (sign x * u + sign y * v) =
      u*u + v*v + 2*((sign x * sign y)*(u*v)) := by
  cases x <;> cases y <;>
    simp only [sign, if_true, Bool.false_eq_true, if_false, Int.neg_mul, Int.one_mul,
      Int.add_mul, Int.mul_add, Int.mul_neg, Int.neg_neg, Int.mul_comm v u] <;> omega

section
variable {d : Int}

/-- The two source indices are in one sharing group. The supplied bits
    x and y are fresh. Equal indices reuse x, leaving y unused. -/
def routedMass (i j : Cell d) (r s : Bool) (f : Bool → Bool → Int) :=
  mass (fun x y => f (direct r x) (direct s (if i.val = j.val then x else y)))

theorem routed_distinct {i j : Cell d} (h : i ≠ j) (r s : Bool)
    (f : Bool → Bool → Int) :
    routedMass i j r s f = mass f := by
  have hn : i.val ≠ j.val := fun he => h (Subtype.eq he)
  simp only [routedMass, hn, if_false]
  exact fresh_pair f r s

variable (hd : 0 < d)

/-- For a fixed physical parent in adjacent blocks the ordinary joint
    law survives a nonzero shift. In particular the next diagonal cost
    has zero correction after conditioning on earlier layers. -/
theorem same_parent_independent (k b : Int) (a : Cell d) (hk : k % d ≠ 0)
    (r s : Bool) (f : Bool → Bool → Int) :
    routedMass (source hd k b a) (source hd k (b+1) a) r s f = mass f :=
  routed_distinct (Ne.symm (adjacent_distinct hd k b a hk)) r s f

/-- Off-axis cells on one shear line use the same source. -/
theorem shifted_product (k b h : Int) (a : Cell d) (r s : Bool) :
    routedMass (source hd k b a) (source hd k (b+h) (shift hd a (k*h))) r s
      (fun x y => sign x * sign y) = 4 * (sign r * sign s) := by
  rw [source_match]
  simp only [routedMass, mass, if_true, signed_product]
  omega

/-- Four times the change in mean square after identifying the sources. -/
theorem shifted_energy (k b h : Int) (a : Cell d) (r s : Bool) (u v w z : Int) :
    routedMass (source hd k b a) (source hd k (b+h) (shift hd a (k*h))) r s
      (energy u v w z) - mass (energy u v w z) =
      8 * ((sign r * sign s) * contrast (u*w) (u*z) (v*w) (v*z)) := by
  rw [source_match, ← four_row]
  simp only [routedMass, mass, energy, if_true, expand, signed_product]
  simp only [sign, Bool.false_eq_true, if_false, if_true, Int.neg_mul,
             Int.one_mul, Int.neg_neg]
  omega

end

/-- The single-count correction has the sign of the concave contrast
    and the area correction the opposite of the convex contrast, each
    multiplied by the relative direction. The analytic evaluations and
    strict signs are hypotheses here, not results of integer arithmetic. -/
theorem gains_iff_opposite (r s : Bool) {point area concave convex : Int}
    (hp : 0 < point) (ha : 0 < area) (hc : 0 < concave) (hv : convex < 0) :
    ((sign r * sign s) * (point * concave) < 0 ∧
     (sign r * sign s) * (area * convex) > 0) ↔ r ≠ s := by
  have h₁ := Int.mul_pos hp hc
  have h₂ := Int.mul_neg_of_pos_of_neg ha hv
  cases r <;> cases s <;>
    simp [sign, Int.neg_mul] <;> omega

#print axioms lifted_area
#print axioms shift_add
#print axioms shift_zero
#print axioms shift_fixed
#print axioms shear_add
#print axioms shear_inverse
#print axioms source_match
#print axioms source_collision
#print axioms adjacent_distinct
#print axioms fresh_pair
#print axioms signed_product
#print axioms four_row
#print axioms routed_distinct
#print axioms same_parent_independent
#print axioms shifted_product
#print axioms shifted_energy
#print axioms gains_iff_opposite

end PrimeSieve.ShearedIntersections
