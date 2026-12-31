import Init

/-!
An edge matches a first-order wave to order k ≥ 2 of a later wave.
At the next edge the latter is read at order one again. This file
checks only the arithmetic of these edges, not the sizes or signs of
the underlying Fourier coefficients.
-/

namespace PrimeSieve.CrossChain

structure Wave where
  q : Nat
  j : Nat
  period : Nat
  winding_pos : 0 < q
  index_pos : 0 < j
  period_pos : 0 < period

/-- The ratios of windings and spatial frequencies must agree. -/
structure Match (a b : Wave) (k : Nat) : Prop where
  order : 2 ≤ k
  angle : a.q = k * b.q
  band : a.j * b.period = k * b.j * a.period

/-- A path records both the number of matches and their product. -/
inductive Path : Wave → Wave → Nat → Nat → Prop
  | nil (a : Wave) : Path a a 0 1
  | step {a b c : Wave} {n K k : Nat} :
      Path a b n K → Match b c k → Path a c (n+1) (K*k)

variable {a b c : Wave} {n K k : Nat}

/-- All positive integer multiples retain both frequency equalities. -/
theorem harmonic_match (e : Match a b k) (m : Nat) :
    m*a.q = (m*k)*b.q ∧ m*a.j*b.period = (m*k)*b.j*a.period := by
  constructor
  · rw [e.angle, Nat.mul_assoc]
  · rw [Nat.mul_assoc, e.band]
    ac_rfl

/-- The intermediate denominator cancels, with no coprimality assumption. -/
theorem compose_band (h : a.j * b.period = K * b.j * a.period)
    (e : Match b c k) :
    a.j * c.period = (K*k) * c.j * a.period := by
  apply Nat.eq_of_mul_eq_mul_right b.period_pos
  calc
    _ = (a.j * b.period) * c.period := by ac_rfl
    _ = K * (b.j * c.period) * a.period := by rw [h]; ac_rfl
    _ = _ := by rw [e.band]; ac_rfl

theorem path_product (p : Path a b n K) :
    a.q = K * b.q ∧ a.j * b.period = K * b.j * a.period ∧ 2^n ≤ K := by
  induction p with
  | nil => simp
  | step _ e ih =>
    obtain ⟨hq, hj, hk⟩ := ih
    refine ⟨?_, compose_band hj e, ?_⟩
    · rw [hq, e.angle, Nat.mul_assoc]
    · rw [Nat.pow_succ]
      exact Nat.mul_le_mul hk e.order

/-- The ratio of winding to spatial frequency is constant along the path. -/
theorem ratio_invariant (p : Path a b n K) :
    a.q * a.period * b.j = b.q * b.period * a.j := by
  obtain ⟨hq, hj, _⟩ := path_product p
  calc
    _ = b.q * (K * b.j * a.period) := by rw [hq]; ac_rfl
    _ = _ := by rw [← hj]; ac_rfl

/-- A reduced initial denominator must survive in the terminal period. -/
theorem denominator_survives (p : Path a b n K) {u D : Nat}
    (h : a.j * D = u * a.period) (hc : Nat.gcd D u = 1) :
    D ∣ b.period := by
  have he : u * b.period = K * b.j * D := by
    apply Nat.eq_of_mul_eq_mul_right a.period_pos
    calc
      _ = (u * a.period) * b.period := by ac_rfl
      _ = (a.j * b.period) * D := by rw [← h]; ac_rfl
      _ = _ := by rw [(path_product p).2.1]; ac_rfl
  have hd : D ∣ u * b.period := by rw [he]; exact Nat.dvd_mul_left _ _
  have hg := Nat.dvd_gcd (Nat.dvd_mul_right D b.period) hd
  rw [Nat.gcd_mul_right, hc, Nat.one_mul] at hg
  exact hg

theorem strict_descent (p : Path a b n K) (hn : 0 < n) :
    b.q < a.q ∧ b.j * a.period < a.j * b.period := by
  obtain ⟨hq, hj, hk⟩ := path_product p
  have h2 : 2 ≤ 2^n := Nat.pow_le_pow_right (by decide : 0 < 2) hn
  have hK : 1 < K := by omega
  rw [hq, hj, Nat.mul_assoc K b.j a.period]
  constructor
  · simpa using Nat.mul_lt_mul_of_pos_right hK b.winding_pos
  · simpa using Nat.mul_lt_mul_of_pos_right hK (Nat.mul_pos b.index_pos a.period_pos)

theorem no_cycle (p : Path a a n K) : n = 0 := by
  rcases Nat.eq_zero_or_pos n with h | h
  · exact h
  · exact (Nat.lt_irrefl a.q (strict_descent p h).1).elim

theorem path_length (p : Path a b n K) : n ≤ Nat.log2 a.q := by
  obtain ⟨hq, _, hk⟩ := path_product p
  apply (Nat.le_log2 (Nat.ne_of_gt a.winding_pos)).mpr
  have hp := Nat.mul_le_mul_left K (show 1 ≤ b.q from b.winding_pos)
  rw [Nat.mul_one] at hp
  exact Nat.le_trans hk (hq.symm ▸ hp)

/-- Magnitudes on a common natural-number scale. -/
def mass : List Nat → Nat
  | [] => 0
  | x :: xs => x + mass xs

def energy : List Nat → Nat
  | [] => 0
  | x :: xs => x*x + energy xs

private theorem double_product (x y : Nat) : 2*x*y ≤ x*x + y*y := by
  have aux : ∀ a b : Nat, a ≤ b → 2*a*b ≤ a*a + b*b := by
    intro a b h
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [Nat.mul_add, Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.mul_comm d a,
        Nat.mul_assoc, Nat.mul_assoc 2 a d]
    have hd := Nat.zero_le (d*d)
    omega
  rcases Nat.le_total x y with h | h
  · exact aux x y h
  · rw [Nat.add_comm, Nat.mul_assoc, Nat.mul_comm x y, ← Nat.mul_assoc]
    exact aux y x h

private theorem summed_products (xs : List Nat) (s m : Nat) :
    2*s*m*mass xs ≤ xs.length*(s*s) + m*m*energy xs := by
  induction xs with
  | nil => simp [mass, energy]
  | cons x xs ih =>
    have h := double_product s (m*x)
    rw [← Nat.mul_assoc, show m*x*(m*x) = m*m*(x*x) by ac_rfl] at h
    rw [mass, energy, List.length_cons, Nat.mul_add, Nat.mul_add (m*m),
        Nat.succ_mul xs.length]
    omega

/-- Finite Cauchy inequality for the list of possible matching magnitudes. -/
theorem mass_squared (xs : List Nat) :
    mass xs * mass xs ≤ xs.length * energy xs := by
  rcases Nat.eq_zero_or_pos xs.length with h | h
  · cases xs with
    | nil => simp [mass]
    | cons => simp at h
  · have hh := summed_products xs (mass xs) xs.length
    rw [show 2*mass xs*xs.length*mass xs = 2*(xs.length*(mass xs*mass xs)) by ac_rfl,
        Nat.mul_assoc xs.length xs.length] at hh
    apply Nat.le_of_mul_le_mul_left _ h
    omega

/-- If partners cover a required magnitude, their number times their
combined square budget must cover its square. -/
theorem partner_budget (xs : List Nat) {target B : Nat}
    (hc : target ≤ mass xs) (hb : energy xs ≤ B) :
    target*target ≤ xs.length * B :=
  Nat.le_trans (Nat.mul_le_mul hc hc)
    (Nat.le_trans (mass_squared xs) (Nat.mul_le_mul_left _ hb))

#print axioms harmonic_match
#print axioms compose_band
#print axioms path_product
#print axioms ratio_invariant
#print axioms denominator_survives
#print axioms strict_descent
#print axioms no_cycle
#print axioms path_length
#print axioms mass_squared
#print axioms partner_budget

end PrimeSieve.CrossChain
