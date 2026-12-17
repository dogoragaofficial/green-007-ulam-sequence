import MassDefs

/- GREEN-007 / Study 04. Independent specifications of the six density
   implications. Comparator input only, excluded from all proof imports. -/
namespace Green007.Gaps.Forcing

theorem massSplit :
    ∀ (u : Nat → Nat) (P Q R : Nat → Prop) (L X T V n : Nat),
      (∀ m : Nat, P m → L < gap u m → Q m ∨ R m) →
      mass u P X (L+T+V) n ≤ mass u Q X T n + mass u R X V n := by sorry

theorem heavySplit :
    ∀ (u : Nat → Nat) (P Q R : Nat → Prop) (L : Nat), Heavy u P →
      (∀ m : Nat, P m → L < gap u m → Q m ∨ R m) →
      Heavy u Q ∨ Heavy u R := by sorry

theorem heavyOfFailure :
    ∀ (u : Nat → Nat), Greedy u → ¬ Green007.positiveLowerDensity →
      Heavy u (fun _ => True) := by sorry

theorem heavyProbe :
    ∀ (u : Nat → Nat), Greedy u → ∀ (P : Nat → Prop) (k : Nat), Heavy u P →
      ∃ v : Nat, k < v ∧ U v ∧ Heavy u (fun m => P m ∧ Works u v m) := by sorry

theorem persistentProbes :
    ∀ (u : Nat → Nat), Greedy u → ¬ Green007.positiveLowerDensity →
      ∃ f : Nat → Nat, Persistent u f := by sorry

theorem lowerOfNoPersistence :
    ∀ (u : Nat → Nat), Greedy u → (¬ ∃ f : Nat → Nat, Persistent u f) →
      Green007.positiveLowerDensity := by sorry

end Green007.Gaps.Forcing
