import Splitting
namespace Green007.Gaps.Forcing
example : ∀ (u : Nat → Nat) (P Q R : Nat → Prop) (L X T V n : Nat),
    (∀ m, P m → L < gap u m → Q m ∨ R m) →
    mass u P X (L+T+V) n ≤ mass u Q X T n + mass u R X V n := massSplit
example : ∀ (u : Nat → Nat) (P Q R : Nat → Prop) (L : Nat), Heavy u P →
    (∀ m, P m → L < gap u m → Q m ∨ R m) → Heavy u Q ∨ Heavy u R := heavySplit
#print axioms massSplit
#print axioms heavySplit
end Green007.Gaps.Forcing
