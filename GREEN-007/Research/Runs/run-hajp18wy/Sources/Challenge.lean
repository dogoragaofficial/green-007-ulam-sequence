import Green007

/- GREEN-007 / Correspondence01 / Counting
   Independent comparator specification only. The four placeholders are
   intentional targets. This module must never enter a proof dependency. -/

namespace Green007.Proofs

theorem greedyToValues : Obligations.greedyToValues := by sorry

theorem countCorrespondence : Obligations.countCorrespondence := by sorry

theorem indexCard :
    ∀ u : Nat → Nat, Greedy u → ∀ N : Nat, ∃ l : List Nat,
      l.Nodup ∧ (∀ i : Nat, i ∈ l ↔ 1 ≤ i ∧ u i ≤ N) ∧ l.length = A N := by sorry

theorem valueCard :
    ∀ u : Nat → Nat, Greedy u → ∀ N : Nat, ∃ l : List Nat,
      l.Nodup ∧ (∀ x : Nat, x ∈ l ↔ 1 ≤ x ∧ x ≤ N ∧ ∃ i : Nat, 1 ≤ i ∧ u i = x) ∧
        l.length = A N := by sorry

end Green007.Proofs
