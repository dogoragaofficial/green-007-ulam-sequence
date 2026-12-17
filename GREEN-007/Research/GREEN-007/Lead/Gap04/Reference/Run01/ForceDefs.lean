import GapDefs
namespace Green007.Gaps.Forcing
def U (v : Nat) : Prop := ulam v = true
def prefixList : List Nat := [1,2,3,4,6,8,11,13,16,18,26,28,36,38,47,48,53,57,62,69,72,77,82,87,97,99,102,106,114,126,131,138,145,148]
def Edge (p v s t : Nat) : Prop :=
  v < s ∧ s < p ∧ v < t ∧ t < p ∧ s ≠ t ∧ U s ∧ U t ∧ s+t = p+v
def Good (p z v : Nat) : Prop :=
  U v ∧ 0 < v ∧ p+v < z ∧ ∃ s t : Nat, Edge p v s t ∧ ¬ U (p-s) ∧ ¬ U (z-t)
def Free (R : Nat → Prop) (h : Nat) : Prop :=
  ∀ v w : Nat, 0 < v → v < w → w ≤ h → U v → U w → U (w-v) → R v → R w → False
def Covered (P : Nat → Prop) (h : Nat) : Prop :=
  ∃ R B : Nat → Prop, Free B h ∧
   (Free R h ∨ ∃ a : Nat, 0 < a ∧ a ≤ h ∧ U a ∧ ∀ v, R v → U (a+v)) ∧
   ∀ v : Nat, 0 < v → v ≤ h → U v → P v ∨ R v ∨ B v
def Two (P : Nat → Prop) (h : Nat) : Prop :=
  ∃ a b : Nat, 0 < a ∧ a < b ∧ b ≤ h ∧ P a ∧ P b
def Four (P : Nat → Prop) (h : Nat) : Prop :=
  ∃ a b c d : Nat, 0 < a ∧ a < b ∧ b < c ∧ c < d ∧ d ≤ h ∧ P a ∧ P b ∧ P c ∧ P d
end Green007.Gaps.Forcing
