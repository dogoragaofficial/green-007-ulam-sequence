import ForceDefs

/- GREEN-007 / Gap03. Only independent comparator specifications.
   The ten unproved targets here must stay outside the proof closure. -/
namespace Green007.Gaps.Forcing

theorem «prefix» :
    ∀ i : Nat, i ≤ 154 → (U i ↔ i ∈ prefixList) := by sorry

theorem forcedAlternative :
    ∀ (u : Nat → Nat), Greedy u → ∀ m v : Nat, 0 < v → v < gap u m → U v →
      ∃ s t : Nat, s < t ∧ Edge (u (m+2)) v s t := by sorry

theorem mixedHoles :
    ∀ (u : Nat → Nat), Greedy u → ∀ m v s t : Nat,
      0 < v → v < gap u m → Edge (u (m+2)) v s t →
      ¬ U (u (m+2)-s) → ¬ U (u (m+3)-t) →
      let p := u (m+2)
      let z := u (m+3)
      let x := p-s
      let y := z-t
      0 < x ∧ 0 < y ∧ p < x+y ∧ x+y < z ∧ x+y+v = z ∧
        ¬ U x ∧ ¬ U y ∧ ¬ U (x+y) := by sorry

theorem mixedInjective :
    ∀ (u : Nat → Nat), Greedy u → ∀ m v s t i w a b : Nat,
      0 < v → v < gap u m → Edge (u (m+2)) v s t →
      0 < w → w < gap u i → Edge (u (i+2)) w a b →
      u (m+2)-s = u (i+2)-a → u (m+3)-t = u (i+3)-b →
      m = i ∧ v = w ∧ s = a ∧ t = b := by sorry

theorem translateFree :
    ∀ a h : Nat, h < a → U a → Free (fun v => U (a+v)) h := by sorry

theorem coverGap :
    ∀ (u : Nat → Nat), Greedy u → ∀ m h : Nat, 1 ≤ h → h < gap u m →
      Covered (Good (u (m+2)) (u (m+3))) h := by sorry

theorem twoProbes :
    ∀ P : Nat → Prop, Covered P 57 → Two P 57 := by sorry

theorem fourProbes :
    ∀ P : Nat → Prop, Covered P 77 → Four P 77 := by sorry

theorem twoRows :
    ∀ (u : Nat → Nat), Greedy u → ∀ m : Nat, 57 < gap u m →
      Two (Good (u (m+2)) (u (m+3))) 57 := by sorry

theorem fourRows :
    ∀ (u : Nat → Nat), Greedy u → ∀ m : Nat, 77 < gap u m →
      Four (Good (u (m+2)) (u (m+3))) 77 := by sorry

end Green007.Gaps.Forcing
