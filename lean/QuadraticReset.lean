import Init

/-! Exact finite trajectories for the reset drive on isolated old survivors. -/
namespace PrimeSieve.QuadraticReset

inductive Card where
  | pulse | reset | ordinary

def Card.num : Card → Int
  | .pulse => 1
  | .reset => 0
  | .ordinary => 2

def Card.den : Card → Int
  | .pulse => 2
  | _ => 1

/-- Each letter records (old survivor, hole at this position). -/
abbrev Letter := Bool × Bool

def card (previous : Bool) (letter : Letter) : Card :=
  if letter.1 && letter.2 then .pulse
  else if previous then .reset
  else .ordinary

def Separated (previous : Bool) : List Letter → Prop
  | [] => True
  | head :: tail => (previous && head.1) = false ∧ Separated head.1 tail

/-- With s=2x and u=p/d, the exact quadratic step is 2d·s' = 4d − p·s². -/
def ExactStep (u : Card) (s next : Int) : Prop :=
  2 * u.den * next = 4 * u.den - u.num * s * s

def step (u : Card) (s : Int) : Int :=
  (4 * u.den - u.num * s * s) / (2 * u.den)

def states (previous : Bool) (s : Int) : List Letter → List Int
  | [] => []
  | head :: tail =>
    let next := step (card previous head) s
    next :: states head.1 next tail

/-- Check the exact recurrence and the masked sign at every position. -/
def CorrectTrace (previous : Bool) (s : Int) : List Letter → List Int → Prop
  | [], [] => True
  | head :: tail, next :: rest =>
    ExactStep (card previous head) s next ∧
    (head.1 && decide (next < 0)) = (head.1 && !head.2) ∧
    CorrectTrace head.1 next tail rest
  | _, _ => False

/-- The exceptional state x=1/2 can occur only just after an old survivor. -/
private def Reachable (previous : Bool) (s : Int) : Prop :=
  s = -2 ∨ s = 2 ∨ (previous = true ∧ s = 1)

private theorem one_step {previous alive hole : Bool} {s : Int}
    (h : (previous && alive) = false) (hs : Reachable previous s) :
    let u := card previous (alive, hole)
    let next := step u s
    ExactStep u s next ∧
    (alive && decide (next < 0)) = (alive && !hole) ∧ Reachable alive next := by
  rcases hs with hval | hval | ⟨hprev, hval⟩
  all_goals subst s
  all_goals
    cases previous <;> cases alive <;> cases hole <;>
      first | contradiction | (simp only [ExactStep, Reachable]; decide)

private theorem trace_correct (word : List Letter) (previous : Bool) (s : Int)
    (sep : Separated previous word) (hs : Reachable previous s) :
    CorrectTrace previous s word (states previous s word) := by
  induction word generalizing previous s with
  | nil => trivial
  | cons head tail ih =>
    obtain ⟨allowed, remaining⟩ := sep
    obtain ⟨equation, readout, good⟩ := one_step (hole := head.2) allowed hs
    exact ⟨equation, readout, ih _ _ remaining good⟩

/-- Starting at x=1, an arbitrary hole mask gives the old word AND the
complement of the mask whenever no two old survivors are adjacent. Every
stored doubled state satisfies the quadratic equation without rounding. -/
theorem reset_realizes_sieve (word : List Letter) (sep : Separated false word) :
    CorrectTrace false 2 word (states false 2 word) :=
  trace_correct word false 2 sep (Or.inr (Or.inl rfl))

#print axioms reset_realizes_sieve

end PrimeSieve.QuadraticReset
