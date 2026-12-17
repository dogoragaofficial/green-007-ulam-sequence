import Green007
import IndependentRule

/- Comparator specification only. No proof file may depend on this module. -/
open Green007Review

namespace Green007.Proofs

theorem pairShift : ∀ (u : Nat → Nat) (n x : Nat),
    UniqueIndexSum u n x ↔ OnePair (fun k => u (k + 1)) n x := by sorry

theorem greedyShift : ∀ (u : Nat → Nat),
    Greedy u ↔ IsUlam (fun k => u (k + 1)) := by sorry

theorem exactImage : ∀ (v : Nat → Nat),
    IsUlam v ↔ ∃ u : Nat → Nat, Greedy u ∧ (fun k => u (k + 1)) = v := by sorry

theorem uniquePositive : ∀ (u v : Nat → Nat), Greedy u → Greedy v →
    ∀ i : Nat, 1 ≤ i → u i = v i := by sorry

end Green007.Proofs
