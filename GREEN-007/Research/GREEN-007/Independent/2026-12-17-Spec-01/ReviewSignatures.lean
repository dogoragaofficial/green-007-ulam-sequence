/-
GREEN-007, 17 December 2026. Comparison questions only. No theorems.
Not for import into a project solution or reference. These are candidate
interfaces for the reviewers, not assumptions or a new claim inventory.
-/
import Green007
import IndependentRule

namespace Review007
open Green007 Green007Review

def tailSeq (u : Nat → Nat) (k : Nat) : Nat := u (k + 1)

/-- Missing uniqueness on the actual domain. Use with E1. -/
def uniquePositive : Prop :=
  ∀ u v : Nat → Nat, Greedy u → Greedy v → ∀ i : Nat, 1 ≤ i → u i = v i

/-- Identify the two predicates for each representative, including arbitrary u 0. -/
def greedyShift : Prop :=
  ∀ u : Nat → Nat, Greedy u ↔ IsUlam (tailSeq u)

/-- Another way to specify the domain match, covering all reference sequences. -/
def exactImage : Prop :=
  ∀ v : Nat → Nat, IsUlam v ↔ ∃ u : Nat → Nat, Greedy u ∧ tailSeq u = v

/-- Optional pair-level comparison to locate an indexing mismatch. -/
def pairShift : Prop :=
  ∀ (u : Nat → Nat) (n x : Nat), UniqueIndexSum u n x ↔ OnePair (tailSeq u) n x

/-- Optional direct cardinality interface for claims stated using indices. -/
def indexCard : Prop :=
  ∀ u : Nat → Nat, Greedy u → ∀ N : Nat,
    ∃ l : List Nat, l.Nodup ∧ (∀ i : Nat, i ∈ l ↔ 1 ≤ i ∧ u i ≤ N) ∧ l.length = A N

/-- Optional direct cardinality interface for claims stated using values. -/
def valueCard : Prop :=
  ∀ u : Nat → Nat, Greedy u → ∀ N : Nat,
    ∃ l : List Nat, l.Nodup ∧
      (∀ x : Nat, x ∈ l ↔ 1 ≤ x ∧ x ≤ N ∧ ∃ i : Nat, 1 ≤ i ∧ u i = x) ∧
      l.length = A N

/-- Optional endpoint diagnostic only. This does not express a real-limit bridge. -/
def rationalEndpoint : Prop :=
  ∀ t : Rat, RealCut (fun a => a < t) ∧
    ∀ b : Rat, Above (fun a => a < t) b ↔ t < b

end Review007

#print Review007.tailSeq
#print Review007.uniquePositive
#print Review007.greedyShift
#print Review007.exactImage
#print Review007.pairShift
#print Review007.indexCard
#print Review007.valueCard
#print Review007.rationalEndpoint
#print axioms Review007.tailSeq
#print axioms Review007.uniquePositive
#print axioms Review007.greedyShift
#print axioms Review007.exactImage
#print axioms Review007.pairShift
#print axioms Review007.indexCard
#print axioms Review007.valueCard
#print axioms Review007.rationalEndpoint
