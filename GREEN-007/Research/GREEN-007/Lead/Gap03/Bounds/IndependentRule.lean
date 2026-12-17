/-
GREEN-007, 2026-12-17. Independent AI comparison specification only.
Lean 4 core. No proof, no import of a project module, no approval.
Position k corresponds to Green's u_(k+1). The prefix has length n.
-/
import Init

namespace Green007Review

def Represents (u : Nat → Nat) (n x : Nat) (p : Nat × Nat) : Prop :=
  p.1 < p.2 ∧ p.2 < n ∧ u p.1 + u p.2 = x

def OnePair (u : Nat → Nat) (n x : Nat) : Prop :=
  ∃ p : Nat × Nat, Represents u n x p ∧
    ∀ q : Nat × Nat, Represents u n x q → q = p

def Eligible (u : Nat → Nat) (k x : Nat) : Prop :=
  u (k + 1) < x ∧ OnePair u (k + 2) x

def IsUlam (u : Nat → Nat) : Prop :=
  u 0 = 1 ∧ u 1 = 2 ∧
  ∀ k : Nat, Eligible u k (u (k + 2)) ∧
    ∀ x : Nat, Eligible u k x → u (k + 2) ≤ x

/-- Acceptance obligations, not assumptions supplied to a solver. -/
def Canonical : Prop :=
  ∃ u : Nat → Nat, IsUlam u ∧ ∀ v : Nat → Nat, IsUlam v → v = u

/-- A nonempty scope for a proposed property P of the sequence. -/
def Scoped (P : (Nat → Nat) → Prop) : Prop :=
  Canonical ∧ ∀ u : Nat → Nat, IsUlam u → P u

end Green007Review
