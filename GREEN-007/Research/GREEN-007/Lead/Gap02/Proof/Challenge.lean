import GapDefs

/- GREEN-007 / Gap02. Independent comparator reference only.
   These five unproved targets must stay outside the solution's import closure. -/

namespace Green007.Gaps

theorem gapHalf :
    ∀ (u : Nat → Nat), Greedy u → ∀ m : Nat,
      2 * gap u m < u (m+3) := by sorry

theorem layer :
    ∀ (u : Nat → Nat) (X t n : Nat),
      charge u X t n ≤ charge u X (2*t) n + t * events u X t n := by sorry

theorem budgetOfDirect :
    ∀ (u : Nat → Nat), Greedy u → ∀ k J : Nat,
      Direct u k J → Budget u (2^k) J := by sorry

theorem lowerOfBudget :
    ∀ (u : Nat → Nat), Greedy u → ∀ T J : Nat,
      Budget u T J → Green007.positiveLowerDensity := by sorry

theorem lowerOfDirect :
    ∀ (u : Nat → Nat), Greedy u → ∀ k J : Nat,
      Direct u k J → Green007.positiveLowerDensity := by sorry

end Green007.Gaps
