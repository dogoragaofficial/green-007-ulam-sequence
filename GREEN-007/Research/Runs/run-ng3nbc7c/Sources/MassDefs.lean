import ShiftDefs
namespace Green007.Gaps.Forcing
open Classical in
noncomputable def mass (u : Nat → Nat) (P : Nat → Prop) (X T : Nat) : Nat → Nat
  | 0 => 0
  | m+1 => mass u P X T m + (if P m ∧ X ≤ u (m+3) ∧ u (m+3) < 2*X
      then gap u m - T else 0)

def Heavy (u : Nat → Nat) (P : Nat → Prop) : Prop :=
  ∃ d : Nat, 0 < d ∧ ∀ T J : Nat, ∃ j n : Nat, J ≤ j ∧ 2^j < d * mass u P (2^j) T n

def Works (u : Nat → Nat) (v m : Nat) : Prop := Good (u (m+2)) (u (m+3)) v

def Shared (u f : Nat → Nat) (l m : Nat) : Prop :=
  ∀ i, i < l → Works u (f i) m

def Persistent (u f : Nat → Nat) : Prop :=
  (∀ i, U (f i)) ∧ (∀ i j, i < j → f i < f j) ∧ ∀ l, Heavy u (Shared u f l)
end Green007.Gaps.Forcing
