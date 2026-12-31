import Init

/-!
Discrete spectrum of two adjacent sieve layers with parity readout.
We use natural cross-products for both rational bands and addresses.
Analytic estimates for the spectral mass are given in the text.
-/

namespace PrimeSieve.JointWinding

/-- The elementary divisor characterization of a prime. -/
def PrimePeriod (b : Nat) : Prop :=
  1 < b ∧ ∀ v : Nat, v ∣ b → v = 1 ∨ v = b

/-- A half-integer band k*j/(2*b) = d/2 has two factorization types.
The dichotomy itself does not require d < b. -/
theorem half_band {b d k j : Nat} (hb : PrimePeriod b) (he : k*j = b*d) :
    (k ∣ d ∧ b ∣ j) ∨ (b ∣ k ∧ j ∣ d) := by
  have hp : 0 < b := Nat.lt_trans (by decide : 0 < 1) hb.1
  rcases hb.2 _ (Nat.gcd_dvd_left b k) with hg | hg
  · have hbj : b ∣ j := by
      have hj : b ∣ j*k := by
        rw [Nat.mul_comm, he]
        exact Nat.dvd_mul_right b d
      have both := Nat.dvd_gcd (Nat.dvd_mul_left b j) hj
      rw [Nat.gcd_mul_left, hg, Nat.mul_one] at both
      exact both
    refine Or.inl ⟨?_, hbj⟩
    obtain ⟨t, ht⟩ := hbj
    rw [ht, Nat.mul_left_comm] at he
    exact ⟨t, (Nat.eq_of_mul_eq_mul_left hp he).symm⟩
  · have hbk : b ∣ k := hg ▸ (Nat.gcd_dvd_right b k)
    refine Or.inr ⟨hbk, ?_⟩
    obtain ⟨t, ht⟩ := hbk
    rw [ht, Nat.mul_assoc, Nat.mul_comm t j] at he
    exact ⟨t, (Nat.eq_of_mul_eq_mul_left hp he).symm⟩

/-- For 0 < d < b only one factor can carry b. -/
theorem half_band_exclusive {b d k j : Nat} (hb : PrimePeriod b)
    (hd : 0 < d ∧ d < b) (he : k*j = b*d) :
    (k ∣ d ∧ b ∣ j ∧ ¬ b ∣ k) ∨ (b ∣ k ∧ j ∣ d ∧ ¬ b ∣ j) := by
  have hnd : ¬ b ∣ d := fun h => Nat.not_le_of_gt hd.2 (Nat.le_of_dvd hd.1 h)
  rcases half_band hb he with ⟨hk, hj⟩ | ⟨hk, hj⟩
  · exact Or.inl ⟨hk, hj, fun h => hnd (Nat.dvd_trans h hk)⟩
  · exact Or.inr ⟨hk, hj, fun h => hnd (Nat.dvd_trans h hj)⟩

/-- The reference address w belongs to [X,2X), its partner v to [X/2,2X).
Here a stands for the reference angular order, either k or 2*k. -/
theorem two_layer_range {X w v a l : Nat} (ha : 0 < a)
    (hw : X ≤ w ∧ w < 2*X) (hv : X ≤ 2*v ∧ v < 2*X) (he : a*v = l*w) :
    a < 4*l ∧ l < 2*a := by
  constructor
  · have h := Nat.mul_lt_mul_of_pos_left (show w < 4*v by omega) ha
    rw [Nat.mul_left_comm a 4 v, he, ← Nat.mul_assoc] at h
    exact Nat.lt_of_mul_lt_mul_right h
  · have h := Nat.mul_lt_mul_of_pos_left (show v < 2*w by omega) ha
    rw [he, Nat.mul_left_comm a 2 w, ← Nat.mul_assoc] at h
    exact Nat.lt_of_mul_lt_mul_right h

/-- The finite coprimality conditions for the paired moving bands. -/
def Sifted (k : Nat) : Prop :=
  (¬ 2 ∣ k) ∧ (¬ 3 ∣ k) ∧ (¬ 5 ∣ k) ∧
  (¬ 7 ∣ k) ∧ (¬ 11 ∣ k) ∧ (¬ 13 ∣ k)

/-- The band k/b in period 2*b allows only order k and spatial index 2. -/
theorem first_pair {k l j : Nat} (hs : Sifted k)
    (hr : k < 4*l ∧ l < 2*k) (he : l*j = 2*k) :
    l = k ∧ j = 2 := by
  have hj : 1 < j ∧ j < 8 := by
    constructor
    · apply Nat.lt_of_mul_lt_mul_left (a := l)
      rw [Nat.mul_one, he]
      exact hr.2
    · apply Nat.lt_of_mul_lt_mul_left (a := l)
      rw [he, Nat.mul_comm l 8]
      omega
  obtain ⟨h2, h3, h5, h7, _, _⟩ := hs
  rcases (show j = 2 ∨ j = 3 ∨ j = 4 ∨ j = 5 ∨ j = 6 ∨ j = 7 by omega) with
    h | h | h | h | h | h <;> subst j <;> omega

/-- For 4*k/b the admissible orders split between two dyadic layers.
The extra spatial index 8 cannot be excluded just by sifting k. -/
theorem second_pair {k l j : Nat} (hs : Sifted k)
    (hr : 2*k < 4*l ∧ l < 4*k) (he : l*j = 8*k) :
    (l = 2*k ∧ j = 4) ∨ (l = k ∧ j = 8) := by
  have hj : 2 < j ∧ j < 16 := by
    constructor
    · apply Nat.lt_of_mul_lt_mul_left (a := l)
      rw [he, Nat.mul_comm l 2]
      omega
    · apply Nat.lt_of_mul_lt_mul_left (a := l)
      rw [he, Nat.mul_comm l 16]
      omega
  obtain ⟨_, h3, h5, h7, h11, h13⟩ := hs
  rcases (show j = 3 ∨ j = 4 ∨ j = 5 ∨ j = 6 ∨ j = 7 ∨ j = 8 ∨ j = 9 ∨
        j = 10 ∨ j = 11 ∨ j = 12 ∨ j = 13 ∨ j = 14 ∨ j = 15 by omega) with
    h | h | h | h | h | h | h | h | h | h | h | h | h <;> subst j <;> omega

/-- Address information assigns the two candidates to their actual layers. -/
theorem second_addresses {X w v k l j : Nat} (hk : 0 < k) (hs : Sifted k)
    (hw : X ≤ w ∧ w < 2*X) (hv : X ≤ 2*v ∧ v < 2*X)
    (ha : 2*k*v = l*w) (he : l*j = 8*k) :
    (l = 2*k ∧ j = 4 ∧ v = w ∧ X ≤ v) ∨
    (l = k ∧ j = 8 ∧ 2*v = w ∧ v < X) := by
  have hr := two_layer_range (by omega : 0 < 2*k) hw hv ha
  rcases second_pair hs (by omega) he with ⟨hl,hj⟩ | ⟨hl,hj⟩
  · rw [hl] at ha
    have := Nat.eq_of_mul_eq_mul_left (by omega : 0 < 2*k) ha
    exact Or.inl ⟨hl, hj, this, by omega⟩
  · rw [hl, Nat.mul_comm 2 k, Nat.mul_assoc] at ha
    have := Nat.eq_of_mul_eq_mul_left hk ha
    exact Or.inr ⟨hl, hj, this, by omega⟩

/-- At the second band the earlier layer can contribute in the same
positive U mode only if its winding is twice the current winding. -/
theorem earlier_winding {k q q' : Nat} (hk : 0 < k)
    (hu : k*q' = 2*k*q) : q' = 2*q := by
  rw [Nat.mul_comm 2 k, Nat.mul_assoc] at hu
  exact Nat.eq_of_mul_eq_mul_left hk hu

/-- For a fixed positive column order and winding, at most one
period can give the prescribed public angle frequency. -/
theorem unique_period {P P' l q' f : Nat} (hl : 0 < l) (hq : 0 < q')
    (h : P*l*q' = f) (h' : P'*l*q' = f) : P = P' :=
  Nat.eq_of_mul_eq_mul_right hl (Nat.eq_of_mul_eq_mul_right hq (h.trans h'.symm))

/-- Residue of -n + 2*ρ*(n+k) modulo four, using natural subtraction
only after reducing n modulo four. -/
def quarter (n k ρ : Nat) : Nat :=
  (4 - n%4 + 2*ρ*(n+k)) % 4

/-- Adding n cancels the negative term modulo four. -/
theorem quarter_residue (n k ρ : Nat) :
    quarter n k ρ < 4 ∧ (quarter n k ρ + n) % 4 = (2*ρ*(n+k)) % 4 := by
  unfold quarter
  omega

/-- Even and odd column indices for k dividing twice the band index. -/
def columns (δ k : Nat) : Nat × Nat :=
  let n := 2*δ/k
  (quarter n k 0, quarter n k 1)

/-- The two columns differ by a half-turn at both orders in band one. -/
theorem band_one_columns :
    columns 1 1 = (2,0) ∧ columns 1 2 = (3,1) := by decide

/-- The outer orders in band four have opposite columns. At the two
inner orders the columns agree, with signs +1 and -1 respectively. -/
theorem band_four_columns :
    columns 4 1 = (0,2) ∧ columns 4 8 = (3,1) ∧
    columns 4 2 = (0,0) ∧ columns 4 4 = (2,2) := by decide

/-- Ordinary zero-mode readout without an additional angular half-turn
on the odd column. Its two quarter-turn indices omit the 2*ρ*k term. -/
def ordinaryColumns (δ k : Nat) : Nat × Nat :=
  let n := 2*δ/k
  (quarter n 0 0, quarter n 0 1)

/-- In the ordinary readout the n = 1 terms have opposite columns.
All remaining listed terms have equal even and odd columns. -/
theorem ordinary_parity :
    ordinaryColumns 2 4 = (3,1) ∧ ordinaryColumns 8 16 = (3,1) ∧
    ordinaryColumns 2 1 = (0,0) ∧ ordinaryColumns 2 2 = (2,2) ∧
    ordinaryColumns 8 1 = (0,0) ∧ ordinaryColumns 8 2 = (0,0) ∧
    ordinaryColumns 8 4 = (0,0) ∧ ordinaryColumns 8 8 = (2,2) := by decide

/-- For even n, record (n, k*q, sign). The last input equals 2*χ,
so the sign exponent is n/2 + 2*k*χ. -/
def ordinaryRow (δ k q twiceShift : Nat) : Nat × Nat × Int :=
  let n := 2*δ/k
  (n, k*q, if (n/2 + k*twiceShift) % 2 = 0 then 1 else -1)

/-- The two orders at band two share frequency four and opposite signs. -/
theorem two_layer_table :
    let a := ordinaryRow 2 1 4 0
    let b := ordinaryRow 2 2 2 0
    a = (4,4,1) ∧ b = (2,4,-1) ∧ a.2.2 + b.2.2 = 0 := by decide

/-- Only the first layer is shifted by half a turn at band eight.
All four angular frequencies equal eight, and their signs sum to zero. -/
theorem four_layer_table :
    let a := ordinaryRow 8 1 8 1
    let b := ordinaryRow 8 2 4 0
    let c := ordinaryRow 8 4 2 0
    let d := ordinaryRow 8 8 1 0
    a = (16,8,-1) ∧ b = (8,8,1) ∧ c = (4,8,1) ∧ d = (2,8,-1) ∧
      a.2.2 + b.2.2 + c.2.2 + d.2.2 = 0 := by decide

#print axioms half_band
#print axioms half_band_exclusive
#print axioms two_layer_range
#print axioms first_pair
#print axioms second_pair
#print axioms second_addresses
#print axioms earlier_winding
#print axioms unique_period
#print axioms quarter_residue
#print axioms band_one_columns
#print axioms band_four_columns
#print axioms ordinary_parity
#print axioms two_layer_table
#print axioms four_layer_table

end PrimeSieve.JointWinding
