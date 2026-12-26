import Init

/-!
Integer algebra for the four conditional means indexed by the first two
public bits. Use one common denominator for the shared and independent
tables, and the same denominator throughout a finite height window.

All energies below are numerators. If the common denominator is N, the
variance of the conditional means is energy divided by 16*N*N.
-/

namespace PrimeSieve.CommonSource

structure Table where
  a : Int  -- 00
  b : Int  -- 01
  c : Int  -- 10
  d : Int  -- 11

def Table.mass (t : Table) := (t.a + t.b) + (t.c + t.d)
def Table.x (t : Table) := (t.a + t.b) - (t.c + t.d)
def Table.y (t : Table) := (t.a - t.b) + (t.c - t.d)
def Table.z (t : Table) := (t.a - t.b) - (t.c - t.d)

def sq (v : Int) := v*v
def energy (t : Table) := sq t.x + sq t.y + sq t.z
def inner (s t : Table) := s.x*t.x + s.y*t.y + s.z*t.z

/-- The change to the four entries when the speed and angle share their holes. -/
def delta (shared independent : Table) : Table :=
  ⟨shared.a-independent.a, shared.b-independent.b,
   shared.c-independent.c, shared.d-independent.d⟩

private theorem sq_nonneg (x : Int) : 0 ≤ sq x := by
  unfold sq
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h => exact Int.mul_nonneg_of_nonpos_of_nonpos h h

private theorem sq_zero (x : Int) : sq x = 0 ↔ x = 0 := by
  unfold sq
  constructor
  · intro h
    by_cases p : 0 < x
    · have := Int.mul_pos p p
      omega
    by_cases n : x < 0
    · have : 0 < (-x)*(-x) := Int.mul_pos (by omega) (by omega)
      rw [Int.neg_mul_neg] at this
      omega
    omega
  · intro h
    rw [h, Int.zero_mul]

private theorem butterfly (x y : Int) :
    sq (x+y) + sq (x-y) = 2*(sq x + sq y) := by
  unfold sq
  rw [Int.add_mul, Int.sub_mul, Int.mul_add x, Int.mul_add y,
      Int.mul_sub x, Int.mul_sub y]
  omega

theorem walsh_energy (t : Table) :
    energy t = 4*(sq t.a + sq t.b + sq t.c + sq t.d) - sq t.mass := by
  have h := butterfly (t.a + t.b) (t.c + t.d)
  have g := butterfly (t.a - t.b) (t.c - t.d)
  have p := butterfly t.a t.b
  have q := butterfly t.c t.d
  unfold energy Table.x Table.y Table.z Table.mass
  omega

theorem energy_nonneg (t : Table) : 0 ≤ energy t :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg _) (sq_nonneg _)) (sq_nonneg _)

/-- No first-group variance is equivalent to four equal conditional means. -/
theorem energy_zero_iff (t : Table) :
    energy t = 0 ↔ t.a = t.b ∧ t.b = t.c ∧ t.c = t.d := by
  have a := sq_nonneg t.x
  have b := sq_nonneg t.y
  have c := sq_nonneg t.z
  have hx := sq_zero t.x
  have hy := sq_zero t.y
  have hz := sq_zero t.z
  unfold energy Table.x Table.y Table.z at *
  omega

theorem delta_probes (s i : Table) :
    (delta s i).x = s.x-i.x ∧
    (delta s i).y = s.y-i.y ∧
    (delta s i).z = s.z-i.z := by
  simp only [delta, Table.x, Table.y, Table.z]
  omega

private theorem polar (s i : Int) :
    sq s = sq i + 2*(i*(s-i)) + sq (s-i) := by
  unfold sq
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_comm s i]
  omega

theorem polarization (s i : Table) :
    energy s = energy i + 2*inner i (delta s i) + energy (delta s i) := by
  have h := delta_probes s i
  unfold energy inner
  rw [h.1, h.2.1, h.2.2]
  have x := polar s.x i.x
  have y := polar s.y i.y
  have z := polar s.z i.z
  omega

theorem reduction_iff (s i : Table) :
    energy s < energy i ↔ 2*inner i (delta s i) < -energy (delta s i) := by
  have h := polarization s i
  omega

/-- A window is a list of pairs (shared table, independent table). -/
abbrev Window := List (Table × Table)

def total (f : Table → Table → Int) : Window → Int
  | [] => 0
  | (s,i)::w => f s i + total f w

def shared (w : Window) := total (fun s _ => energy s) w
def independent (w : Window) := total (fun _ i => energy i) w
def correction (w : Window) := total (fun s i => energy (delta s i)) w
def cross (w : Window) := total (fun s i => inner i (delta s i)) w

theorem window_identity (w : Window) :
    shared w = independent w + 2*cross w + correction w := by
  unfold shared independent cross correction
  induction w with
  | nil => rfl
  | cons p w ih =>
    rcases p with ⟨s,i⟩
    simp only [total]
    have h := polarization s i
    omega

theorem window_reduction_iff (w : Window) :
    shared w < independent w ↔ 2*cross w < -correction w := by
  have h := window_identity w
  omega

theorem negative_needed (w : Window) (h : shared w < independent w) : cross w < 0 := by
  have pos : 0 ≤ correction w := by
    clear h
    unfold correction
    induction w with
    | nil => exact Int.le_refl _
    | cons p w ih =>
      rcases p with ⟨s,i⟩
      exact Int.add_nonneg (energy_nonneg _) ih
  have k := (window_reduction_iff w).mp h
  omega

/-- A k-fold improvement must pay both for the old signal and for
    the squared size of the new correction. -/
theorem suppression_iff (w : Window) (k : Int) :
    k * shared w ≤ independent w ↔
    (k-1)*independent w + k*correction w ≤ -(2*(k*cross w)) := by
  rw [window_identity, Int.mul_add, Int.mul_add, Int.mul_left_comm k 2,
      Int.sub_mul, Int.one_mul]
  omega

/-- For one fair binary choice, four times the shared product mean minus
    four times the independent product mean equals the product of changes. -/
theorem binary_product_gap (s₀ s₁ a₀ a₁ : Int) :
    2*(s₀*a₀+s₁*a₁) - (s₀+s₁)*(a₀+a₁) = (s₁-s₀)*(a₁-a₀) := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.sub_mul]
  omega

#print axioms walsh_energy
#print axioms energy_nonneg
#print axioms energy_zero_iff
#print axioms delta_probes
#print axioms polarization
#print axioms reduction_iff
#print axioms window_identity
#print axioms window_reduction_iff
#print axioms negative_needed
#print axioms suppression_iff
#print axioms binary_product_gap

end PrimeSieve.CommonSource
