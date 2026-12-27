import Init

/-!
Strict harmonic descent, exact joint aliases, and finite multiplicities.
The height label t encodes the linear frequency proportional to 1/t.
The estimates for the true square-root phases are separate.
-/

namespace PrimeSieve.ResonanceChain

/-- Starting at n, each edge reads the first coordinate of the later
frequency vector at some harmonic order at least two. -/
def Edges (q : Nat → Nat) (n d : Nat) : Prop :=
  ∀ j, j < d → ∃ k, 2 ≤ k ∧ q (n+j) = k * q (n+j+1)

theorem chain_bound {q : Nat → Nat} {n d : Nat} (h : Edges q n d) :
    2^d * q (n+d) ≤ q n := by
  induction d with
  | zero => simp
  | succ d ih =>
    have prev : Edges q n d := fun j hj => h j (Nat.lt.step hj)
    obtain ⟨k, hk, eq⟩ := h d (Nat.lt_succ_self d)
    have one : 2 * q (n+d+1) ≤ q (n+d) := by
      conv => rhs; rw [eq]
      exact Nat.mul_le_mul_right _ hk
    rw [Nat.pow_succ, Nat.mul_assoc, Nat.add_succ]
    exact Nat.le_trans (Nat.mul_le_mul_left _ one) (ih prev)

theorem length_bound {q : Nat → Nat} {n d : Nat}
    (h : Edges q n d) (pos : 0 < q (n+d)) : 2^d ≤ q n := by
  have step := Nat.mul_le_mul_left (2^d) (show 1 ≤ q (n+d) from pos)
  rw [Nat.mul_one] at step
  exact Nat.le_trans step (chain_bound h)

private theorem exp_bound (n : Nat) : n < 2^n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Nat.pow_succ]
    omega

theorem no_infinite_descent (q : Nat → Nat) (pos : ∀ i, 0 < q i) :
    ¬(∀ j, ∃ k, 2 ≤ k ∧ q j = k * q (j+1)) := by
  intro h
  have edges : Edges q 0 (q 0) := by
    intro j _
    simpa using h j
  exact Nat.not_lt_of_ge (length_bound edges (pos _)) (exp_bound _)

/-- A harmonic partner also matches linear height precisely when its
frequency-label product agrees with the source product. -/
theorem product_invariant {qi qj k ti tj : Nat}
    (eq : qi = k*qj) (pos : 0 < qj) :
    qi * ti = qj * tj ↔ k * ti = tj := by
  rw [eq, Nat.mul_comm k qj, Nat.mul_assoc]
  exact ⟨Nat.mul_left_cancel pos, fun h => by rw [h]⟩

/-- A common winding factor Q and a signed second frequency M can
both be carried along the same chain. -/
def wind (p D Q a : Nat) : Nat := p^(D-a)*Q
def second (p D : Nat) (M : Int) (a : Nat) : Int := (p^(D-a) : Nat) * M
def label (p b a : Nat) : Nat := p^a*b

/-- From level a to c, multiply the harmonic order by p^(c-a).
This applies, in particular, to the powers of an odd sieve prime. -/
theorem power_alias {a c D : Nat} (ac : a ≤ c) (cd : c ≤ D)
    (p b Q l : Nat) (M : Int) :
    (l*p^(c-a))*wind p D Q c = l*wind p D Q a ∧
    (↑(l*p^(c-a)) : Int)*second p D M c = (l : Int)*second p D M a ∧
    (l*p^(c-a))*label p b a = l*label p b c := by
  have back : p^(c-a)*p^(D-c) = p^(D-a) := by
    rw [← Nat.pow_add, show c-a+(D-c) = D-a by omega]
  have fwd : p^(c-a)*p^a = p^c := by
    rw [← Nat.pow_add, Nat.sub_add_cancel ac]
  refine ⟨?_, ?_, ?_⟩
  · unfold wind
    rw [Nat.mul_assoc, ← Nat.mul_assoc (p^(c-a)), back]
  · unfold second
    rw [Int.ofNat_mul, Int.mul_assoc, ← Int.mul_assoc (↑(p^(c-a)) : Int),
        ← Int.ofNat_mul, back]
  · unfold label
    rw [Nat.mul_assoc, ← Nat.mul_assoc (p^(c-a)), fwd]

theorem power_edges (p D Q : Nat) (hp : 2 ≤ p) : Edges (wind p D Q) 0 D := by
  intro j hj
  refine ⟨p, hp, ?_⟩
  have hit := (power_alias (Nat.le_succ j) hj p 1 Q 1 0).1
  simpa [show j+1-j = 1 by omega] using hit.symm

theorem doubling_sharp (D Q : Nat) : 2^D * wind 2 D Q D = wind 2 D Q 0 := by
  simp [wind]

section Multiplicity

variable {α : Type} [DecidableEq α]

/-- xs lists the observed labels with repetitions, e.g. (q,m). -/
def mult (xs : List α) (v : α) : Nat :=
  match xs with
  | [] => 0
  | x :: rest => (if x = v then 1 else 0) + mult rest v

def total (xs : List α) (f : α → Nat) : Nat :=
  match xs with
  | [] => 0
  | x :: rest => f x + total rest f

/-- Choose the last occurrence of every observed label. -/
def support : List α → List α
  | [] => []
  | x :: xs => if x ∈ xs then support xs else x :: support xs

theorem support_once (xs : List α) (v : α) :
    mult (support xs) v = if v ∈ xs then 1 else 0 := by
  induction xs with
  | nil => simp [support, mult]
  | cons x xs ih =>
    by_cases hx : x ∈ xs
    · by_cases he : v = x
      · subst v
        simp [support, hx, ih]
      · simp [support, hx, ih, he]
    · by_cases he : v = x
      · subst v
        simp [support, hx, mult, ih]
      · simp [support, hx, mult, ih, he, Ne.symm he]

private theorem split (x : α) (xs vs : List α) (f : α → Nat) :
    total vs (fun v => mult (x::xs) v * f v) =
      mult vs x * f x + total vs (fun v => mult xs v * f v) := by
  induction vs with
  | nil => simp [total, mult]
  | cons v vs ih =>
    simp only [total]
    rw [ih]
    simp only [mult, Nat.add_mul]
    by_cases he : v = x
    · subst v
      simp only [if_pos rfl, Nat.one_mul]
      omega
    · simp only [if_neg he, if_neg (Ne.symm he), Nat.zero_mul]
      omega

private theorem weighted (xs vs : List α) (f : α → Nat)
    (once : ∀ v ∈ xs, mult vs v = 1) :
    total vs (fun v => mult xs v * f v) = total xs f := by
  induction xs with
  | nil =>
    induction vs with
    | nil => rfl
    | cons v vs ih =>
      simp only [total, mult, Nat.zero_mul, Nat.zero_add]
      simpa only [total, mult, Nat.zero_mul] using ih (by simp)
  | cons x xs ih =>
    rw [split, once x (by simp), Nat.one_mul,
        ih (fun v hv => once v (by simp [hv]))]
    rfl

/-- Sum of squared label multiplicities equals the number of ordered
pairs with equal labels, counted by the multiplicity at each row. -/
theorem collision_identity (xs : List α) :
    total (support xs) (fun v => mult xs v * mult xs v) =
      total xs (fun v => mult xs v) := by
  exact weighted xs (support xs) (mult xs)
    (fun v hv => by rw [support_once, if_pos hv])

end Multiplicity

#print axioms chain_bound
#print axioms length_bound
#print axioms no_infinite_descent
#print axioms product_invariant
#print axioms power_alias
#print axioms power_edges
#print axioms doubling_sharp
#print axioms support_once
#print axioms collision_identity

end PrimeSieve.ResonanceChain
