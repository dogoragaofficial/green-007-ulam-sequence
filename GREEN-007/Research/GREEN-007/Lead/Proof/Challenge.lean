import Init

/- Comparator specification only. No proof module may depend on this file. -/
namespace Green007

theorem phaseSplit (a b p d h : Nat)
    (hd : 0 < d) (h4 : d < 4 * h) (h3 : 3 * h ≤ d)
    (ha : h ≤ a * p % d ∧ a * p % d + h ≤ d)
    (hb : h ≤ b * p % d ∧ b * p % d + h ≤ d)
    (hab : h ≤ (a + b) * p % d ∧ (a + b) * p % d + h ≤ d) :
    (a * p % d + 2 * h ≤ d ∧ b * p % d + 2 * h ≤ d ∧
      2 * h ≤ (a + b) * p % d ∧
      a * p % d + b * p % d = (a + b) * p % d) ∨
    (2 * h ≤ a * p % d ∧ 2 * h ≤ b * p % d ∧
      (a + b) * p % d + 2 * h ≤ d ∧
      a * p % d + b * p % d = (a + b) * p % d + d) := by
  sorry

theorem interiorPairs (U : Nat → Prop) (K N p d h : Nat)
    (hd : 0 < d) (h4 : d < 4 * h) (h3 : 3 * h ≤ d)
    (hwindow : ∀ t : Nat, K < t → t ≤ N → U t →
      h ≤ t * p % d ∧ t * p % d + h ≤ d)
    (x : Nat) (hxN : x ≤ N)
    (hxlo : d < x * p % d + 2 * h) (hxhi : x * p % d < 2 * h)
    (a b : Nat) :
    (0 < a ∧ a < b ∧ U a ∧ U b ∧ a + b = x) ↔
    (0 < a ∧ a < b ∧ U a ∧ U b ∧ a + b = x) ∧ a ≤ K := by
  sorry

end Green007
