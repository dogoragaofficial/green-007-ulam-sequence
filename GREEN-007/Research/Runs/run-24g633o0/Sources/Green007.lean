import Init

/- GREEN-007, proposed definitions only. Nothing here asserts an answer.
   Sources for the wording: Green, 100 Open Problems, no. 7, and UM7.
   Strict advancement and two density readings follow the project brief. -/

namespace Green007

/- Value recursion. Entry zero is unused and set to false. -/

def bitAt (t : Array Bool) (x : Nat) : Bool :=
  t[x]?.getD false

/-- Count by the smaller summand, testing both members of each candidate pair. -/
def repCount (s : Nat → Bool) (x : Nat) : Nat :=
  ((List.range x).filter fun a =>
    decide (0 < a ∧ a < x - a) && s a && s (x - a)).length

/-- At step x inspect only the table already built through x - 1. -/
def table : Nat → Array Bool
  | 0 => #[false]
  | n + 1 =>
    let t := table n
    let x := n + 1
    t.push (x == 1 || x == 2 || repCount (bitAt t) x == 1)

def ulam (x : Nat) : Bool := bitAt (table x) x

/-- Count on {1,...,N}, with an empty range for N = 0. -/
def countUpTo (s : Nat → Bool) (N : Nat) : Nat :=
  ((List.range N).filter fun i => s (i + 1)).length

def A : Nat → Nat := countUpTo ulam

/- One-based greedy specification. u 0 is intentionally unconstrained. -/

def Increasing (u : Nat → Nat) : Prop :=
  ∀ i j : Nat, 1 ≤ i → i < j → u i < u j

def IndexPair (u : Nat → Nat) (n x i j : Nat) : Prop :=
  1 ≤ i ∧ i < j ∧ j ≤ n ∧ u i + u j = x

def UniqueIndexSum (u : Nat → Nat) (n x : Nat) : Prop :=
  ∃ i j : Nat, IndexPair u n x i j ∧
    ∀ k l : Nat, IndexPair u n x k l → k = i ∧ l = j

def Greedy (u : Nat → Nat) : Prop :=
  u 1 = 1 ∧ u 2 = 2 ∧ Increasing u ∧
  ∀ n : Nat, 2 ≤ n →
    UniqueIndexSum u n (u (n + 1)) ∧
    ∀ x : Nat, u n < x → x < u (n + 1) → ¬ UniqueIndexSum u n x

def Enumerates (u : Nat → Nat) : Prop :=
  ∀ x : Nat, ulam x = true ↔ ∃ i : Nat, 1 ≤ i ∧ u i = x

/- Exact density language. A real d is represented by its strict rational lower cut.
   C is the counting function. Every threshold below is positive. -/

def PositiveLower (C : Nat → Nat) : Prop :=
  ∃ q N₀ : Nat, 0 < q ∧ 0 < N₀ ∧ ∀ N : Nat, N₀ ≤ N → N ≤ q * C N

def RealCut (d : Rat → Prop) : Prop :=
  (∃ r : Rat, d r) ∧ (∃ r : Rat, ¬ d r) ∧
  (∀ a b : Rat, a < b → d b → d a) ∧
  (∀ a : Rat, d a → ∃ b : Rat, a < b ∧ d b)

/-- A strict upper bound, even if the cut has a rational endpoint. -/
def Above (d : Rat → Prop) (b : Rat) : Prop :=
  ∃ r : Rat, ¬ d r ∧ r < b

def ratio (C : Nat → Nat) (N : Nat) : Rat :=
  (C N : Rat) / (N : Rat)

/-- Every open rational interval containing d eventually contains every ratio. -/
def Converges (C : Nat → Nat) (d : Rat → Prop) : Prop :=
  ∀ a b : Rat, d a → Above d b →
    ∃ N₀ : Nat, 0 < N₀ ∧ ∀ N : Nat, N₀ ≤ N → a < ratio C N ∧ ratio C N < b

def PositiveNatural (C : Nat → Nat) : Prop :=
  ∃ d : Rat → Prop, RealCut d ∧ d 0 ∧ Converges C d

/-- L. Is there a uniform positive lower bound on the tail? -/
def positiveLowerDensity : Prop := PositiveLower A

/-- D. Is there a strictly positive real limit? -/
def positiveNaturalDensity : Prop := PositiveNatural A

/- Review and proof obligations, all propositions only. -/

def ValuePair (s : Nat → Bool) (x a b : Nat) : Prop :=
  0 < a ∧ a < b ∧ s a = true ∧ s b = true ∧ a + b = x

def UniqueValueSum (s : Nat → Bool) (x : Nat) : Prop :=
  ∃ a b : Nat, ValuePair s x a b ∧
    ∀ c e : Nat, ValuePair s x c e → c = a ∧ e = b

namespace Obligations

def tableSize : Prop :=
  ∀ N : Nat, (table N).size = N + 1

def prefixStable : Prop :=
  ∀ N x : Nat, x ≤ N → bitAt (table N) x = ulam x

def oneRepresentation : Prop :=
  ∀ (s : Nat → Bool) (x : Nat), repCount s x = 1 ↔ UniqueValueSum s x

def valueRule : Prop :=
  ∀ x : Nat, ulam x = true ↔ x = 1 ∨ x = 2 ∨ (2 < x ∧ UniqueValueSum ulam x)

def greedyExists : Prop :=
  ∃ u : Nat → Nat, Greedy u

def unbounded : Prop :=
  ∀ B : Nat, ∃ x : Nat, B < x ∧ ulam x = true

def greedyToValues : Prop :=
  ∀ u : Nat → Nat, Greedy u → Enumerates u

def valuesToGreedy : Prop :=
  ∀ u : Nat → Nat, Increasing u → Enumerates u → Greedy u

def countCorrespondence : Prop :=
  ∀ u : Nat → Nat, Greedy u → ∀ N i : Nat, 1 ≤ i → (i ≤ A N ↔ u i ≤ N)

def naturalImpliesLower : Prop :=
  ∀ s : Nat → Bool, PositiveNatural (countUpTo s) → PositiveLower (countUpTo s)

/-- Ask about general sets here. This does not posit oscillation for Ulam numbers. -/
def lowerWithoutLimit : Prop :=
  ∃ s : Nat → Bool, PositiveLower (countUpTo s) ∧
    ¬ ∃ d : Rat → Prop, RealCut d ∧ Converges (countUpTo s) d

/-- One-sided strict difference < 1/k tested for every ordered pair M,N. -/
def RatioCauchy (C : Nat → Nat) : Prop :=
  ∀ k : Nat, 0 < k → ∃ N₀ : Nat, 0 < N₀ ∧
    ∀ M N : Nat, N₀ ≤ M → N₀ ≤ N →
      k * C M * N < k * C N * M + M * N

def naturalCriterion : Prop :=
  ∀ s : Nat → Bool, PositiveNatural (countUpTo s) ↔
    PositiveLower (countUpTo s) ∧ RatioCauchy (countUpTo s)

end Obligations
end Green007
