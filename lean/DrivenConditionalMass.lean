import Init

namespace PrimeSieve.DrivenConditionalMass

/-! Forward certificate for the finite histories of §6.11.

Each parameter, including the ones used before conditioning, can take any
value in [1.539425, 1.539431]. The initial law is uniform on [-.54,.54].
The certificate uses the magnitude of the initial point. With positive
history the first quadratic step identifies both signs. At zero history
only the negative half can contribute; the point zero has zero length.

The input cells are in millionths, and the forward enclosures in 10⁻¹².
All gaps are charged against the claimed inequality. -/

abbrev Box := Int × Int
def unit : Int := 1000000000000
def parameterLo : Int := 1539425000000
def parameterHi : Int := 1539431000000

def image (lo hi : Int) (x : Box) : Box :=
  let left := x.1 * x.1
  let right := x.2 * x.2
  let near := if x.1 ≤ 0 ∧ 0 ≤ x.2 then 0 else min left right
  let far := max left right
  let divisor := unit * unit
  (unit - (hi * far + divisor - 1) / divisor,
   unit - (lo * near) / divisor)

def step (x : Box) : Box := image parameterLo parameterHi x

def advance : Nat → Box → Box
  | 0, x => x
  | n + 1, x => step (advance n x)

inductive Region where
  | skip   -- the two conditioning symbols are not both negative
  | plus   -- conditioned, negative at twelve only
  | minus  -- conditioned, negative at six only
  | same   -- conditioned, identical signs at six and twelve
  deriving DecidableEq

abbrev Cell := Int × Int × Region

def certified (history : Nat) (cell : Cell) : Bool :=
  let (a, b, region) := cell
  let start := advance history (-b * 1000000, -a * 1000000)
  let two := advance 2 start
  let six := advance 4 two
  let twelve := advance 6 six
  let conditioned := (history == 0 || decide (start.2 < 0)) && decide (two.2 < 0)
  match region with
  | .skip => decide (0 ≤ start.1 ∨ 0 ≤ two.1)
  | .plus => conditioned && decide (0 ≤ six.1 ∧ twelve.2 < 0)
  | .minus => conditioned && decide (six.2 < 0 ∧ 0 ≤ twelve.1)
  | .same => conditioned && decide ((six.2 < 0 ∧ twelve.2 < 0) ∨
                                    (0 ≤ six.1 ∧ 0 ≤ twelve.1))

def ordered : Int → List Cell → Bool
  | left, [] => decide (left ≤ 540000)
  | left, (a,b,_) :: rest => decide (left ≤ a ∧ a < b) && ordered b rest

def covered (region : Region) (cells : List Cell) : Int :=
  cells.foldl (fun total (a,b,r) => if r = region then total + b - a else total) 0

/-- For verified lengths P, M, S, X, the denominator belongs to [P+M+S,
    540000-X]. The signed numerator lies between P-M-G and P-M+G,
    where G is the entire unclassified length. Bounds are in 10⁻⁴. -/
def contrastBounds (cells : List Cell) (lo hi : Int) : Prop :=
  let p := covered .plus cells
  let m := covered .minus cells
  let minimum := p + m + covered .same cells
  let maximum := 540000 - covered .skip cells
  let gap := maximum - minimum
  0 < minimum ∧ 0 ≤ gap ∧ 0 < lo ∧ lo < hi ∧
  lo * maximum < 10000 * (p - m - gap) ∧ 10000 * (p - m + gap) < hi * minimum

instance (cells : List Cell) (lo hi : Int) : Decidable (contrastBounds cells lo hi) := by
  unfold contrastBounds
  infer_instance

def fresh : List Cell :=
  [(0, 45598, .plus), (45619, 76565, .same), (76578, 99768, .plus),
   (99780, 113787, .same), (113796, 127044, .minus), (127053, 146049, .same),
   (146057, 166592, .minus), (166600, 187313, .same), (187322, 213130, .minus),
   (213139, 232275, .same), (232282, 250014, .minus), (250020, 265422, .same),
   (265428, 275641, .minus), (275647, 286000, .same), (286006, 302170, .plus),
   (302176, 321672, .same), (321680, 345008, .plus), (345023, 355018, .same),
   (355021, 540000, .skip)]

def afterTwo : List Cell :=
  [(0, 200367, .skip), (200373, 205911, .same), (205924, 218384, .plus),
   (218391, 228362, .same), (228368, 236368, .plus), (236375, 241384, .same),
   (241390, 246251, .minus), (246257, 253448, .same), (253454, 261542, .minus),
   (261548, 270067, .same), (270073, 281256, .minus), (281263, 290009, .same),
   (290015, 298506, .minus), (298512, 306223, .same), (306230, 311530, .minus),
   (311536, 317078, .same), (317086, 326130, .plus), (326138, 337977, .same),
   (337988, 355018, .plus), (355021, 540000, .skip)]

def afterFour : List Cell :=
  [(0, 200367, .skip), (200373, 209737, .plus), (209746, 216049, .same),
   (216057, 220768, .plus), (220775, 223619, .same), (223626, 226318, .minus),
   (226325, 230196, .same), (230202, 234404, .minus), (234411, 238676, .same),
   (238682, 244048, .minus), (244055, 248079, .same), (248085, 251858, .minus),
   (251864, 255182, .same), (255188, 257410, .minus), (257416, 259691, .same),
   (259698, 263301, .plus), (263308, 267748, .same), (267754, 273228, .plus),
   (273236, 275641, .same), (275647, 425932, .skip), (425936, 427836, .same),
   (427843, 432114, .plus), (432119, 435530, .same), (435535, 438267, .plus),
   (438272, 439981, .same), (439986, 441643, .minus), (441648, 444099, .same),
   (444104, 446859, .minus), (446863, 449763, .same), (449768, 453573, .minus),
   (453578, 456552, .same), (456556, 459443, .minus), (459447, 462067, .same),
   (462072, 463872, .minus), (463877, 465759, .same), (465764, 468837, .plus),
   (468842, 472867, .same), (472873, 478666, .plus), (478669, 540000, .skip)]

set_option maxRecDepth 16000
set_option maxHeartbeats 5000000

theorem fresh_cells :
    ordered 0 fresh = true ∧ fresh.all (certified 0) = true ∧
    contrastBounds fresh 579 590 := by decide

theorem two_step_cells :
    ordered 0 afterTwo = true ∧ afterTwo.all (certified 2) = true ∧
    contrastBounds afterTwo 548 566 := by decide

theorem four_step_cells :
    ordered 0 afterFour = true ∧ afterFour.all (certified 4) = true ∧
    contrastBounds afterFour 596 633 := by decide

#print axioms fresh_cells
#print axioms two_step_cells
#print axioms four_step_cells

namespace FourPositive

/-! A separate certificate on the entire parameter strip [1.539361,1.539488].
    Time zero below is n-12. An index of j always means 2j quadratic steps.
    Clipping at zero keeps an outer bound for an imposed strict sign. -/

def one (x : Box) : Box := image 1539361000000 1539488000000 x
def pair (x : Box) : Box := one (one x)

def pairs : Nat → Box → Box
  | 0, x => x
  | j + 1, x => pair (pairs j x)

/-- Advance one pair at a time, retaining only the nonnegative part at
    intermediate times. The final image is left unclipped to test its sign. -/
def throughPositive : Nat → Box → Box
  | 0, x => pair x
  | j + 1, x =>
    let prev := throughPositive j x
    pair (max 0 prev.1, max 0 prev.2)

/-- From any allowed input the first pair has upper endpoint below .533.
    If it is nonnegative, clipping at n-8, n-6 and n-4 forces n-2 negative. -/
theorem first_pair_negative :
    pair (-540000000000, 540000000000) = (-539488000000, 532503750339) ∧
    throughPositive 3 (0, 533000000000) = (-539488000000, -181656837356) := by
  decide

/-- For magnitudes at least .011, keep the negative part of the first
    image and impose the four positive signs. Time n+2 is then positive. -/
theorem outer_exclusion :
    let first := pair (11000000000, 540000000000)
    let atN := throughPositive 4 (first.1, 0)
    first = (-538914555087, 532503750339) ∧
    atN = (-539488000000, -359996692014) ∧
    pair atN = (13489590346, 531059014212) := by
  decide

/-- On the whole remaining interval the four intermediate signs are
    positive and the sixth future step is positive, excluding E_minus. -/
theorem inner_support :
    let x : Box := (0, 11000000000)
    pairs 1 x = (-539488000000, -538787555090) ∧
    pairs 2 x = (528979511864, 531059014212) ∧
    pairs 3 x = (501123396072, 507156256322) ∧
    pairs 4 x = (420699103965, 438356618836) ∧
    pairs 5 x = (185099913582, 236683650277) ∧
    pairs 6 x = (-381380374664, -285298484389) ∧
    pairs 9 x = (105691340998, 531059014212) := by
  decide

/-- On the inner core all four past signs and both conditioning symbols
    are forced. The two endpoint computations also bound time n directly. -/
theorem conditioning_core :
    pairs 7 (0, 8000000000) = (-177871469250, -15084521265) ∧
    pairs 6 (0, 0) = (-310374771849, -285298484389) ∧
    pairs 6 (11000000000, 11000000000) = (-381380374664, -359996692014) := by
  decide

/-- With only the last three positive signs a complete interval realizes
    E_minus: time n+6 is negative while n+12 is positive. -/
theorem three_positive_counterexample :
    let x : Box := (368780000000, 368783000000)
    pairs 2 x = (-532785143491, -532611896291) ∧
    pairs 3 x = (511473248699, 512068684597) ∧
    pairs 4 x = (450769049307, 452599349157) ∧
    pairs 5 x = (272958711503, 278448600167) ∧
    pairs 6 x = (-206603986298, -193810080061) ∧
    pairs 7 x = (-366602513267, -343695159808) ∧
    pairs 9 x = (-539488000000, -534590442920) ∧
    pairs 12 x = (320714630205, 438356618836) := by
  decide

#print axioms first_pair_negative
#print axioms outer_exclusion
#print axioms inner_support
#print axioms conditioning_core
#print axioms three_positive_counterexample

end FourPositive
end PrimeSieve.DrivenConditionalMass
