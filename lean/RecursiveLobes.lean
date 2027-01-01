import Init

/-!
Integer arithmetic for the recursive lobe construction.

The CRT congruences and modular inverses are hypotheses. The seed R is
supported on multiples of P. At depth s every amplitude is multiplied by
2^s to clear the halves in (1 - cos). All identities below concern finite
coefficient recursion, not the analytic spectrum of the return operator.
-/

namespace PrimeSieve.RecursiveLobes

/-- A modular inverse certificate. -/
def Invertible (C d : Int) : Prop := ∃ r : Int, C ∣ r*d - 1

def Trit (a : Int) : Prop := -1 ≤ a ∧ a ≤ 1

section Digits

variable {C d a b G n : Int}

theorem cancel_digit (hu : Invertible C d) (h : C ∣ a*d) : C ∣ a := by
  obtain ⟨r, hr⟩ := hu
  have h₁ := Int.dvd_trans h (Int.dvd_mul_left r (a*d))
  have h₂ := Int.dvd_trans hr (Int.dvd_mul_left a (r*d - 1))
  rw [Int.mul_sub, Int.mul_one, Int.mul_left_comm a r] at h₂
  have h₃ := Int.dvd_sub h₁ h₂
  rwa [Int.sub_sub_self] at h₃

/-- Equality of offset residues recovers one signed digit. -/
theorem digit_unique (hc : 5 ≤ C) (hu : Invertible C d)
    (ha : Trit a) (hb : Trit b) (h : C ∣ (a-b)*d) : a = b := by
  by_cases hne : a = b
  · exact hne
  have hv := Int.natAbs_dvd_natAbs.mpr (cancel_digit hu h)
  have hpos := Int.natAbs_pos.mpr (show a-b ≠ 0 by omega)
  have hle := Nat.le_of_dvd hpos hv
  unfold Trit at ha hb
  omega

theorem same_residue (hc : 5 ≤ C) (hu : Invertible C d)
    (ha : Trit a) (hb : Trit b) (h₁ : C ∣ n-a*d) (h₂ : C ∣ n-b*d) : a = b := by
  apply digit_unique hc hu ha hb
  have h := Int.dvd_sub h₂ h₁
  rwa [show (a-b)*d = (n-b*d)-(n-a*d) by rw [Int.sub_mul]; omega]

/-- A channel with G + b*d congruent to zero selects exactly digit b. -/
theorem hit_iff_digit (hc : 5 ≤ C) (hu : Invertible C d)
    (ha : Trit a) (hb : Trit b) (hn : C ∣ n-a*d) (hg : C ∣ G+b*d) :
    C ∣ G+n ↔ a = b := by
  constructor
  · intro hs
    apply same_residue hc hu ha hb hn
    have h := Int.dvd_sub hs hg
    rwa [show n-b*d = (G+n)-(G+b*d) by omega]
  · intro he
    subst b
    have h := Int.dvd_add hg hn
    rwa [show G+n = (G+a*d)+(n-a*d) by omega]

end Digits

section Frequencies

/-- P*t is a seed frequency. The list of signed digits is indexed from zero. -/
def freq (P t : Int) (d a : Nat → Int) : Nat → Int
  | 0 => P*t
  | s+1 => freq P t d a s + a s * d s

variable {C P t u G : Int} {d a b : Nat → Int} {l s : Nat}

theorem earlier_multiple (hp : C ∣ P) (hd : ∀ j < s, C ∣ d j) :
    C ∣ freq P t d a s := by
  induction s with
  | zero => exact Int.dvd_trans hp (Int.dvd_mul_right P t)
  | succ s ih =>
    rw [freq]
    exact Int.dvd_add (ih (fun j hj => hd j (by omega)))
      (Int.dvd_trans (hd s (by omega)) (Int.dvd_mul_left (a s) (d s)))

/-- An external modulus reads only its own digit, even after later shifts. -/
theorem isolate (hp : C ∣ P) (hl : l < s)
    (hd : ∀ j < s, j ≠ l → C ∣ d j) :
    C ∣ freq P t d a s - a l * d l := by
  induction s with
  | zero => omega
  | succ s ih =>
    rw [freq]
    by_cases h : l = s
    · subst l
      rw [Int.add_sub_cancel]
      exact earlier_multiple hp (fun j hj => hd j (by omega) (by omega))
    · have h₁ := ih (by omega) (fun j hj hne => hd j (by omega) hne)
      have h₂ := Int.dvd_trans (hd s (by omega) (by omega)) (Int.dvd_mul_left (a s) (d s))
      rw [show freq P t d a s + a s*d s - a l*d l =
          (freq P t d a s - a l*d l) + a s*d s by omega]
      exact Int.dvd_add h₁ h₂

theorem plus_iff (hc : 5 ≤ C) (hu : Invertible C (d l)) (hp : C ∣ P)
    (hl : l < s) (hd : ∀ j < s, j ≠ l → C ∣ d j)
    (ha : Trit (a l)) (hg : C ∣ G+d l) :
    C ∣ G+freq P t d a s ↔ a l = 1 := by
  apply hit_iff_digit hc hu ha (by unfold Trit; omega) (isolate hp hl hd)
  rwa [Int.one_mul]

theorem minus_iff (hc : 5 ≤ C) (hu : Invertible C (d l)) (hp : C ∣ P)
    (hl : l < s) (hd : ∀ j < s, j ≠ l → C ∣ d j)
    (ha : Trit (a l)) (hg : C ∣ G-d l) :
    C ∣ G+freq P t d a s ↔ a l = -1 := by
  apply hit_iff_digit hc hu ha (by unfold Trit; omega) (isolate hp hl hd)
  rwa [Int.neg_mul, Int.one_mul, ← Int.sub_eq_add_neg]

/-- At least one decoding modulus per digit suffices for injectivity. -/
def Decodes (P : Int) (d : Nat → Int) (s : Nat) : Prop :=
  ∀ l < s, ∃ C : Int, 5 ≤ C ∧ C ∣ P ∧ Invertible C (d l) ∧
    ∀ j < s, j ≠ l → C ∣ d j

private theorem freq_gap (he : ∀ j < s, a j = b j) :
    freq P t d a s - freq P u d b s = P*(t-u) := by
  induction s with
  | zero => rw [freq, freq, Int.mul_sub]
  | succ s ih =>
    have hh := ih (fun j hj => he j (by omega))
    rw [freq, freq, he s (by omega)]
    omega

theorem unique_frequency (hp : P ≠ 0) (hd : Decodes P d s)
    (ha : ∀ j < s, Trit (a j)) (hb : ∀ j < s, Trit (b j))
    (h : freq P t d a s = freq P u d b s) :
    t = u ∧ ∀ j < s, a j = b j := by
  have he : ∀ j < s, a j = b j := by
    intro l hl
    obtain ⟨C, hc, hcp, hu, hother⟩ := hd l hl
    apply same_residue hc hu (ha l hl) (hb l hl) (isolate (t := t) hcp hl hother)
    rw [h]
    exact isolate hcp hl hother
  have hg := freq_gap (P := P) (d := d) (t := t) (u := u) he
  rw [h, Int.sub_self, Int.mul_sub] at hg
  exact ⟨Int.eq_of_mul_eq_mul_left hp (show P*t = P*u by omega), he⟩

end Frequencies

section Amplitudes

/-- Coefficients of 2^s times R_s, before the side channels are added. -/
def residual (R : Int → Int) (d : Nat → Int) : Nat → Int → Int
  | 0 => R
  | s+1 => fun n => 2*residual R d s n - residual R d s (n-d s) - residual R d s (n+d s)

/-- The two side coefficients at level s, in units of 2^(-(s+1)). -/
def sides (R : Int → Int) (d : Nat → Int) (s : Nat) (n : Int) : Int :=
  residual R d s (n-d s) + residual R d s (n+d s)

/-- Earlier side terms must be doubled when the denominator doubles. -/
def received (R : Int → Int) (d : Nat → Int) : Nat → Int → Int
  | 0 => fun _ => 0
  | s+1 => fun n => 2*received R d s n + sides R d s n

theorem restore_one (R : Int → Int) (d : Nat → Int) (s : Nat) (n : Int) :
    residual R d (s+1) n + sides R d s n = 2*residual R d s n := by
  simp only [residual, sides]
  omega

theorem restore_all (R : Int → Int) (d : Nat → Int) (s : Nat) (n : Int) :
    residual R d s n + received R d s n = 2^s * R n := by
  induction s with
  | zero => simp [residual, received]
  | succ s ih =>
    have ho := restore_one R d s n
    simp only [received, Int.pow_succ, Int.mul_comm ((2 : Int)^s) 2, Int.mul_assoc, ← ih]
    omega

variable {P C G n t : Int} {R : Int → Int} {d : Nat → Int} {s : Nat}

def Supported (P : Int) (R : Int → Int) : Prop := ∀ x, R x ≠ 0 → P ∣ x

/-- All nonzero earlier coefficients are still multiples of the new modulus. -/
theorem old_support (hR : Supported P R) (hp : C ∣ P) (hd : ∀ j < s, C ∣ d j) :
    Supported C (residual R d s) := by
  induction s with
  | zero => exact fun x hx => Int.dvd_trans hp (hR x hx)
  | succ s ih =>
    have hs := hd s (by omega)
    have hprev := ih (fun j hj => hd j (by omega))
    intro x hx
    by_cases h : residual R d s x ≠ 0
    · exact hprev x h
    by_cases hl : residual R d s (x-d s) ≠ 0
    · have hh := Int.dvd_add (hprev (x-d s) hl) hs
      rwa [Int.sub_add_cancel] at hh
    by_cases hr : residual R d s (x+d s) ≠ 0
    · have hh := Int.dvd_sub (hprev (x+d s) hr) hs
      rwa [Int.add_sub_cancel] at hh
    simp only [residual] at hx
    omega

theorem side_plus_hits (hR : Supported P R) (hp : C ∣ P)
    (hd : ∀ j < s, C ∣ d j) (hg : C ∣ G+d s)
    (h : residual R d s (n-d s) ≠ 0) : C ∣ G+n := by
  have hs := old_support hR hp hd _ h
  rw [show G+n = G+d s+(n-d s) by omega]
  exact Int.dvd_add hg hs

theorem side_minus_hits (hR : Supported P R) (hp : C ∣ P)
    (hd : ∀ j < s, C ∣ d j) (hg : C ∣ G-d s)
    (h : residual R d s (n+d s) ≠ 0) : C ∣ G+n := by
  have hs := old_support hR hp hd _ h
  rw [show G+n = G-d s+(n+d s) by omega]
  exact Int.dvd_add hg hs

private theorem vanish_nearby (hc : 5 ≤ C) (hu : Invertible C (d s))
    (hs : Supported C (residual R d s)) (hn : C ∣ n) :
    ∀ k : Int, -2 ≤ k → k ≤ 2 → k ≠ 0 → residual R d s (n+k*d s) = 0 := by
  intro k hlo hhi hk
  by_cases he : residual R d s (n+k*d s) = 0
  · exact he
  have hv := Int.dvd_sub (hs _ he) hn
  rw [show n+k*d s-n = k*d s by omega] at hv
  have hdiv := Int.natAbs_dvd_natAbs.mpr (cancel_digit hu hv)
  have hle := Nat.le_of_dvd (Int.natAbs_pos.mpr hk) hdiv
  omega

/-- Exact coefficients at the old location and the two new locations. -/
theorem split_values (hc : 5 ≤ C) (hu : Invertible C (d s))
    (hs : Supported C (residual R d s)) (hn : C ∣ n) :
    residual R d (s+1) n = 2*residual R d s n ∧
    residual R d (s+1) (n+d s) = -residual R d s n ∧
    residual R d (s+1) (n-d s) = -residual R d s n := by
  have vanish := vanish_nearby hc hu hs hn
  have hl := vanish (-1) (by decide) (by decide) (by decide)
  have hr := vanish 1 (by decide) (by decide) (by decide)
  have hll := vanish (-2) (by decide) (by decide) (by decide)
  have hrr := vanish 2 (by decide) (by decide) (by decide)
  rw [show n+(-1)*d s = n-d s by omega] at hl
  rw [show n+1*d s = n+d s by omega] at hr
  rw [show n+(-2)*d s = n-d s-d s by omega] at hll
  rw [show n+2*d s = n+d s+d s by omega] at hrr
  simp only [residual, Int.add_sub_cancel, Int.sub_add_cancel, hl, hr, hll, hrr]
  omega

end Amplitudes

section Energy

variable {C P n t : Int} {d : Nat → Int} {s : Nat} {R : Int → Int}

/-- The sum of the three squared coefficients at one branching. -/
def triple (F : Int → Int) (k n : Int) : Int :=
  F n*F n + F (n+k)*F (n+k) + F (n-k)*F (n-k)

theorem split_energy (hc : 5 ≤ C) (hu : Invertible C (d s))
    (hs : Supported C (residual R d s)) (hn : C ∣ n) :
    triple (residual R d (s+1)) (d s) n = 6*(residual R d s n * residual R d s n) := by
  obtain ⟨h₀, hp, hm⟩ := split_values hc hu hs hn
  rw [triple, h₀, hp, hm, Int.neg_mul_neg]
  have dbl : ∀ x : Int, 2*x = x+x := by intro x; omega
  simp only [dbl, Int.add_mul, Int.mul_add]
  omega

/-- Sum over the ternary tree above one seed. With Decodes and P nonzero,
unique_frequency shows that no frequency is counted twice. -/
def treeSum (d : Nat → Int) : Nat → (Int → Int) → Int → Int
  | 0 => fun F x => F x
  | s+1 => fun F x => treeSum d s (fun y => F y + F (y+d s) + F (y-d s)) x

private theorem sum_factor {F W : Int → Int} {k : Int} (hp : C ∣ P)
    (hd : ∀ j < s, C ∣ d j) (he : ∀ y, C ∣ y → F y = k*W y) :
    treeSum d s F (P*t) = k * treeSum d s W (P*t) := by
  induction s generalizing F W with
  | zero => exact he _ (Int.dvd_trans hp (Int.dvd_mul_right P t))
  | succ s ih =>
    simp only [treeSum]
    apply ih (fun j hj => hd j (by omega))
    intro y hy
    have hs := hd s (by omega)
    rw [he y hy, he _ (Int.dvd_add hy hs), he _ (Int.dvd_sub hy hs), Int.mul_add, Int.mul_add]

/-- Energy is expressed in units of 4^(-s). -/
def energy (R : Int → Int) (d : Nat → Int) (s : Nat) (x : Int) : Int :=
  treeSum d s (fun y => residual R d s y * residual R d s y) x

theorem energy_step (hr : Supported P R) (hc : 5 ≤ C) (hu : Invertible C (d s))
    (hp : C ∣ P) (hd : ∀ j < s, C ∣ d j) :
    energy R d (s+1) (P*t) = 6*energy R d s (P*t) := by
  simp only [energy, treeSum]
  apply sum_factor hp hd
  intro y hy
  exact split_energy hc hu (old_support hr hp hd) hy

/-- Each restored coefficient on a new side branch vanishes. Summing over
all three branches therefore leaves exactly the old energy rescaled by 4. -/
theorem merged_energy (hr : Supported P R) (hc : 5 ≤ C) (hu : Invertible C (d s))
    (hp : C ∣ P) (hd : ∀ j < s, C ∣ d j) :
    treeSum d (s+1) (fun y =>
      (residual R d (s+1) y + sides R d s y) * (residual R d (s+1) y + sides R d s y))
      (P*t) = 4*energy R d s (P*t) := by
  simp only [treeSum, restore_one, energy]
  apply sum_factor hp hd
  intro y hy
  have hs := old_support hr hp hd
  have h₁ := vanish_nearby hc hu hs hy 1 (by decide) (by decide) (by decide)
  have h₂ := vanish_nearby hc hu hs hy (-1) (by decide) (by decide) (by decide)
  rw [Int.one_mul] at h₁
  rw [Int.neg_mul, Int.one_mul, ← Int.sub_eq_add_neg] at h₂
  have dbl : ∀ x : Int, 2*x = x+x := by intro x; omega
  simp only [h₁, h₂, dbl, Int.add_mul, Int.mul_add, Int.mul_zero]
  omega

/-- At a common denominator, the merged energy is 2/3 of the split energy.
The factor 4 converts the restored depth-s energy to depth-(s+1) units. -/
theorem energy_ratio (hr : Supported P R) (hc : 5 ≤ C) (hu : Invertible C (d s))
    (hp : C ∣ P) (hd : ∀ j < s, C ∣ d j) :
    3*(4*energy R d s (P*t)) = 2*energy R d (s+1) (P*t) := by
  rw [energy_step hr hc hu hp hd]
  omega

theorem energy_all (hr : Supported P R) (hd : Decodes P d s) :
    energy R d s (P*t) = 6^s * (R (P*t)*R (P*t)) := by
  induction s with
  | zero => simp [energy, treeSum, residual]
  | succ s ih =>
    obtain ⟨C, hc, hp, hu, hother⟩ := hd s (by omega)
    have hprev : Decodes P d s := by
      intro l hl
      obtain ⟨A, hA, hap, hau, hdiv⟩ := hd l (by omega)
      exact ⟨A, hA, hap, hau, fun j hj => hdiv j (by omega)⟩
    rw [energy_step hr hc hu hp (fun j hj => hother j (by omega) (by omega)), ih hprev,
        Int.pow_succ, Int.mul_comm ((6 : Int)^s) 6, Int.mul_assoc]

end Energy

#print axioms cancel_digit
#print axioms digit_unique
#print axioms same_residue
#print axioms hit_iff_digit
#print axioms earlier_multiple
#print axioms isolate
#print axioms plus_iff
#print axioms minus_iff
#print axioms unique_frequency
#print axioms restore_one
#print axioms restore_all
#print axioms old_support
#print axioms side_plus_hits
#print axioms side_minus_hits
#print axioms split_values
#print axioms split_energy
#print axioms energy_step
#print axioms merged_energy
#print axioms energy_ratio
#print axioms energy_all

end PrimeSieve.RecursiveLobes
