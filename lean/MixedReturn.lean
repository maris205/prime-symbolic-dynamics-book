import Init

/-!
Algebra of the two-channel return (z₁,z₂) ↦ (z₂,T z₁).
The first section allows any map preserving the given pairing.
For the quarter-turn example the normalized endpoint w = S f and its
derivative use integer real and imaginary parts. The inner product
is linear in the first variable. Matrix entries below are integers
for proving polynomial identities without division or square roots.
The analytic domain and the spectral estimates are in the book.
-/

namespace PrimeSieve.MixedReturn

section General

variable {E F : Type}

def twist (T : E → E) (z : E × E) : E × E := (z.2, T z.1)

theorem twist_twice (T : E → E) (z : E × E) :
    twist T (twist T z) = (T z.1, T z.2) := rfl

def blocks (A B : E → E) (z : E × E) : E × E := (A z.1, B z.2)

/-- For diagonal scalar maps the hypothesis is automatic by linearity of T. -/
theorem twist_commutes_iff (T A B : E → E) (h : ∀ x, T (A x) = A (T x)) :
    (∀ z, twist T (blocks A B z) = blocks A B (twist T z)) ↔ A = B := by
  constructor
  · intro eq
    funext x
    exact congrArg Prod.fst (eq (x, x)).symm
  · intro eq z
    subst B
    exact congrArg (fun y => (A z.2, y)) (h z.1)

def coupling [Add F] (ip : E → E → F) (z w : E × E) : F :=
  ip z.1 w.1 + ip z.2 w.2

/-- Both the value and the derivative use the same twist. -/
theorem twist_green [Add F] [Sub F] (ip : E → E → F) (T : E → E)
    (comm : ∀ a b : F, a + b = b + a) (iso : ∀ x y, ip (T x) (T y) = ip x y)
    (z dz w dw : E × E) :
    coupling ip (twist T z) (twist T dw) - coupling ip (twist T dz) (twist T w) =
    coupling ip z dw - coupling ip dz w := by
  have same (x y : E × E) : coupling ip (twist T x) (twist T y) = coupling ip x y :=
    (congrArg (fun a => ip x.2 y.2 + a) (iso x.1 y.1)).trans (comm _ _)
  rw [same, same]

/-- Here E is the space of Cauchy data on a single channel and A,B are
the two transfers. Eliminate the data y at the internal interface. -/
theorem two_segments (A B T : E → E) (x : E) :
    (∃ y, blocks A B (x, y) = twist T (x, y)) ↔ B (A x) = T x := by
  constructor
  · rintro ⟨y, h⟩
    obtain ⟨hx, hy⟩ := Prod.mk.inj h
    exact (congrArg B hx).trans hy
  · intro h
    exact ⟨A x, congrArg (fun y => (A x, y)) h⟩

end General

abbrev Z := Int × Int
abbrev Channels := Z × Z

def quarter (z : Z) : Z := (-z.2, z.1)
def times (a : Int) (z : Z) : Z := (a*z.1, a*z.2)
def minus (z w : Z) : Z := (z.1-w.1, z.2-w.2)

def U (v : Channels) : Channels := (v.2, quarter v.1)
def invU (v : Channels) : Channels := ((v.2.2, -v.2.1), v.1)
def diag (a b : Int) (v : Channels) : Channels := (times a v.1, times b v.2)

theorem inverse (v : Channels) : invU (U v) = v ∧ U (invU v) = v := by
  simp [U, invU, quarter]

theorem twice (v : Channels) : U (U v) = (quarter v.1, quarter v.2) := rfl

theorem fourth (v : Channels) :
    U (U (U (U v))) = diag (-1) (-1) v := by
  simp [U, quarter, diag, times, Int.neg_mul]

theorem commutes_iff (a b : Int) :
    (∀ v, U (diag a b v) = diag a b (U v)) ↔ a = b := by
  constructor
  · intro h
    have he := congrArg (fun z : Channels => z.1.1) (h ((0, 0), (1, 0)))
    simpa [U, diag, times] using he.symm
  · intro h v
    subst b
    simp [U, quarter, diag, times, Int.mul_neg]

/-- Hermitian product on the endpoint channels. -/
def inner (v w : Channels) : Z :=
  (v.1.1*w.1.1 + v.1.2*w.1.2 + v.2.1*w.2.1 + v.2.2*w.2.2,
   v.1.2*w.1.1 - v.1.1*w.1.2 + v.2.2*w.2.1 - v.2.1*w.2.2)

theorem preserves_inner (v w : Channels) : inner (U v) (U w) = inner v w := by
  apply Prod.ext <;>
    simp only [inner, U, quarter, Int.neg_mul, Int.mul_neg, Int.neg_neg] <;> omega

def green (v dv w dw : Channels) : Z := minus (inner v dw) (inner dv w)

/-- Green boundary form at the right endpoint minus its left value. -/
theorem green_cancel (v dv w dw : Channels) :
    minus (green (U v) (U dv) (U w) (U dw)) (green v dv w dw) = (0, 0) := by
  rw [green, preserves_inner, preserves_inner, ← green]
  simp [minus]

structure Mat where
  a : Int
  b : Int
  c : Int
  d : Int

def mul (M N : Mat) : Mat :=
  ⟨M.a*N.a + M.b*N.c, M.a*N.b + M.b*N.d,
   M.c*N.a + M.d*N.c, M.c*N.b + M.d*N.d⟩

def det (M : Mat) : Int := M.a*M.d - M.b*M.c
def trace (M : Mat) : Int := M.a + M.d

theorem det_mul (M N : Mat) : det (mul M N) = det M * det N := by
  simp only [det, mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

/-- t stands for the squared wavenumber, u for sin(k)/k. -/
def segment (a u t : Int) : Mat := ⟨a, u, -(t*u), a⟩

theorem det_segment (a u t : Int) :
    det (segment a u t) = a*a + t*(u*u) := by
  simp only [det, segment, Int.mul_neg, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

theorem trace_two (a u t b v r : Int) :
    trace (mul (segment b v r) (segment a u t)) =
    2*(a*b) - (t+r)*(u*v) := by
  rw [show (2 : Int) = 1+1 from rfl, Int.add_mul, Int.one_mul, Int.add_mul]
  simp only [trace, segment, mul, Int.neg_mul, Int.mul_neg,
             Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

/-- The deviation from the cosine addition law is quadratic in p-q. -/
theorem trace_correction (a u p b v q : Int) :
    trace (mul (segment b v (q*q)) (segment a u (p*p))) =
    2*(a*b-(p*u)*(q*v)) - (p-q)*(p-q)*(u*v) := by
  rw [trace_two, show (2 : Int) = 1+1 from rfl]
  simp only [Int.mul_sub, Int.sub_mul, Int.add_mul, Int.one_mul]
  simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

def product (z w : Z) : Z :=
  (z.1*w.1 - z.2*w.2, z.1*w.2 + z.2*w.1)

/-- The two diagonal entries of M-iI have imaginary part -1. -/
def atQuarter (M : Mat) : Z :=
  minus (product (M.a, -1) (M.d, -1)) (product (M.b, 0) (M.c, 0))

theorem quarter_test (M N : Mat) (hM : det M = 1) (hN : det N = 1) :
    atQuarter (mul M N) = (0, 0) ↔ trace (mul M N) = 0 := by
  have form (T : Mat) : atQuarter T = (det T-1, -trace T) := by
    apply Prod.ext <;> simp [atQuarter, minus, product, det, trace] <;> omega
  rw [form, det_mul, hM, hN]
  simp

/-- Real Cauchy data. An i-eigenvector has real part x and imaginary part y. -/
def act (M : Mat) (x : Int × Int) : Int × Int :=
  (M.a*x.1 + M.b*x.2, M.c*x.1 + M.d*x.2)

private theorem square_act (M : Mat) (x : Int × Int) :
    act M (act M x) = minus (times (trace M) (act M x)) (times (det M) x) := by
  apply Prod.ext <;>
    simp only [act, minus, trace, times, det, Int.mul_add, Int.add_mul, Int.sub_mul] <;>
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] <;> omega

/-- Every nonzero solution has y ≠ 0 since M y = x. When tr M = 0
one may take y = (1,0), x = M y. Both parts are exact integer data. -/
theorem quarter_solution (M : Mat) (h : det M = 1) :
    (∃ x y, y ≠ (0, 0) ∧ act M x = times (-1) y ∧ act M y = x) ↔ trace M = 0 := by
  constructor
  · rintro ⟨x, y, hy, hx, he⟩
    have sq := square_act M x
    rw [hx, h] at sq
    have neg (v : Int × Int) : act M (times (-1) v) = times (-1) (act M v) := by
      simp [act, times, Int.neg_mul, Int.mul_neg, Int.neg_add]
    rw [neg, he] at sq
    by_cases ht : trace M = 0
    · exact ht
    · have zeros : trace M * y.1 = 0 ∧ trace M * y.2 = 0 := by
        simp only [minus, times, Int.neg_mul, Int.one_mul, Int.mul_neg, Prod.mk.injEq] at sq
        omega
      exact False.elim (hy (Prod.ext ((Int.mul_eq_zero.mp zeros.1).resolve_left ht)
        ((Int.mul_eq_zero.mp zeros.2).resolve_left ht)))
  · intro ht
    refine ⟨act M (1, 0), (1, 0), by decide, ?_, rfl⟩
    rw [square_act, h, ht]
    simp [times, minus]

#print axioms twist_twice
#print axioms twist_commutes_iff
#print axioms twist_green
#print axioms two_segments
#print axioms inverse
#print axioms twice
#print axioms fourth
#print axioms commutes_iff
#print axioms preserves_inner
#print axioms green_cancel
#print axioms det_mul
#print axioms det_segment
#print axioms trace_two
#print axioms trace_correction
#print axioms quarter_test
#print axioms quarter_solution

end PrimeSieve.MixedReturn
