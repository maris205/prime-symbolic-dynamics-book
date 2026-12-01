import Init

namespace PrimeSieve.PrimeGapSix

/-- Beyond 3, every retained integer avoids the two small prime divisors. -/
def AvoidsTwoThree (hit : Nat → Prop) : Prop :=
  ∀ n, 3 < n → hit n → n % 2 ≠ 0 ∧ n % 3 ≠ 0

/-- Applies in particular to the no-proper-divisor definition of a prime in Euclid.lean. -/
theorem prime_support : AvoidsTwoThree (fun n =>
    2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → ¬ d ∣ n) := by
  intro n hn prime
  constructor
  · intro h
    exact prime.2 2 (by decide) (by omega) (Nat.dvd_of_mod_eq_zero h)
  · intro h
    exact prime.2 3 (by decide) hn (Nat.dvd_of_mod_eq_zero h)

def FirstAtSix (hit : Nat → Prop) (p : Nat) : Prop :=
  hit p ∧ hit (p + 6) ∧ ∀ j, 0 < j → j < 6 → ¬ hit (p + j)

/-- Given the two endpoints, only offsets 2 and 4 can prevent a first return. -/
theorem first_at_six_iff {hit : Nat → Prop} (s : AvoidsTwoThree hit)
    {p : Nat} (hp : 3 < p) (left : hit p) (right : hit (p + 6)) :
    FirstAtSix hit p ↔ ¬ hit (p + 2) ∧ ¬ hit (p + 4) := by
  constructor
  · intro first
    exact ⟨first.2.2 2 (by decide) (by decide), first.2.2 4 (by decide) (by decide)⟩
  · intro interior
    refine ⟨left, right, ?_⟩
    intro j pos lt hitj
    have oddLeft := (s p hp left).1
    have oddInterior := (s (p + j) (by omega) hitj).1
    have evenOffset : j = 2 ∨ j = 4 := by omega
    rcases evenOffset with rfl | rfl
    · exact interior.1 hitj
    · exact interior.2 hitj

/-- The two possible interior hits cannot occur together. -/
theorem disjoint_triples {hit : Nat → Prop} (s : AvoidsTwoThree hit)
    {p : Nat} (hp : 3 < p) (left : hit p) : ¬ (hit (p + 2) ∧ hit (p + 4)) := by
  intro both
  have z := (s p hp left).2
  have a := (s (p + 2) (by omega) both.1).2
  have b := (s (p + 4) (by omega) both.2).2
  omega

attribute [local instance] Classical.propDecidable

noncomputable def mark (P : Prop) : Nat := if P then 1 else 0

/-- Adding over any list of starting positions gives the window count identity. -/
theorem pair_partition {hit : Nat → Prop} (s : AvoidsTwoThree hit)
    {p : Nat} (hp : 3 < p) :
    mark (hit p ∧ hit (p + 6)) = mark (FirstAtSix hit p) +
      mark (hit p ∧ hit (p + 2) ∧ hit (p + 6)) +
      mark (hit p ∧ hit (p + 4) ∧ hit (p + 6)) := by
  by_cases left : hit p
  · by_cases right : hit (p + 6)
    · rw [propext (first_at_six_iff s hp left right)]
      have exclude := disjoint_triples s hp left
      by_cases a : hit (p + 2) <;> by_cases b : hit (p + 4) <;>
        simp_all [mark]
    · simp [mark, FirstAtSix, right]
  · simp [mark, FirstAtSix, left]

#print axioms prime_support
#print axioms pair_partition

end PrimeSieve.PrimeGapSix
