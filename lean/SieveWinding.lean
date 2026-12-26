import Init

/-!
A rectangular Baker rearrangement and simultaneous harmonic aliases.
The grid has q*N columns and N rows before the cut, N columns and q*N rows
afterwards.  The unobserved coordinate keeps the discarded strip number.
The frequency statements use integer cross products, without rounding.
-/

namespace PrimeSieve.SieveWinding

variable {q N : Nat}

private def bottom (hN : 0 < N) (i : Fin (q*N)) : Fin N :=
  ⟨i.val % N, Nat.mod_lt _ hN⟩

private def stacked (hN : 0 < N) (i : Fin (q*N)) (j : Fin N) : Fin (q*N) :=
  ⟨j.val + i.val/N*N, by
    have h : i.val/N < q := (Nat.div_lt_iff_lt_mul hN).mpr i.isLt
    have hu := Nat.mul_le_mul_right N (Nat.succ_le_of_lt h)
    rw [Nat.succ_mul] at hu
    rw [Nat.add_comm]
    exact Nat.lt_of_lt_of_le (Nat.add_lt_add_left j.isLt _) hu⟩

def baker (hN : 0 < N) (x : Fin (q*N) × Fin N) : Fin N × Fin (q*N) :=
  (bottom hN x.1, stacked hN x.1 x.2)

def unbaker (hN : 0 < N) (y : Fin N × Fin (q*N)) : Fin (q*N) × Fin N :=
  (stacked hN y.2 y.1, bottom hN y.2)

private theorem strip (hN : 0 < N) (i : Fin (q*N)) (j : Fin N) :
    stacked hN (stacked hN i j) (bottom hN i) = i ∧
    bottom hN (stacked hN i j) = j := by
  constructor
  · apply Fin.ext
    change i.val % N + ((j.val + i.val/N*N)/N)*N = i.val
    rw [Nat.add_mul_div_right _ _ hN, Nat.div_eq_of_lt j.isLt,
        Nat.zero_add, Nat.mul_comm (i.val/N), Nat.mod_add_div]
  · apply Fin.ext
    change (j.val + i.val/N*N) % N = j.val
    rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt j.isLt]

theorem unbaker_baker (hN : 0 < N) (x : Fin (q*N) × Fin N) :
    unbaker hN (baker hN x) = x :=
  Prod.ext (strip hN x.1 x.2).1 (strip hN x.1 x.2).2

theorem baker_unbaker (hN : 0 < N) (y : Fin N × Fin (q*N)) :
    baker hN (unbaker hN y) = y :=
  Prod.ext (strip hN y.2 y.1).2 (strip hN y.2 y.1).1

variable {qi qj di dj bi bj k l C : Nat}

/-- Equal angular frequencies convert to the reciprocal divisor relation. -/
theorem angle_alias (hi : qi*di = C) (hj : qj*dj = C) (hc : 0 < C)
    (hdi : 0 < di) (hdj : 0 < dj) :
    k*qj = l*qi ↔ k*di = l*dj := by
  have a : k*qj*(di*dj) = k*di*C := by rw [← hj]; ac_rfl
  have b : l*qi*(di*dj) = l*dj*C := by rw [← hi]; ac_rfl
  constructor
  · intro h
    apply Nat.mul_right_cancel hc
    rw [← a, ← b, h]
  · intro h
    apply Nat.mul_right_cancel (Nat.mul_pos hdi hdj)
    rw [a, b, h]

/-- With labels t_i = d_i*b_i, t_j = d_j*b_j, the linear height
    frequencies k/t_j and l/t_i agree exactly on equal residual labels. -/
theorem height_alias (ha : k*di = l*dj) (hk : 0 < k) (hdi : 0 < di) :
    k*(di*bi) = l*(dj*bj) ↔ bi = bj := by
  rw [← Nat.mul_assoc, ← Nat.mul_assoc, ← ha]
  exact ⟨Nat.mul_left_cancel (Nat.mul_pos hk hdi), fun h => by rw [h]⟩

theorem joint_alias (hi : qi*di = C) (hj : qj*dj = C) (hc : 0 < C)
    (hdi : 0 < di) (hdj : 0 < dj) (hk : 0 < k) (ha : k*qj = l*qi) :
    k*di = l*dj ∧ (k*(di*bi) = l*(dj*bj) ↔ bi = bj) := by
  have h := (angle_alias hi hj hc hdi hdj).mp ha
  exact ⟨h, height_alias h hk hdi⟩

/-- A new factor e multiplies both the later harmonic order and the
    label, while the angular winding is divided by e. -/
theorem factor_alias {e : Nat} (hi : qi*di = C) (hj : qj*(di*e) = C)
    (hdi : 0 < di) (l bi : Nat) :
    (l*e)*qj = l*qi ∧ (l*e)*(di*bi) = l*((di*e)*bi) := by
  have eq : e*qj = qi := by
    apply Nat.mul_right_cancel hdi
    calc
      e*qj*di = qj*(di*e) := by ac_rfl
      _ = qi*di := hj.trans hi.symm
  constructor
  · rw [Nat.mul_assoc, eq]
  · ac_rfl

private theorem mul_congr {x y m : Nat} (u : Nat) (h : x % m = y % m) :
    u*x % m = u*y % m := by
  rw [Nat.mul_mod u x m, Nat.mul_mod u y m, h]

/-- The modular phase attached to d is divided by d modulo m.
    When the accumulated tag increases by x, the relative phase at
    harmonic l is l*u*x modulo m, where u is an inverse of d. -/
theorem phase_alias {d e m u a b x : Nat} (l : Nat)
    (hu : u*d % m = 1 % m)
    (ht : ((d*e)*b) % m = (d*a+x) % m) :
    (l*e*b) % m = (l*(a+u*x)) % m := by
  have inv (z : Nat) : (u*d*z) % m = z % m := by
    rw [Nat.mul_comm (u*d), mul_congr z hu, Nat.mul_one]
  rw [Nat.mul_assoc l e b]
  apply mul_congr
  calc
    e*b % m = (u*d*(e*b)) % m := (inv (e*b)).symm
    _ = (u*((d*e)*b)) % m := by rw [Nat.mul_assoc u d, Nat.mul_assoc d e]
    _ = (u*(d*a+x)) % m := mul_congr u ht
    _ = (a+u*x) % m := by
      rw [Nat.mul_add, ← Nat.mul_assoc, ← Nat.mod_add_mod (u*d*a), inv,
          Nat.mod_add_mod]

#print axioms unbaker_baker
#print axioms baker_unbaker
#print axioms angle_alias
#print axioms height_alias
#print axioms joint_alias
#print axioms factor_alias
#print axioms phase_alias

end PrimeSieve.SieveWinding
