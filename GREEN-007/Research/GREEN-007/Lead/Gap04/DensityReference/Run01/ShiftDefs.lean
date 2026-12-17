import ForceDefs
namespace Green007.Gaps.Forcing

def Link (p r : Nat) : Prop := 0 < r ∧ r < p ∧ U r ∧ U (p-r)
def Hit (p r v : Nat) : Prop := Link p r ∧ U (r+v)
def On (k h v : Nat) : Prop := k < v ∧ v ≤ h ∧ U v
def Independent (k h : Nat) (R : Nat → Prop) : Prop :=
  ∀ v w, On k h v → On k h w → v < w → U (w-v) → R v → R w → False
def Split (k h : Nat) : Prop :=
  ∃ R B, Independent k h R ∧ Independent k h B ∧ ∀ v, On k h v → R v ∨ B v
def Large (h b : Nat) : Prop := b = 0 ∨ h < b
def Escape (k h p a b : Nat) : Prop :=
  ∃ v, On k h v ∧ ¬ Hit p a v ∧ ¬ Hit p b v
def UnboundedGaps (u : Nat → Nat) : Prop := ∀ n : Nat, ∃ m : Nat, n < gap u m
def Many (P : Nat → Prop) (n k h : Nat) : Prop :=
  ∃ f : Nat → Nat, (∀ i j, i < j → j < n → f i < f j) ∧
    ∀ i, i < n → k < f i ∧ f i ≤ h ∧ P (f i)
end Green007.Gaps.Forcing
