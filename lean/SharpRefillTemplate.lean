import Init

namespace PrimeSieve.SharpRefillTemplate

/-- Strike a single residue class, retaining the order of the input. -/
def strike (p h : Nat) (s : List Nat) : List Nat :=
  s.filter (fun x => decide (x % p ≠ h))

def answer (p h : Nat) (s : List Nat) : List Nat := (strike p h s).take 3

/-- Membership in the union of the readouts over the legal holes. -/
def needed (p : Nat) (s : List Nat) (x : Nat) : Prop :=
  ∃ h, h < p ∧ x ∈ answer p h s

/-- Four different initial residues force the old record to have exactly
    these four positions, regardless of the remaining residues. -/
theorem four_residues {q a b s c : Nat} (hq : 0 < q) (tail : List Nat)
    (ab : a % q ≠ b % q) (as' : a % q ≠ s % q) (ac : a % q ≠ c % q)
    (bs : b % q ≠ s % q) (bc : b % q ≠ c % q) (sc : s % q ≠ c % q)
    (x : Nat) :
    needed q (a :: b :: s :: c :: tail) x ↔ x ∈ [a,b,s,c] := by
  have ra : answer q (a % q) (a :: b :: s :: c :: tail) = [b,s,c] := by
    simp [answer, strike, Ne.symm ab, Ne.symm as', Ne.symm ac, List.take]
  have rb : answer q (b % q) (a :: b :: s :: c :: tail) = [a,s,c] := by
    simp [answer, strike, ab, Ne.symm bs, Ne.symm bc, List.take]
  have rs : answer q (s % q) (a :: b :: s :: c :: tail) = [a,b,c] := by
    simp [answer, strike, as', bs, Ne.symm sc, List.take]
  constructor
  · rintro ⟨h, _, hx⟩
    by_cases ha : h = a % q
    · rw [ha, ra] at hx
      simp at hx ⊢
      omega
    by_cases hb : h = b % q
    · rw [hb, rb] at hx
      simp at hx ⊢
      omega
    by_cases hs : h = s % q
    · rw [hs, rs] at hx
      simp at hx ⊢
      omega
    have other : answer q h (a :: b :: s :: c :: tail) = [a,b,s] := by
      simp [answer, strike, Ne.symm ha, Ne.symm hb, Ne.symm hs, List.take]
    rw [other] at hx
    simp at hx ⊢
    omega
  · intro hx
    by_cases xa : x = a
    · exact ⟨s % q, Nat.mod_lt _ hq, by simp [rs, xa]⟩
    · exact ⟨a % q, Nat.mod_lt _ hq, by rw [ra]; simp at hx ⊢; omega⟩

private theorem mem_answer {p h x : Nat} {s : List Nat} (hx : x ∈ answer p h s) :
    x ∈ s := by
  have sub : ∀ (ys : List Nat) (n : Nat), x ∈ ys.take n → x ∈ ys := by
    intro ys
    induction ys with
    | nil => simp
    | cons y ys ih =>
      intro n
      cases n with
      | zero => simp
      | succ n =>
        simp only [List.take, List.mem_cons]
        exact Or.imp id (ih n)
  exact (List.mem_filter.mp (sub _ 3 hx)).1

/-- The interleaved six-point pattern. Two legal holes have disjoint
    three-point readouts whenever the input offsets are distinct. -/
theorem interleaved {r a b c d e f v : Nat} (hr : 2 < r) (hv : v < r)
    (v0 : v ≠ 0) (v2 : v ≠ 2)
    (ha : a % r = 0) (hb : b % r = v) (hc : c % r = 0)
    (hd : d % r = v) (he : e % r = 0) (hf : f % r = 2) :
    answer r 0 [a,b,c,d,e,f] = [b,d,f] ∧
    answer r v [a,b,c,d,e,f] = [a,c,e] ∧
    (∀ x, needed r [a,b,c,d,e,f] x ↔ x ∈ [a,b,c,d,e,f]) := by
  have r0 : answer r 0 [a,b,c,d,e,f] = [b,d,f] := by
    simp [answer, strike, ha, hb, hc, hd, he, hf, v0, List.take]
  have rv : answer r v [a,b,c,d,e,f] = [a,c,e] := by
    simp [answer, strike, ha, hb, hc, hd, he, hf, Ne.symm v0, Ne.symm v2, List.take]
  refine ⟨r0, rv, ?_⟩
  intro x
  constructor
  · rintro ⟨_, _, hx⟩
    exact mem_answer hx
  · intro hx
    by_cases inside : x ∈ [b,d,f]
    · exact ⟨0, by omega, r0 ▸ inside⟩
    · exact ⟨v, hv, by rw [rv]; simp at hx inside ⊢; omega⟩

/-- At the actual first hole the auxiliary point is the only loss. -/
theorem first_hole {q a b s c d e f : Nat}
    (ha : a % q ≠ s % q) (hb : b % q ≠ s % q) (hc : c % q ≠ s % q)
    (hd : d % q ≠ s % q) (he : e % q ≠ s % q) (hf : f % q ≠ s % q) :
    strike q (s % q) [a,b,s,c,d,e,f] = [a,b,c,d,e,f] ∧
    strike q (s % q) [a,b,s,c] = [a,b,c] := by
  simp [strike, ha, hb, hc, hd, he, hf]

/-- For increasing offsets, exactly the last three distinct positions
    must be added to the record that the first hole has carried over. -/
theorem three_new_positions {r a b c d e f v : Nat} (hr : 2 < r) (hv : v < r)
    (v0 : v ≠ 0) (v2 : v ≠ 2)
    (ha : a % r = 0) (hb : b % r = v) (hc : c % r = 0)
    (hd : d % r = v) (he : e % r = 0) (hf : f % r = 2)
    (ab : a < b) (bc : b < c) (cd : c < d) (de : d < e) (ef : e < f)
    (x : Nat) :
    (needed r [a,b,c,d,e,f] x ∧ x ∉ [a,b,c]) ↔ x ∈ [d,e,f] := by
  rw [(interleaved hr hv v0 v2 ha hb hc hd he hf).2.2]
  simp
  omega

#print axioms four_residues
#print axioms interleaved
#print axioms first_hole
#print axioms three_new_positions

end PrimeSieve.SharpRefillTemplate
