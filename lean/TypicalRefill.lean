import Init

namespace PrimeSieve.TypicalRefill

/-- Keep the ordered offsets that survive a hole, including any tail. -/
def strike (p h : Nat) (xs : List Nat) : List Nat :=
  xs.filter (fun y => decide (y % p ≠ h))

def needed (p : Nat) (xs : List Nat) (x : Nat) : Prop :=
  ∃ h, h < p ∧ x ∈ (strike p h xs).take 3

/-- A position required in the new wheel but missing from the filtered old record. -/
def refill (q h r : Nat) (xs : List Nat) (x : Nat) : Prop :=
  needed r (strike q h xs) x ∧ ¬ (needed q xs x ∧ x % q ≠ h)

/-- The four-position record lemma, stated locally so the file also runs with Init only. -/
private theorem four {p a b c d : Nat} (hp : 0 < p) (tail : List Nat)
    (ab : a % p ≠ b % p) (ac : a % p ≠ c % p) (ad : a % p ≠ d % p)
    (bc : b % p ≠ c % p) (bd : b % p ≠ d % p) (cd : c % p ≠ d % p) (x : Nat) :
    needed p (a :: b :: c :: d :: tail) x ↔ x ∈ [a,b,c,d] := by
  have hitA : (strike p (a % p) (a :: b :: c :: d :: tail)).take 3 = [b,c,d] := by
    simp [strike, Ne.symm ab, Ne.symm ac, Ne.symm ad, List.take]
  have hitB : (strike p (b % p) (a :: b :: c :: d :: tail)).take 3 = [a,c,d] := by
    simp [strike, ab, Ne.symm bc, Ne.symm bd, List.take]
  constructor
  · rintro ⟨h, _, hx⟩
    by_cases ha : h = a % p
    · rw [ha, hitA] at hx
      simp at hx ⊢
      omega
    by_cases hb : h = b % p
    · rw [hb, hitB] at hx
      simp at hx ⊢
      omega
    by_cases hc : h = c % p
    · simp [hc, strike, ac, bc, Ne.symm cd, List.take] at hx
      simp
      omega
    · simp [strike, Ne.symm ha, Ne.symm hb, Ne.symm hc, List.take] at hx
      simp
      omega
  · intro hx
    by_cases xa : x = a
    · exact ⟨b % p, Nat.mod_lt _ hp, by rw [hitB]; simp [xa]⟩
    · exact ⟨a % p, Nat.mod_lt _ hp, by rw [hitA]; simp at hx ⊢; omega⟩

private theorem mem_of_take {x : Nat} (ys : List Nat) (k : Nat) :
    x ∈ ys.take k → x ∈ ys := by
  induction ys generalizing k with
  | nil => simp
  | cons y ys ih =>
    cases k with
    | zero => simp
    | succ k =>
      simp only [List.take, List.mem_cons]
      exact Or.imp id (ih k)

private theorem survives {q h r x : Nat} {xs : List Nat}
    (hx : needed r (strike q h xs) x) : x % q ≠ h := by
  obtain ⟨j, _, hj⟩ := hx
  have mid := (List.mem_filter.mp (mem_of_take _ _ hj)).1
  exact of_decide_eq_true (List.mem_filter.mp mid).2

/-- Distinct residue labels of an ordered five-position prefix. -/
def distinctFive (p a b c d e : Nat) : Prop :=
  a % p ≠ b % p ∧ a % p ≠ c % p ∧ a % p ≠ d % p ∧ a % p ≠ e % p ∧
  b % p ≠ c % p ∧ b % p ≠ d % p ∧ b % p ≠ e % p ∧
  c % p ≠ d % p ∧ c % p ≠ e % p ∧ d % p ≠ e % p

/-- At any legal first hole, a generic five-position prefix requires exactly
    its fifth offset when one of the first four old labels is struck.
    For any other hole, the original four-position record is sufficient. -/
theorem five_point_refill {q r h a b c d e : Nat} (hq : 0 < q) (hr : 0 < r)
    (hdq : distinctFive q a b c d e) (hdr : distinctFive r a b c d e)
    (hab : a < b) (hbc : b < c) (hcd : c < d) (hde : d < e)
    (tail : List Nat) (x : Nat) :
    refill q h r (a :: b :: c :: d :: e :: tail) x ↔
      x = e ∧ h ∈ [a % q,b % q,c % q,d % q] := by
  rcases hdq with ⟨qab,qac,qad,qae,qbc,qbd,qbe,qcd,qce,qde⟩
  rcases hdr with ⟨rab,rac,rad,rae,rbc,rbd,rbe,rcd,rce,rde⟩
  unfold refill
  rw [four hq (e :: tail) qab qac qad qbc qbd qcd x]
  have simplify_carry :
      ∀ (p c y : Prop), (p → y) → ((p ∧ ¬(c ∧ y)) ↔ p ∧ ¬c) := by
    intro p c y py
    exact ⟨fun ⟨hp, hh⟩ => ⟨hp, fun hc => hh ⟨hc, py hp⟩⟩,
      fun ⟨hp, hc⟩ => ⟨hp, fun hh => hc hh.1⟩⟩
  rw [simplify_carry _ _ _ survives]
  by_cases ha : h = a % q
  · subst h
    simp [strike, Ne.symm qab, Ne.symm qac,
      Ne.symm qad, Ne.symm qae, ne_self_iff_false]
    rw [four hr _ rbc rbd rbe rcd rce rde x]
    simp
    omega
  by_cases hb : h = b % q
  · subst h
    simp [strike, qab, Ne.symm qbc,
      Ne.symm qbd, Ne.symm qbe, ne_self_iff_false]
    rw [four hr _ rac rad rae rcd rce rde x]
    simp
    omega
  by_cases hc : h = c % q
  · subst h
    simp [strike, qac, qbc, Ne.symm qcd,
      Ne.symm qce, ne_self_iff_false]
    rw [four hr _ rab rad rae rbd rbe rde x]
    simp
    omega
  by_cases hd : h = d % q
  · subst h
    simp [strike, qad, qbd, qcd, Ne.symm qde,
      ne_self_iff_false]
    rw [four hr _ rab rac rae rbc rbe rce x]
    simp
    omega
  · have firstFour : strike q h (a :: b :: c :: d :: e :: tail) =
        a :: b :: c :: d :: strike q h (e :: tail) := by
      simp [strike, Ne.symm ha, Ne.symm hb, Ne.symm hc, Ne.symm hd]
    rw [firstFour, four hr _ rab rac rad rbc rbd rcd x]
    simp at *
    omega

#print axioms five_point_refill

end PrimeSieve.TypicalRefill
