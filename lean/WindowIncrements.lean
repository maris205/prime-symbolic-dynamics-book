import Init

/-!
Finite window counts, midpoint rounding and complementary exchanges.
Natural-number heights allow integer scaling of any finite rational data.
No ordering assumption on a list is needed. Repetitions count separately.

For the midpoint table the merged frequencies are the odd numerators
(2i+1)/(2m), i ≥ 0. We count these on the common grid t/q. Each row uses
the same m and q but can have its own left endpoint and width.

For an exchange, all masses have a common denominator. A child mean has
twice the weight of the corresponding child contribution to a parent mean.
The last section keeps that factor of two explicit, also for coupled families.
-/

namespace PrimeSieve.WindowIncrements

/-- Closed upper cutoff. -/
def closed : List Nat → Nat → Nat
  | [], _ => 0
  | t :: ts, a => (if t ≤ a then 1 else 0) + closed ts a

/-- The shell (a,b] excludes every copy of a and includes every copy of b. -/
def shell : List Nat → Nat → Nat → Nat
  | [], _, _ => 0
  | t :: ts, a, b => (if a < t ∧ t ≤ b then 1 else 0) + shell ts a b

theorem closed_split (ts : List Nat) {a b : Nat} (h : a ≤ b) :
    closed ts b = closed ts a + shell ts a b := by
  induction ts with
  | nil => rfl
  | cons t ts ih =>
    rw [closed, closed, shell, ih]
    split <;> split <;> split <;> omega

theorem closed_mono (ts : List Nat) {a b : Nat} (h : a ≤ b) :
    closed ts a ≤ closed ts b := by
  rw [closed_split ts h]
  omega

theorem shell_eq_sub (ts : List Nat) {a b : Nat} (h : a ≤ b) :
    shell ts a b = closed ts b - closed ts a := by
  rw [closed_split ts h]
  omega

theorem shell_split (ts : List Nat) {a b c : Nat} (h : a ≤ b) (k : b ≤ c) :
    shell ts a c = shell ts a b + shell ts b c := by
  have ha := closed_split ts h
  have hb := closed_split ts k
  have hc := closed_split ts (Nat.le_trans h k)
  omega

theorem shell_nested (ts : List Nat) {a b c d : Nat}
    (ha : a ≤ b) (hb : b ≤ c) (hc : c ≤ d) :
    shell ts b c ≤ shell ts a d := by
  rw [shell_split ts ha (Nat.le_trans hb hc), shell_split ts hb hc]
  omega

/-- One-unit variation at each endpoint gives a common baseline for the shell. -/
theorem shell_baseline (ts : List Nat) {a b u v : Nat} (h : a ≤ b)
    (ha : u ≤ closed ts a ∧ closed ts a ≤ u + 1)
    (hb : v ≤ closed ts b ∧ closed ts b ≤ v + 1) :
    let c := v - (u+1)
    c ≤ shell ts a b ∧ shell ts a b - c ≤ 2 := by
  rw [shell_eq_sub ts h]
  dsimp only
  omega

/-! Half-up rounding includes a midpoint exactly at the right endpoint. -/

def grid (m q t : Nat) := (2*(m*t)+q)/(2*q)

theorem midpoint_included {m q t i : Nat} (hq : 0 < q) :
    i < grid m q t ↔ (2*i+1)*q ≤ 2*(m*t) := by
  change i+1 ≤ (2*(m*t)+q)/(2*q) ↔ _
  rw [Nat.le_div_iff_mul_le (by omega : 0 < 2*q), Nat.add_mul, Nat.add_mul,
      Nat.mul_left_comm i 2, Nat.mul_assoc 2 i, Nat.one_mul, Nat.one_mul]
  omega

/-- Exactly the consecutive indices [grid a, grid b) fall in (a/q,b/q]. -/
theorem midpoint_shell {m q a b i : Nat} (hq : 0 < q) :
    grid m q a ≤ i ∧ i < grid m q b ↔
    2*(m*a) < (2*i+1)*q ∧ (2*i+1)*q ≤ 2*(m*b) := by
  have ha := midpoint_included (m := m) (t := a) (i := i) hq
  have hb := midpoint_included (m := m) (t := b) (i := i) hq
  omega

theorem grid_rounding (m t : Nat) {q : Nat} (hq : 0 < q) :
    2*(q*grid m q t) ≤ 2*(m*t)+q ∧ 2*(m*t) < 2*(q*grid m q t)+q := by
  have ha := Nat.div_add_mod (2*(m*t)+q) (2*q)
  have hb := Nat.mod_lt (2*(m*t)+q) (by omega : 0 < 2*q)
  rw [Nat.mul_assoc] at ha
  unfold grid
  omega

theorem grid_mono (m : Nat) {q a b : Nat} (hq : 0 < q) (h : a ≤ b) :
    grid m q a ≤ grid m q b := by
  have hu := Nat.mul_le_mul_left m h
  have ha := grid_rounding m a hq
  have hb := grid_rounding m b hq
  by_cases he : grid m q a ≤ grid m q b
  · exact he
  have ht := Nat.mul_le_mul_left q (show grid m q b + 1 ≤ grid m q a by omega)
  rw [Nat.mul_add, Nat.mul_one] at ht
  omega

def gridShell (m q a w : Nat) := grid m q (a+w) - grid m q a

/-- The mean over m midpoint angles differs from w/q by at most 1/m. -/
theorem grid_shell_error (m a w : Nat) {q : Nat} (hq : 0 < q) :
    q*gridShell m q a w ≤ m*w + q ∧ m*w ≤ q*gridShell m q a w + q := by
  have ha := grid_rounding m a hq
  have hb := grid_rounding m (a+w) hq
  have hc := congrArg (fun k => q * k)
    (Nat.sub_add_cancel (grid_mono m hq (Nat.le_add_right a w)))
  change q * (gridShell m q a w + grid m q a) = q * grid m q (a+w) at hc
  rw [Nat.mul_add] at hc
  rw [Nat.mul_add m a w] at hb
  omega

/-- Rows store the left endpoint and the nonnegative width, both in units 1/q. -/
def totalWidth : List (Nat × Nat) → Nat
  | [] => 0
  | r :: rs => r.2 + totalWidth rs

def gridTotal (m q : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | r :: rs => gridShell m q r.1 r.2 + gridTotal m q rs

theorem total_width_bound (m : Nat) {q : Nat} (hq : 0 < q) (rs : List (Nat × Nat)) :
    q * gridTotal m q rs ≤ m * totalWidth rs + rs.length*q ∧
    m * totalWidth rs ≤ q * gridTotal m q rs + rs.length*q := by
  induction rs with
  | nil => simp [totalWidth, gridTotal]
  | cons r rs ih =>
    have h := grid_shell_error m r.1 r.2 hq
    simp only [gridTotal, totalWidth, List.length_cons, Nat.succ_mul, Nat.mul_add]
    omega

/-! A row stores its current mean m and its signed half-difference u.
A sign reversal interchanges the children. For the other row of a
complementary exchange, orient its u in the opposite direction. -/

structure Row where
  m : Int
  u : Int

def Row.valid (B : Int) (r : Row) :=
  (0 ≤ r.m+r.u ∧ r.m+r.u ≤ B) ∧ (0 ≤ r.m-r.u ∧ r.m-r.u ≤ B)

/-- Twice the original scale suffices for any two integer child masses. -/
def fromChildren (l r : Int) : Row := ⟨l+r, l-r⟩

theorem children_scaled {B l r : Int} (hl : 0 ≤ l ∧ l ≤ B) (hr : 0 ≤ r ∧ r ≤ B) :
    let x := fromChildren l r
    x.m+x.u = 2*l ∧ x.m-x.u = 2*r ∧ Row.valid (2*B) x := by
  simp only [fromChildren, Row.valid]
  omega

def V (B m : Int) := m * (B-m)

def slope (B : Int) (r : Row) := B - 2*r.m

def noise (B : Int) (r : Row) := slope B r * r.u

def sq (x : Int) := x*x

theorem row_bounds {B : Int} {r : Row} (h : Row.valid B r) :
    0 ≤ r.m ∧ r.m ≤ B ∧ -r.m ≤ r.u ∧ r.u ≤ r.m ∧
    -B ≤ slope B r ∧ slope B r ≤ B ∧ -B ≤ 2*r.u ∧ 2*r.u ≤ B := by
  unfold Row.valid at h
  unfold slope
  omega

theorem potential_nonneg {B : Int} {r : Row} (h : Row.valid B r) :
    0 ≤ V B r.m := by
  have hr := row_bounds h
  exact Int.mul_nonneg hr.1 (by omega)

theorem potential_step (B : Int) (r : Row) :
    V B (r.m+r.u) = V B r.m - sq r.u + noise B r ∧
    V B (r.m-r.u) = V B r.m - sq r.u - noise B r := by
  simp only [V, sq, noise, slope, Int.mul_sub, Int.add_mul, Int.mul_add,
             Int.sub_mul, Int.mul_assoc, Int.mul_comm r.u B, Int.mul_comm r.u r.m]
  omega

theorem potential_average (B : Int) (r : Row) :
    V B (r.m+r.u) + V B (r.m-r.u) + 2*sq r.u = 2*V B r.m ∧
    V B (r.m+r.u) - V B (r.m-r.u) = 2*noise B r := by
  have h := potential_step B r
  omega

private theorem sq_nn (z : Int) : 0 ≤ sq z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  have hn : 0 ≤ -z := by omega
  have he := Int.mul_nonneg hn hn
  rw [Int.neg_mul_neg] at he
  exact he

private theorem sq_le {x y : Int} (lo : -y ≤ x) (hi : x ≤ y) : sq x ≤ sq y := by
  have h := Int.mul_nonneg (show 0 ≤ y-x by omega) (show 0 ≤ y+x by omega)
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm x y] at h
  unfold sq
  omega

theorem noise_sq {B : Int} {r : Row} (h : Row.valid B r) :
    sq (noise B r) ≤ sq B * sq r.u := by
  have bound := (row_bounds h).2.2.2.2
  have hsq : sq (noise B r) = sq (slope B r) * sq r.u := by
    unfold noise sq
    ac_rfl
  rw [hsq]
  exact Int.mul_le_mul (sq_le bound.1 bound.2.1) (Int.le_refl _) (sq_nn _) (sq_nn _)

/-! A common sign for a finite family of rows. -/

def sum (g : Row → Int) : List Row → Int
  | [] => 0
  | x :: xs => g x + sum g xs

def ok (B : Int) (xs : List Row) := ∀ x, x ∈ xs → Row.valid B x

def J (xs : List Row) := sum Row.m xs
def plus (xs : List Row) := sum (fun x => x.m + x.u) xs
def minus (xs : List Row) := sum (fun x => x.m - x.u) xs
def f (xs : List Row) := sum Row.u xs
def b (B : Int) (xs : List Row) := sum (noise B) xs
def loss (xs : List Row) := sum (fun x => sq x.u) xs
def potential (B : Int) (xs : List Row) := sum (fun x => V B x.m) xs

theorem exchange_steps (xs : List Row) :
    plus xs = J xs + f xs ∧ minus xs = J xs - f xs := by
  unfold plus minus J f
  induction xs with
  | nil => exact ⟨rfl, rfl⟩
  | cons x xs ih =>
    simp only [sum]
    omega

theorem half_difference {B : Int} {xs : List Row} (h : ok B xs) :
    plus xs + minus xs = 2 * J xs ∧ plus xs - minus xs = 2 * f xs ∧
    -J xs ≤ f xs ∧ f xs ≤ J xs := by
  have signs : 0 ≤ plus xs ∧ 0 ≤ minus xs := by
    unfold plus minus
    induction xs with
    | nil => exact ⟨Int.le_refl _, Int.le_refl _⟩
    | cons x xs ih =>
      have hx := h x (by simp)
      have tail := ih (fun y hy => h y (by simp [hy]))
      exact ⟨Int.add_nonneg hx.1.1 tail.1, Int.add_nonneg hx.2.1 tail.2⟩
  have step := exchange_steps xs
  omega

theorem potential_steps (B : Int) (xs : List Row) :
    sum (fun x => V B (x.m+x.u)) xs = potential B xs - loss xs + b B xs ∧
    sum (fun x => V B (x.m-x.u)) xs = potential B xs - loss xs - b B xs := by
  unfold potential loss b
  induction xs with
  | nil => exact ⟨rfl, rfl⟩
  | cons x xs ih =>
    have step := potential_step B x
    simp only [sum]
    omega

private theorem sum_sq_nn (g : Row → Int) (xs : List Row) :
    0 ≤ sum (fun x => sq (g x)) xs := by
  induction xs with
  | nil => exact Int.le_refl _
  | cons x xs ih => exact Int.add_nonneg (sq_nn _) ih

private theorem distance_sq (g : Row → Int) (z : Int) (xs : List Row) :
    sum (fun x => sq (z-g x)) xs =
    (xs.length : Int)*sq z - 2*(z*sum g xs) + sum (fun x => sq (g x)) xs := by
  induction xs with
  | nil => simp [sum]
  | cons x xs ih =>
    have e : sq (z-g x) = sq z - 2*(z*g x) + sq (g x) := by
      unfold sq
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (g x) z]
      omega
    rw [sum, e, ih, List.length_cons, Nat.succ_eq_add_one, Int.natCast_add, Int.add_mul, sum, sum, Int.mul_add z]
    simp only [show ((1:Nat):Int) = 1 by rfl, Int.one_mul]
    omega

theorem cauchy (g : Row → Int) (xs : List Row) :
    sq (sum g xs) ≤ (xs.length : Int)*sum (fun x => sq (g x)) xs := by
  induction xs with
  | nil => exact Int.le_refl _
  | cons x xs ih =>
    have nonneg := sum_sq_nn (fun t => g x - g t) xs
    rw [distance_sq g (g x)] at nonneg
    have e (u v : Int) : sq (u+v) = sq u + 2*(u*v) + sq v := by
      unfold sq
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm v u]
      omega
    rw [sum, e, List.length_cons, Nat.succ_eq_add_one, Int.natCast_add, Int.add_mul, sum, Int.mul_add]
    simp only [show ((1:Nat):Int) = 1 by rfl, Int.one_mul]
    omega

theorem sum_noise_sq {B : Int} {xs : List Row} (h : ok B xs) :
    sum (fun x => sq (noise B x)) xs ≤ sq B * loss xs := by
  unfold loss
  induction xs with
  | nil => simp [sum]
  | cons x xs ih =>
    have hx := noise_sq (h x (by simp))
    have tail := ih (fun y hy => h y (by simp [hy]))
    rw [sum, sum, Int.mul_add]
    omega

/-- Up to k rows can share a sign. The estimate uses no independence. -/
theorem common_sign_sq {B : Int} {xs : List Row} (h : ok B xs)
    {k : Int} (hk : (xs.length : Int) ≤ k) :
    sq (f xs) ≤ k * loss xs ∧ sq (b B xs) ≤ k * (sq B * loss xs) := by
  constructor
  · exact Int.le_trans (cauchy Row.u xs)
      (Int.mul_le_mul hk (Int.le_refl _) (sum_sq_nn Row.u xs) (by omega))
  · exact Int.le_trans (cauchy (noise B) xs)
      (Int.mul_le_mul hk (sum_noise_sq h) (sum_sq_nn (noise B) xs) (by omega))

/-- Two complementary exchange families, with at most four rows in all. -/
theorem four_row_sq {xs : List Row} (h : ok 2 xs) (hk : xs.length ≤ 4) :
    sq (f xs) ≤ 4 * loss xs ∧ sq (b 2 xs) ≤ 16 * loss xs := by
  have hs := common_sign_sq h (k := 4) (by omega)
  rw [show sq 2 = 4 from rfl] at hs
  omega

/-- If the common denominator of all masses is q, only the second bound
    changes after the substitution B = 2q. -/
theorem four_row_scaled {q : Int} {xs : List Row}
    (h : ok (2*q) xs) (hk : xs.length ≤ 4) :
    sq (f xs) ≤ 4 * loss xs ∧ sq (b (2*q) xs) ≤ 16 * (sq q * loss xs) := by
  have hs := common_sign_sq h (k := 4) (by omega)
  have e : sq (2*q) = 4 * sq q := by
    unfold sq
    rw [Int.mul_assoc 2 q, Int.mul_left_comm q 2]
    omega
  rw [e, Int.mul_assoc 4 (sq q)] at hs
  omega

theorem loss_le_potential {B : Int} {xs : List Row} (h : ok B xs) :
    loss xs ≤ potential B xs := by
  unfold loss potential
  induction xs with
  | nil => exact Int.le_refl _
  | cons x xs ih =>
    have hx := h x (by simp)
    have tail := ih (fun y hy => h y (by simp [hy]))
    have left : 0 ≤ V B (x.m+x.u) := Int.mul_nonneg hx.1.1 (by
      have hu := hx.1.2
      omega)
    have right : 0 ≤ V B (x.m-x.u) := Int.mul_nonneg hx.2.1 (by
      have hu := hx.2.2
      omega)
    have avg := (potential_average B x).1
    rw [sum, sum]
    omega

/-- A complementary pair sends the first row left exactly when the second
    goes right. Each argument is a child residual in the unscaled units. -/
theorem complementary_pair (l₁ r₁ l₂ r₂ : Int) :
    let xs := [fromChildren l₁ r₁, fromChildren r₂ l₂]
    J xs = l₁+r₁+l₂+r₂ ∧ plus xs = 2*(l₁+r₂) ∧ minus xs = 2*(r₁+l₂) ∧
    f xs = (l₁-r₁) - (l₂-r₂) := by
  simp only [fromChildren, J, plus, minus, f, sum]
  omega

/-- A nonnegative envelope in terms of the aggregate shell residual. -/
theorem potential_le_mass (B : Int) (xs : List Row) : potential B xs ≤ B * J xs := by
  unfold potential J
  induction xs with
  | nil => simp [sum]
  | cons r xs ih =>
    have h : V B r.m ≤ B*r.m := by
      have hn := sq_nn r.m
      unfold sq at hn
      rw [V, Int.mul_sub, Int.mul_comm r.m B]
      omega
    rw [sum, sum, Int.mul_add]
    omega

private theorem sq_mul (x y : Int) : sq (x*y) = sq x * sq y := by
  unfold sq
  ac_rfl

/-- The coefficient obtained by combining the count and potential increments. -/
theorem combined_sq {xs : List Row} (h : ok 2 xs) (hk : xs.length ≤ 4)
    (a c : Int) :
    sq (a*f xs + c*b 2 xs) ≤ (8*sq a + 32*sq c) * loss xs := by
  have hs := four_row_sq h hk
  have add (x y : Int) : sq (x+y) ≤ 2*sq x + 2*sq y := by
    have hsub := sq_nn (x-y)
    simp only [sq, Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_comm y x] at *
    omega
  have ha := Int.mul_le_mul_of_nonneg_left hs.1 (sq_nn a)
  have hc := Int.mul_le_mul_of_nonneg_left hs.2 (sq_nn c)
  have hg := add (a*f xs) (c*b 2 xs)
  rw [sq_mul, sq_mul] at hg
  rw [Int.mul_left_comm (sq a) 4] at ha
  rw [Int.mul_left_comm (sq c) 16] at hc
  rw [Int.add_mul, Int.mul_assoc 8, Int.mul_assoc 32]
  omega

#print axioms closed_split
#print axioms closed_mono
#print axioms shell_eq_sub
#print axioms shell_split
#print axioms shell_nested
#print axioms shell_baseline
#print axioms midpoint_included
#print axioms midpoint_shell
#print axioms grid_rounding
#print axioms grid_mono
#print axioms grid_shell_error
#print axioms total_width_bound
#print axioms children_scaled
#print axioms row_bounds
#print axioms potential_nonneg
#print axioms potential_step
#print axioms potential_average
#print axioms noise_sq
#print axioms exchange_steps
#print axioms half_difference
#print axioms potential_steps
#print axioms cauchy
#print axioms sum_noise_sq
#print axioms common_sign_sq
#print axioms four_row_sq
#print axioms four_row_scaled
#print axioms loss_le_potential
#print axioms complementary_pair
#print axioms potential_le_mass
#print axioms combined_sq

end PrimeSieve.WindowIncrements
