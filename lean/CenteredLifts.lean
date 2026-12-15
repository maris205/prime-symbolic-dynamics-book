import Init

/-!
Finite mixed-radix lifts, least significant digit first. The arithmetic
does not need primality. Centering is used only for odd radices.
-/
namespace PrimeSieve.CenteredLifts

/-- The old coordinate is recovered by reduction, the lift by division. -/
theorem recover {l b : Nat} (a : Nat) (hb : b < l) :
    (b + l * a) % l = b ∧ (b + l * a) / l = a := by
  have hl := Nat.lt_of_le_of_lt (Nat.zero_le b) hb
  rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hb, Nat.add_mul_div_left _ _ hl,
      Nat.div_eq_of_lt hb, Nat.zero_add]
  exact ⟨rfl, rfl⟩

theorem lift_lt {l q b a : Nat} (hb : b < l) (ha : a < q) :
    b + l * a < l * q := by
  have h := Nat.mul_le_mul_left l ha
  rw [Nat.mul_succ] at h
  omega

def width : List Nat → Nat
  | [] => 1
  | q :: qs => q * width qs

def valid : List Nat → List Nat → Prop
  | [], [] => True
  | q :: qs, b :: bs => b < q ∧ valid qs bs
  | _, _ => False

def encode : List Nat → List Nat → Nat
  | q :: qs, b :: bs => b + q * encode qs bs
  | _, _ => 0

def decode : List Nat → Nat → List Nat
  | [], _ => []
  | q :: qs, t => t % q :: decode qs (t / q)

/-- Every legal word fits into one wheel and is recovered from it. -/
theorem decode_encode {qs bs : List Nat} (h : valid qs bs) :
    encode qs bs < width qs ∧ decode qs (encode qs bs) = bs := by
  induction qs generalizing bs with
  | nil => cases bs <;> simp [valid, encode, decode, width] at *
  | cons q qs ih =>
    cases bs with
    | nil => exact False.elim h
    | cons b bs =>
      obtain ⟨hb, hbs⟩ := h
      obtain ⟨bound, back⟩ := ih hbs
      obtain ⟨red, div⟩ := recover (encode qs bs) hb
      exact ⟨lift_lt hb bound, by rw [encode, decode, red, div, back]⟩

/-- Every wheel position decodes to a legal word with that exact code. -/
theorem encode_decode {qs : List Nat} {t : Nat} (h : t < width qs) :
    valid qs (decode qs t) ∧ encode qs (decode qs t) = t := by
  induction qs generalizing t with
  | nil => rw [width] at h; simp [decode, valid, encode]; omega
  | cons q qs ih =>
    rw [width] at h
    have hq := Nat.pos_of_mul_pos_right (Nat.lt_of_le_of_lt (Nat.zero_le t) h)
    obtain ⟨legal, back⟩ := ih (Nat.div_lt_of_lt_mul h)
    rw [decode, valid, encode, back]
    exact ⟨⟨Nat.mod_lt t hq, legal⟩, Nat.mod_add_div t q⟩

/-- Append higher digits without changing the old wheel residue. -/
theorem append_encode {qs bs : List Nat} (h : valid qs bs) (rs cs : List Nat) :
    encode (qs ++ rs) (bs ++ cs) = encode qs bs + width qs * encode rs cs := by
  induction qs generalizing bs with
  | nil =>
    cases bs with
    | nil => simp [encode, width]
    | cons b bs => exact False.elim h
  | cons q qs ih =>
    cases bs with
    | nil => exact False.elim h
    | cons b bs =>
      obtain ⟨_, hbs⟩ := h
      rw [List.cons_append, List.cons_append, encode, ih hbs, encode, width,
          Nat.mul_add, Nat.add_assoc, Nat.mul_assoc]

/-- The residues at all shorter prefixes are compatible. -/
theorem prefix_mod {qs bs : List Nat} (h : valid qs bs) (rs cs : List Nat) :
    encode (qs ++ rs) (bs ++ cs) % width qs = encode qs bs := by
  rw [append_encode h]
  exact (recover _ (decode_encode h).1).1

/-- The middle index of the product is obtained from the two middle indices. -/
theorem midpoint {l q : Nat} (hl : l % 2 = 1) (hq : q % 2 = 1) :
    (l * q - 1) / 2 = (l - 1) / 2 + l * ((q - 1) / 2) := by
  have h : q = (q - 1) / 2 * 2 + 1 := by omega
  have hn := Nat.zero_le (l * ((q - 1) / 2))
  have e : l * q = l * ((q - 1) / 2) * 2 + l := by
    calc
      l * q = l * ((q - 1) / 2 * 2 + 1) := congrArg (l * ·) h
      _ = _ := by rw [Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
  omega

def center (l t : Nat) : Int := (t : Int) - ↑((l - 1) / 2)

theorem centered_lift {l q : Nat} (hl : l % 2 = 1) (hq : q % 2 = 1) (b a : Nat) :
    center (l * q) (b + l * a) = center l b + (l : Int) * center q a := by
  unfold center
  rw [midpoint hl hq, Int.ofNat_add, Int.ofNat_add, Int.ofNat_mul, Int.ofNat_mul,
      Int.mul_sub]
  omega

def signedCode : List Nat → List Nat → Int
  | q :: qs, b :: bs => center q b + (q : Int) * signedCode qs bs
  | _, _ => 0

private theorem oddWidth {qs : List Nat} (ho : ∀ q ∈ qs, q % 2 = 1) :
    width qs % 2 = 1 := by
  induction qs with
  | nil => rfl
  | cons q qs ih =>
    simp only [List.forall_mem_cons] at ho
    rw [width, Nat.mul_mod, ho.1, ih ho.2]

/-- Decoding the ordinary index and centering each digit gives the signed expansion. -/
theorem signed_decode {qs : List Nat} {t : Nat} (ho : ∀ q ∈ qs, q % 2 = 1)
    (h : t < width qs) : signedCode qs (decode qs t) = center (width qs) t := by
  induction qs generalizing t with
  | nil =>
    have ht : t = 0 := by rw [width] at h; omega
    rw [ht]
    rfl
  | cons q qs ih =>
    simp only [List.forall_mem_cons] at ho
    rw [width] at h
    rw [decode, signedCode, ih ho.2 (Nat.div_lt_of_lt_mul h), width,
        ← centered_lift ho.1 (oddWidth ho.2), Nat.mod_add_div]

#print axioms recover
#print axioms decode_encode
#print axioms encode_decode
#print axioms prefix_mod
#print axioms midpoint
#print axioms centered_lift
#print axioms signed_decode

end PrimeSieve.CenteredLifts
