import Init

/-!
Aligned dyadic angle packets with a shared bit at each address.
The flip table is arbitrary. These are finite permutation statements
for each realization, independent of any law on the table.
-/

namespace PrimeSieve.NearbyPhase

/-- Depth, parent block number, and current angular prefix. -/
abbrev Flips := Nat → Nat → Nat → Bool

def packet (d i : Nat) : Nat := i / 2^d

theorem parent_packet (d i : Nat) :
    packet (d+1) i = packet d i / 2 := by
  unfold packet
  rw [Nat.pow_succ, Nat.div_div_eq_div_mul]

/-- XOR the side of the current child with the bit at the shared address. -/
def bit (F : Flips) (d i p : Nat) : Nat :=
  if F d (packet (d+1) i) p then 1 - packet d i % 2 else packet d i % 2

def code (F : Flips) : Nat → Nat → Nat
  | 0, _ => 0
  | d+1, i => 2 * code F d i + bit F d i (code F d i)

theorem bit_bound (F : Flips) (d i p : Nat) : bit F d i p ≤ 1 := by
  unfold bit
  split <;> omega

theorem code_bound (F : Flips) (d i : Nat) : code F d i < 2^d := by
  induction d with
  | zero => simp [code]
  | succ d ih =>
    have h := bit_bound F d i (code F d i)
    rw [code, Nat.pow_succ]
    omega

variable {F : Flips} {d i j : Nat}

/-- Equal prefixes in different halves of one packet get opposite bits. -/
theorem complementary (same : packet (d+1) i = packet (d+1) j)
    (halves : packet d i ≠ packet d j) (eq : code F d i = code F d j) :
    bit F d i (code F d i) + bit F d j (code F d j) = 1 := by
  unfold bit
  rw [same, eq]
  rw [parent_packet, parent_packet] at same
  split <;> omega

/-- Even a prefix-dependent flip cannot merge two codes in the same packet. -/
theorem code_injective (same : packet d i = packet d j)
    (eq : code F d i = code F d j) : i = j := by
  induction d with
  | zero => simpa [packet] using same
  | succ d ih =>
    have hi := bit_bound F d i (code F d i)
    have hj := bit_bound F d j (code F d j)
    rw [code, code] at eq
    have old : code F d i = code F d j := by omega
    apply ih _ old
    by_cases halves : packet d i = packet d j
    · exact halves
    · have h := complementary same halves old
      omega

/-- Every admissible code occurs in every aligned packet. -/
theorem code_surjective (F : Flips) (d b p : Nat) (hp : p < 2^d) :
    ∃ i, packet d i = b ∧ code F d i = p := by
  induction d generalizing b p with
  | zero =>
    rw [Nat.pow_zero] at hp
    exact ⟨b, by simp [packet], by simp [code]; omega⟩
  | succ d ih =>
    rw [Nat.pow_succ] at hp
    have small : p/2 < 2^d := by omega
    obtain ⟨i, hi, ci⟩ := ih (2*b) (p/2) small
    obtain ⟨j, hj, cj⟩ := ih (2*b+1) (p/2) small
    have pi : packet (d+1) i = b := by rw [parent_packet, hi]; omega
    have pj : packet (d+1) j = b := by rw [parent_packet, hj]; omega
    have h := complementary (pi.trans pj.symm)
      (show packet d i ≠ packet d j by omega) (ci.trans cj.symm)
    by_cases e : code F (d+1) i = p
    · exact ⟨i, pi, e⟩
    · refine ⟨j, pj, ?_⟩
      rw [code] at e ⊢
      omega

theorem code_bijection (F : Flips) (d b p : Nat) (hp : p < 2^d) :
    ∃ i, packet d i = b ∧ code F d i = p ∧
          ∀ j, packet d j = b → code F d j = p → j = i := by
  obtain ⟨i, hi, ci⟩ := code_surjective F d b p hp
  exact ⟨i, hi, ci, fun _ hj cj => code_injective
    (hj.trans hi.symm) (cj.trans ci.symm)⟩

/-- A signed common cyclic translation, retaining the canonical integer
representative in the interval from zero up to the packet size. -/
def shifted (F : Flips) (d i : Nat) (s : Int) : Int :=
  ((code F d i : Int) + s) % (↑(2^d : Nat) : Int)

theorem unshift (F : Flips) (d i : Nat) (s : Int) :
    (shifted F d i s + -s) % (↑(2^d : Nat) : Int) = (code F d i : Int) := by
  unfold shifted
  rw [Int.emod_add_emod, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  exact Int.emod_eq_of_lt (Int.ofNat_nonneg _) (Int.ofNat_lt.mpr (code_bound F d i))

theorem shifted_injective {s : Int} (same : packet d i = packet d j)
    (eq : shifted F d i s = shifted F d j s) : i = j := by
  apply code_injective (F := F) same
  apply Int.ofNat_inj.mp
  rw [← unshift F d i s, ← unshift F d j s, eq]

theorem shifted_bijection (F : Flips) (d b : Nat) (s p : Int)
    (hp : 0 ≤ p) (lt : p < (↑(2^d : Nat) : Int)) :
    ∃ i, packet d i = b ∧ shifted F d i s = p ∧
          ∀ j, packet d j = b → shifted F d j s = p → j = i := by
  let m : Int := ↑(2^d : Nat)
  have hm : 0 < m := Int.ofNat_pos.mpr (Nat.two_pow_pos d)
  have back := Int.emod_nonneg (p + -s) (show m ≠ 0 by omega)
  let a := ((p + -s) % m).toNat
  have ha : (a : Int) = (p + -s) % m := Int.toNat_of_nonneg back
  have small : a < 2^d := by
    apply Int.ofNat_lt.mp
    rw [ha]
    exact Int.emod_lt_of_pos _ hm
  obtain ⟨i, hi, ci⟩ := code_surjective F d b a small
  have e : shifted F d i s = p := by
    change ((code F d i : Int) + s) % m = p
    rw [ci, ha, Int.emod_add_emod, Int.add_assoc, Int.add_left_neg, Int.add_zero]
    exact Int.emod_eq_of_lt hp lt
  exact ⟨i, hi, e, fun _ hj ej => shifted_injective
    (hj.trans hi.symm) (ej.trans e.symm)⟩

#print axioms code_bound
#print axioms complementary
#print axioms code_injective
#print axioms code_surjective
#print axioms code_bijection
#print axioms unshift
#print axioms shifted_injective
#print axioms shifted_bijection

end PrimeSieve.NearbyPhase
