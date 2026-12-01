import Init

/-! The first missing endpoint along an ordered finite sieve history. -/
namespace PrimeSieve.ExclusivePairHistory

/-- The zero-based index of the first layer rejecting a point. -/
def firstKill : List Bool → Option Nat
  | [] => none
  | false :: _ => some 0
  | true :: xs => (firstKill xs).map Nat.succ

/-- The indexed layer fails and every earlier layer passes. -/
def FirstKillAt (xs : List Bool) (i : Nat) : Prop :=
  xs.get? i = some false ∧ ∀ j, j < i → xs.get? j = some true

private theorem at_cons_succ (b : Bool) (xs : List Bool) (i : Nat) :
    FirstKillAt (b :: xs) (i + 1) ↔ b = true ∧ FirstKillAt xs i := by
  constructor
  · rintro ⟨hit, before⟩
    have start := before 0 (Nat.zero_lt_succ i)
    refine ⟨?_, hit, ?_⟩
    · simpa [List.get?] using start
    · intro j hj
      exact before (j+1) (Nat.succ_lt_succ hj)
  · rintro ⟨hb, hit, before⟩
    refine ⟨hit, ?_⟩
    intro j hj
    cases j with
    | zero => simp [List.get?, hb]
    | succ j => exact before j (Nat.lt_of_succ_lt_succ hj)

theorem firstKill_some_iff (xs : List Bool) (i : Nat) :
    firstKill xs = some i ↔ FirstKillAt xs i := by
  induction xs generalizing i with
  | nil => cases i <;> simp [firstKill, FirstKillAt, List.get?]
  | cons b xs ih =>
    cases i with
    | zero =>
      cases b <;> cases hk : firstKill xs <;>
        simp [firstKill, FirstKillAt, List.get?, hk, Option.map, Nat.not_lt_zero]
    | succ i =>
      rw [at_cons_succ, ← ih]
      cases b <;> cases hk : firstKill xs <;>
        simp [firstKill, hk, Option.map]

theorem firstKill_none_iff (xs : List Bool) :
    firstKill xs = none ↔ xs.all id = true := by
  induction xs with
  | nil => decide
  | cons b xs ih =>
    cases b <;> cases hk : firstKill xs <;>
      simp_all [firstKill, List.all_cons, Option.map] <;> assumption

private theorem all_both {α : Type} (layers : List α) (pairOK extraOK : α → Bool) :
    layers.all (fun q => pairOK q && extraOK q) =
      (layers.all pairOK && (layers.map extraOK).all id) := by
  induction layers with
  | nil => rfl
  | cons q layers ih =>
    simp only [List.all_cons, List.map_cons, id_eq, ih]
    cases pairOK q <;> cases extraOK q <;> cases layers.all pairOK <;> rfl

/-- Fix a pair surviving all layers. Its third point either survives every
layer as well or is rejected for the first time at exactly one index. -/
theorem terminal_partition {α : Type} (layers : List α) (pairOK extraOK : α → Bool)
    (survivor : layers.all pairOK = true) :
    (layers.all (fun q => pairOK q && extraOK q) = true ∧
      firstKill (layers.map extraOK) = none) ∨
    (layers.all (fun q => pairOK q && extraOK q) = false ∧
      ∃ i, FirstKillAt (layers.map extraOK) i ∧
        ∀ j, FirstKillAt (layers.map extraOK) j → j = i) := by
  rw [all_both, survivor]
  cases hk : firstKill (layers.map extraOK) with
  | none =>
    exact Or.inl ⟨(firstKill_none_iff _).mp hk, rfl⟩
  | some i =>
    have notAll : (layers.map extraOK).all id ≠ true := by
      intro h
      have hnone := (firstKill_none_iff _).mpr h
      simp [hk] at hnone
    right
    refine ⟨?_, i, (firstKill_some_iff _ _).mp hk, ?_⟩
    · cases eq : (layers.map extraOK).all id <;> simp_all
    · intro j hj
      have other := (firstKill_some_iff _ _).mpr hj
      simpa [hk] using other.symm

inductive Outcome where
  | neither | onlyTwo | onlySix | both
  deriving DecidableEq

/-- One fresh prime acting on an old common survivor at phase r. -/
def newOutcome (q r : Nat) : Outcome :=
  if r % q = 0 then .neither
  else if (r+2) % q = 0 then
    if (r+6) % q = 0 then .neither else .onlySix
  else if (r+6) % q = 0 then .onlyTwo else .both

private theorem offset_hits (r h q : Nat) (hr : r < q) (hh : 0 < h) (hq : h < q) :
    (r+h) % q = 0 ↔ r+h = q := by
  by_cases short : r+h < q
  · rw [Nat.mod_eq_of_lt short]
    omega
  · have ge : r+h ≥ q := by omega
    have small : r+h-q < q := by omega
    rw [Nat.mod_eq_sub_mod ge, Nat.mod_eq_of_lt small]
    omega

/-- For any modulus at least 7, the two exclusive inflows have distinct
unique representatives among the q lifts. No primality assumption is needed. -/
theorem exclusive_lifts (q r : Nat) (hq : 6 < q) (hr : r < q) :
    (newOutcome q r = .onlyTwo ↔ r = q-6) ∧
    (newOutcome q r = .onlySix ↔ r = q-2) := by
  unfold newOutcome
  rw [Nat.mod_eq_of_lt hr]
  have h2 := offset_hits r 2 q hr (by decide) (by omega)
  have h6 := offset_hits r 6 q hr (by decide) hq
  by_cases base : r = 0 <;> by_cases two : (r+2) % q = 0 <;>
    by_cases six : (r+6) % q = 0 <;>
    simp [base, two, six] <;> omega

open Outcome in
theorem mod_three_and_five :
    (List.range 3).map (newOutcome 3) = [neither, onlySix, both] ∧
    (List.range 5).map (newOutcome 5) = [neither, both, both, onlySix, onlyTwo] := by
  decide

/-- Four large factors cannot fit into a divisor of a positive integer below
the square window. The divisibility assumption accounts for multiplicities. -/
theorem no_four_large_factors (m p s a b c d : Nat)
    (positive : 0 < m) (inWindow : m < p*p) (cutoff : p ≤ s*s)
    (ha : s ≤ a) (hb : s ≤ b) (hc : s ≤ c) (hd : s ≤ d) :
    ¬ (a*b)*(c*d) ∣ m := by
  intro divides
  have ab : p ≤ a*b := Nat.le_trans cutoff (Nat.mul_le_mul ha hb)
  have cd : p ≤ c*d := Nat.le_trans cutoff (Nat.mul_le_mul hc hd)
  have size : p*p ≤ m := Nat.le_trans (Nat.mul_le_mul ab cd) (Nat.le_of_dvd positive divides)
  exact (Nat.not_le_of_lt inWindow) size

private theorem mul_dvd_of_coprime {u v m : Nat} (coprime : Nat.gcd u v = 1)
    (hu : u ∣ m) (hv : v ∣ m) : u*v ∣ m := by
  simpa [Nat.lcm, coprime] using Nat.lcm_dvd hu hv

/-- Separate divisibility tests can be combined under three explicit gcd
conditions, which hold for four distinct primes. -/
theorem no_four_large_coprime_hits (m p s a b c d : Nat)
    (positive : 0 < m) (inWindow : m < p*p) (cutoff : p ≤ s*s)
    (ha : s ≤ a) (hb : s ≤ b) (hc : s ≤ c) (hd : s ≤ d)
    (first : Nat.gcd a b = 1) (second : Nat.gcd c d = 1)
    (cross : Nat.gcd (a*b) (c*d) = 1) :
    ¬ (a ∣ m ∧ b ∣ m ∧ c ∣ m ∧ d ∣ m) := by
  rintro ⟨da, db, dc, dd⟩
  apply no_four_large_factors m p s a b c d positive inWindow cutoff ha hb hc hd
  exact mul_dvd_of_coprime cross (mul_dvd_of_coprime first da db)
    (mul_dvd_of_coprime second dc dd)

#print axioms no_four_large_factors
#print axioms no_four_large_coprime_hits
#print axioms firstKill_some_iff
#print axioms firstKill_none_iff
#print axioms terminal_partition
#print axioms exclusive_lifts
#print axioms mod_three_and_five

end PrimeSieve.ExclusivePairHistory

