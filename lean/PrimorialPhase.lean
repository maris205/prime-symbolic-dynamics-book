import Init

/-!
One odd sieve step for rule B. Index t represents 2*t+1. The phase starts
at false and is sampled BEFORE reading cell t. A hit deletes the cell
unconditionally, even when the old mask has already rejected it.
-/
namespace PrimeSieve.PrimorialPhase

abbrev Mask := Nat → Bool

def phase (b : Mask) : Nat → Bool
  | 0 => false
  | t+1 => (phase b t).xor (b t)

theorem phase_next (b : Mask) (t : Nat) :
    phase b (t+1) = (phase b t).xor (b t) := rfl

def width (k : Nat) := k + k + 1
def site (k j : Nat) := j * width k + k

theorem site_identity (k j : Nat) :
    2 * site k j + 1 = (2 * j + 1) * (2 * k + 1) := by
  unfold site width
  rw [Nat.mul_add, Nat.add_assoc, Nat.mul_comm (2*j+1), Nat.mul_add (2*k+1),
      Nat.mul_one, Nat.two_mul k, Nat.two_mul j, Nat.mul_add (k+k+1) j j, Nat.mul_comm j,
      Nat.two_mul]

/-- For a coprime old wheel the first law follows from site_identity.
    This abstract step does not assume the old mask is periodic. -/
structure SieveStep (k : Nat) (b b' : Mask) : Prop where
  inherits : ∀ j, b (site k j) = b j
  deletes : ∀ j, b' (site k j) = false
  keeps : ∀ t, (∀ j, t ≠ site k j) → b' t = b t

/-- n is the number of candidate deletion sites strictly before cell t. -/
def Block (k t n : Nat) : Prop :=
  n * width k ≤ t + k ∧ t + k < (n+1) * width k

private theorem edge (k j : Nat) :
    (site k j + k).succ = (j+1) * width k := by
  rw [Nat.succ_mul]
  unfold site
  rw [Nat.add_assoc]
  rfl

private theorem atSite (k j : Nat) : Block k (site k j) j := by
  constructor
  · unfold site
    exact Nat.le_trans (Nat.le_add_right _ _) (Nat.le_add_right _ _)
  · rw [← edge]
    exact Nat.lt_succ_self _

theorem block_unique {k t n m : Nat} (hn : Block k t n) (hm : Block k t m) :
    n = m := by
  apply Nat.le_antisymm
  · apply Nat.le_of_not_gt
    intro h
    exact Nat.lt_irrefl _ (Nat.lt_of_le_of_lt
      (Nat.le_trans (Nat.mul_le_mul_right _ h) hn.1) hm.2)
  · apply Nat.le_of_not_gt
    intro h
    exact Nat.lt_irrefl _ (Nat.lt_of_le_of_lt
      (Nat.le_trans (Nat.mul_le_mul_right _ h) hm.1) hn.2)

private theorem cancelRight {a b c : Nat} (h : a + c = b + c) : a = b := by
  induction c with
  | zero => exact h
  | succ c ih => exact ih (Nat.succ.inj h)

private theorem toggle_both (x y z : Bool) :
    (x.xor y).xor false = (x.xor z).xor (y.xor z) := by
  cases x <;> cases y <;> cases z <;> rfl

private theorem toggle_old (x y z : Bool) :
    (x.xor y).xor z = (x.xor z).xor y := by
  cases x <;> cases y <;> cases z <;> rfl

theorem phase_witness {k : Nat} {b b' : Mask} (s : SieveStep k b b') (t : Nat) :
    ∃ n, Block k t n ∧ phase b' t = (phase b t).xor (phase b n) := by
  induction t with
  | zero =>
    refine ⟨0, ?_, rfl⟩
    unfold Block
    rw [Nat.zero_mul, Nat.zero_add, Nat.one_mul]
    exact ⟨Nat.zero_le _, Nat.lt_succ_of_le (Nat.le_add_right _ _)⟩
  | succ t ih =>
    obtain ⟨n, h, e⟩ := ih
    cases Nat.eq_or_lt_of_le (show (t+k).succ ≤ (n+1)*width k from h.2) with
    | inl hit =>
      have eq : t = site k n := cancelRight (Nat.succ.inj (hit.trans (edge k n).symm))
      refine ⟨n+1, ?_, ?_⟩
      · unfold Block
        rw [Nat.succ_add, hit, Nat.succ_mul (n+1)]
        exact ⟨Nat.le_refl _, Nat.lt_add_of_pos_right (Nat.succ_pos _)⟩
      · rw [phase_next b' t, phase_next b t, phase_next b n, e, eq, s.deletes, s.inherits]
        exact toggle_both _ _ _
    | inr between =>
      have away : ∀ j, t ≠ site k j := by
        intro j eq
        subst t
        have same := block_unique h (atSite k j)
        rw [same, edge] at between
        exact Nat.lt_irrefl _ between
      refine ⟨n, ?_, ?_⟩
      · unfold Block
        rw [Nat.succ_add]
        exact ⟨Nat.le_succ_of_le h.1, between⟩
      · rw [phase_next b' t, phase_next b t, e, s.keeps t away]
        exact toggle_old _ _ _

theorem phase_on_block {k t n : Nat} {b b' : Mask}
    (s : SieveStep k b b') (h : Block k t n) :
    phase b' t = (phase b t).xor (phase b n) := by
  obtain ⟨m, hm, e⟩ := phase_witness s t
  rw [← block_unique hm h]
  exact e

-- Derive the floor conversion directly from Nat.div_eq, keeping the
-- proof independent of extensionality principles in general div lemmas.
private theorem restore {d x : Nat} (h : d ≤ x) : x - d + d = x := by
  induction d generalizing x with
  | zero => rfl
  | succ d ih =>
    cases x with
    | zero => exact False.elim (Nat.not_succ_le_zero _ h)
    | succ x =>
      rw [Nat.succ_sub_succ_eq_sub]
      exact congrArg Nat.succ (ih (Nat.le_of_succ_le_succ h))

private theorem floor_value {n x d : Nat} (pd : 0 < d)
    (lo : n*d ≤ x) (hi : x < (n+1)*d) : x / d = n := by
  induction n generalizing x with
  | zero =>
    rw [Nat.one_mul] at hi
    rw [Nat.div_eq, if_neg]
    intro hd
    exact Nat.lt_irrefl _ (Nat.lt_of_le_of_lt hd.2 hi)
  | succ n ih =>
    rw [Nat.succ_mul] at lo
    have hd := Nat.le_trans (Nat.le_add_left _ _) lo
    rw [Nat.div_eq, if_pos (And.intro pd hd)]
    apply congrArg Nat.succ
    apply ih
    · apply Nat.le_of_not_gt
      intro h
      have h' := Nat.add_lt_add_right h d
      rw [restore hd] at h'
      exact Nat.lt_irrefl _ (Nat.lt_of_le_of_lt lo h')
    · apply Nat.lt_of_add_lt_add_right (n := d)
      rw [restore hd, ← Nat.succ_mul]
      exact hi

theorem phase_renormalization {k : Nat} {b b' : Mask} (s : SieveStep k b b') (t : Nat) :
    phase b' t = (phase b t).xor (phase b ((t+k)/(2*k+1))) := by
  obtain ⟨n, h, e⟩ := phase_witness s t
  have q := floor_value (show 0 < width k from Nat.succ_pos _) h.1 h.2
  rw [Nat.two_mul, show k+k+1 = width k from rfl, q]
  exact e

-- Recover the abstract deletion laws directly from divisibility.
private theorem halves (m : Nat) : ∃ j, m = 2*j ∨ m = 2*j+1 := by
  induction m with
  | zero => exact ⟨0, Or.inl rfl⟩
  | succ m ih =>
    obtain ⟨j,h⟩ := ih
    cases h with
    | inl even => exact ⟨j, Or.inr (congrArg Nat.succ even)⟩
    | inr odd =>
      refine ⟨j+1, Or.inl ?_⟩
      rw [Nat.mul_succ, odd]

private theorem odd_ne_even (a b : Nat) : 2*a+1 ≠ 2*b := by
  induction a generalizing b with
  | zero =>
    cases b with
    | zero => intro e; cases e
    | succ b =>
      rw [Nat.mul_succ]
      intro e
      exact Nat.noConfusion (Nat.succ.inj e)
  | succ a ih =>
    cases b with
    | zero => intro e; cases e
    | succ b =>
      rw [Nat.mul_succ, Nat.mul_succ]
      intro e
      exact ih b (Nat.succ.inj (Nat.succ.inj e))

private theorem double_inj {a b : Nat} (h : 2*a = 2*b) : a = b := by
  apply Nat.le_antisymm
  · apply Nat.le_of_not_gt
    intro lt
    have e := Nat.mul_lt_mul_of_pos_left lt (show 0 < 2 from Nat.succ_pos _)
    rw [h] at e
    exact Nat.lt_irrefl _ e
  · apply Nat.le_of_not_gt
    intro lt
    have e := Nat.mul_lt_mul_of_pos_left lt (show 0 < 2 from Nat.succ_pos _)
    rw [h] at e
    exact Nat.lt_irrefl _ e

theorem dvd_iff_site (k t : Nat) :
    (2*k+1) ∣ (2*t+1) ↔ ∃ j, t = site k j := by
  constructor
  · intro h
    obtain ⟨m, hm⟩ := h
    obtain ⟨j, hj⟩ := halves m
    cases hj with
    | inl even =>
      rw [even, Nat.two_mul j, Nat.mul_add, ← Nat.two_mul] at hm
      exact False.elim (odd_ne_even _ _ hm)
    | inr odd =>
      rw [odd, Nat.mul_comm (2*k+1), ← site_identity] at hm
      exact ⟨j, double_inj (Nat.succ.inj hm)⟩
  · intro h
    obtain ⟨j, eq⟩ := h
    rw [eq, site_identity, Nat.mul_comm (2*j+1)]
    exact Nat.dvd_mul_right _ _

private theorem bool_eq {x y : Bool} (h : x = true ↔ y = true) : x = y := by
  cases x with
  | true => exact (h.mp rfl).symm
  | false =>
    cases y with
    | false => rfl
    | true => exact h.mpr rfl

theorem phase_after_sieving {k : Nat} {b b' : Mask}
    (inherits : ∀ j, b (site k j) = b j)
    (survives : ∀ t, b' t = true ↔ b t = true ∧ ¬ (2*k+1) ∣ (2*t+1))
    (t : Nat) :
    phase b' t = (phase b t).xor (phase b ((t+k)/(2*k+1))) := by
  apply phase_renormalization
  refine ⟨inherits, ?_, ?_⟩
  · intro j
    apply bool_eq
    constructor
    · intro e
      exact False.elim (((survives _).mp e).2 ((dvd_iff_site _ _).mpr ⟨j, rfl⟩))
    · intro e
      cases e
  · intro i away
    apply bool_eq
    constructor
    · intro e
      exact ((survives i).mp e).1
    · intro e
      apply (survives i).mpr
      refine ⟨e, ?_⟩
      intro h
      obtain ⟨j, eq⟩ := (dvd_iff_site _ _).mp h
      exact away j eq

#print axioms dvd_iff_site
#print axioms phase_after_sieving
#print axioms site_identity
#print axioms phase_on_block
#print axioms phase_renormalization

end PrimeSieve.PrimorialPhase
