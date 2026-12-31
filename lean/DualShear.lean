import Init

/-!
Finite checks for the three spatial phases of the two-harmonic shear.
The pair (x,y) represents x+yω with ω²+ω+1=0. The phase index r is a
natural number; negative indices use the other residue modulo three.
The analytic estimates and the scaling in the height variable are
proved separately in the text.
-/

namespace PrimeSieve.DualShear

abbrev Coeff := Int × Int

def phase (r : Nat) : Coeff :=
  match r % 3 with
  | 0 => (1,0)
  | 1 => (0,1)
  | _ => (-1,-1)

def mulOmega (z : Coeff) : Coeff := (-z.2, z.1-z.2)

def normSq (z : Coeff) : Int := z.1*z.1 - z.1*z.2 + z.2*z.2

def packet (r : Nat) (a b c : Int) : Coeff :=
  (a + b*(phase r).1 + c*(phase (2*r)).1,
       b*(phase r).2 + c*(phase (2*r)).2)

theorem phase_succ (r : Nat) : phase (r+1) = mulOmega (phase r) := by
  unfold phase
  rcases (show r%3 = 0 ∨ r%3 = 1 ∨ r%3 = 2 by omega) with h | h | h
  · rw [show (r+1)%3 = 1 by omega, h]
    decide
  · rw [show (r+1)%3 = 2 by omega, h]
    decide
  · rw [show (r+1)%3 = 0 by omega, h]
    decide

/-- Coefficient of the aligned leading term 1 + ω^r + ω^(2r). -/
theorem three_sum (r : Nat) :
    packet r 1 1 1 = if r%3 = 0 then (3,0) else (0,0) := by
  unfold packet phase
  rcases (show r%3 = 0 ∨ r%3 = 1 ∨ r%3 = 2 by omega) with h | h | h
  · rw [show 2*r%3 = 0 by omega, h]
    decide
  · rw [show 2*r%3 = 2 by omega, h]
    decide
  · rw [show 2*r%3 = 1 by omega, h]
    decide

theorem first_two :
    packet 1 1 1 1 = (0,0) ∧ packet 2 1 1 1 = (0,0) ∧
    packet 3 1 1 1 = (3,0) := by decide

/-- Squared modulus of 1 + 4ω^r + 16ω^(2r). -/
theorem width_norm (r : Nat) :
    normSq (packet r 1 4 16) = if r%3 = 0 then 441 else 189 := by
  unfold packet phase
  rcases (show r%3 = 0 ∨ r%3 = 1 ∨ r%3 = 2 by omega) with h | h | h
  · rw [show 2*r%3 = 0 by omega, h]
    decide
  · rw [show 2*r%3 = 2 by omega, h]
    decide
  · rw [show 2*r%3 = 1 by omega, h]
    decide

theorem width_residual (r : Nat) (h : r%3 ≠ 0) :
    normSq (packet r 1 4 16) = 189 := by
  rw [width_norm, if_neg h]

/-- For d positive, the exponent 1/6 + 4/(3d) has numerator 2d+16
and denominator 12d. A fourth has numerator 3d in these units. -/
theorem below_quarter (d : Nat) : 2*d+16 < 3*d ↔ 16 < d := by omega

theorem threshold_cases :
    2*16+16 = 3*16 ∧ 2*17+16 < 3*17 ∧ 2*18+16 < 3*18 := by decide

/-- For α = 1/(d+1), the j-th width jump follows block start d j. -/
def start (d j : Nat) := j*(d+1)-1
def level (d n : Nat) := n-n/(d+1)
def width (d n : Nat) := 2^(1+n/(d+1))
def groups (d n : Nat) := 2^(level d n)

theorem repeat_indices {d j : Nat} (hd : 5 ≤ d) (hj : 1 ≤ j) :
    start d j/(d+1) = j-1 ∧
    (start d j+1)/(d+1) = j ∧
    (start d j+2)/(d+1) = j := by
  unfold start
  have lower := Nat.mul_le_mul_right (d+1) hj
  rw [Nat.one_mul] at lower
  refine ⟨Nat.div_eq_of_lt_le ?_ ?_, Nat.div_eq_of_lt_le ?_ ?_,
    Nat.div_eq_of_lt_le ?_ ?_⟩
  · have step : (j-1)*(d+1)+(d+1) = j*(d+1) := by
      rw [← Nat.succ_mul, show (j-1).succ = j by omega]
    omega
  · rw [show (j-1).succ = j by omega]
    omega
  · omega
  · rw [Nat.succ_mul]
    omega
  · omega
  · rw [Nat.succ_mul]
    omega

/-- The aligned packet has group counts X,X,2X and widths h,2h,2h. -/
theorem three_blocks {d j : Nat} (hd : 5 ≤ d) (hj : 1 ≤ j) :
    groups d (start d j) = 2^(d*j) ∧
    groups d (start d j+1) = 2^(d*j) ∧
    groups d (start d j+2) = 2*2^(d*j) ∧
    width d (start d j) = 2^j ∧
    width d (start d j+1) = 2*2^j ∧
    width d (start d j+2) = 2*2^j := by
  obtain ⟨x,y,z⟩ := repeat_indices hd hj
  have hs : start d j = d*j+j-1 := by
    unfold start
    rw [Nat.mul_succ, Nat.mul_comm j d]
  have twice (n : Nat) : 2^(n+1) = 2*2^n := by rw [Nat.pow_succ, Nat.mul_comm]
  unfold groups level width
  have h0 (m : Nat) : m+j-1-(j-1) = m := by omega
  have h1 (m : Nat) : m+j-1+1-j = m := by omega
  have h2 (m : Nat) : m+j-1+2-j = m+1 := by omega
  rw [x, y, z, hs, h0, h1, h2,
    show 1+(j-1) = j by omega, Nat.add_comm 1 j, twice, twice j]
  exact ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

#print axioms repeat_indices
#print axioms three_blocks

#print axioms phase_succ
#print axioms three_sum
#print axioms first_two
#print axioms width_norm
#print axioms width_residual
#print axioms below_quarter
#print axioms threshold_cases

/-- The first two indices are distinct modulo every period at least two. -/
theorem first_two_residues {M : Nat} (h : 2 ≤ M) : 1 % M ≠ 2 % M := by
  rcases Nat.eq_or_lt_of_le h with he | ht
  · subst M
    decide
  · rw [Nat.mod_eq_of_lt (show 1 < M by omega), Nat.mod_eq_of_lt ht]
    decide

/-- The second product band has just two angular and dual index pairs. -/
theorem second_band_pairs {k j : Nat} (h : k*j = 2) :
    (k = 1 ∧ j = 2) ∨ (k = 2 ∧ j = 1) := by
  have hj : 1 ≤ j := by
    cases j with
    | zero => rw [Nat.mul_zero] at h; contradiction
    | succ => omega
  have hk := Nat.mul_le_mul_left k hj
  rw [Nat.mul_one, h] at hk
  rcases (show k = 0 ∨ k = 1 ∨ k = 2 by omega) with h0 | h1 | h2
  · rw [h0, Nat.zero_mul] at h
    contradiction
  · rw [h1, Nat.one_mul] at h
    exact Or.inl ⟨h1, h⟩
  · rw [h2] at h
    exact Or.inr ⟨h2, by omega⟩

/-- Doubling sends a half-open dyadic interval to the next one. -/
theorem double_address (x X : Nat) :
    (X ≤ x ∧ x < 2*X) ↔ (2*X ≤ 2*x ∧ 2*x < 4*X) := by omega

#print axioms first_two_residues
#print axioms second_band_pairs
#print axioms double_address

end PrimeSieve.DualShear
