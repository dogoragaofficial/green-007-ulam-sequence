import ShiftDefs

/- GREEN-007 / Study 04. Independent comparator-only statements.
   These eight specifications have no proofs here. -/
namespace Green007.Gaps.Forcing

theorem coverTwo :
    ∀ (u : Nat → Nat), Greedy u →
    ∀ (m h : Nat), 0 < h → h < gap u m →
    ∃ a b e : Nat, Large h b ∧
      ∀ v : Nat, On 0 h v →
        Good (u (m+2)) (u (m+3)) v ∨ v = e ∨
        Hit (u (m+2)) a v ∨ Hit (u (m+2)) b v := by sorry

theorem hitIndependent :
    ∀ p r k h : Nat, Large h r → Independent k h (Hit p r) := by sorry

theorem oddObstruction :
    ∀ k v w p a b : Nat, k < v → v < w →
      U v → U w → U (w-v) → k < a → k < b →
      Hit p a v → Hit p b w → U p → ¬ Split k (p+w) := by sorry

theorem fixedEscape :
    ∀ (u : Nat → Nat), Greedy u → UnboundedGaps u →
    ∀ k a : Nat, ∃ h : Nat, k < h ∧ a < h ∧
      ∀ m : Nat, h < gap u m →
      ∀ b : Nat, Large h b → Escape k h (u (m+2)) a b := by sorry

theorem uniformEscape :
    ∀ (u : Nat → Nat), Greedy u →
    ∀ k : Nat, ∃ h : Nat, k < h ∧
      ∀ m : Nat, h < gap u m →
      ∀ a b : Nat, Large h b → Escape k h (u (m+2)) a b := by sorry

theorem goodTail :
    ∀ (u : Nat → Nat), Greedy u →
    ∀ k : Nat, ∃ h : Nat, k < h ∧
      ∀ m : Nat, h < gap u m →
      ∃ v : Nat, k < v ∧ v ≤ h ∧ Good (u (m+2)) (u (m+3)) v := by sorry

theorem manyGood :
    ∀ (u : Nat → Nat), Greedy u →
    ∀ n k : Nat, ∃ h : Nat, k < h ∧
      ∀ m : Nat, h < gap u m →
      Many (Good (u (m+2)) (u (m+3))) n k h := by sorry

theorem manyPairs :
    ∀ (u : Nat → Nat), Greedy u →
    ∀ n k : Nat, ∃ h : Nat, k < h ∧
      ∀ m : Nat, h < gap u m →
      let p := u (m+2)
      let z := u (m+3)
      ∃ f s t x y : Nat → Nat,
        (∀ i j : Nat, i < j → j < n →
          f i < f j ∧ x j + y j < x i + y i ∧ (x i ≠ x j ∨ y i ≠ y j)) ∧
        ∀ i : Nat, i < n →
          k < f i ∧ f i ≤ h ∧ U (f i) ∧ Edge p (f i) (s i) (t i) ∧
          x i = p - s i ∧ y i = z - t i ∧ 0 < x i ∧ 0 < y i ∧
          ¬ U (x i) ∧ ¬ U (y i) ∧ p < x i + y i ∧ x i + y i < z ∧
          ¬ U (x i + y i) ∧ x i + y i + f i = z := by sorry

end Green007.Gaps.Forcing
