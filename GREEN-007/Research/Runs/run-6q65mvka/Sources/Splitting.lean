import MassDefs

namespace Green007.Gaps.Forcing

theorem massSplit :
    ∀ (u : Nat → Nat) (P Q R : Nat → Prop) (L X T V n : Nat),
      (∀ m, P m → L < gap u m → Q m ∨ R m) →
      mass u P X (L+T+V) n ≤ mass u Q X T n + mass u R X V n := by
  intro u P Q R L X T V n cover
  induction n with
  | zero => simp [mass]
  | succ m ih =>
    rw [mass, mass, mass]
    split
    · rename_i h
      by_cases long : L < gap u m
      · rcases cover m h.1 long with q | r
        · rw [ite_eq_left (And.intro q h.2)]
          omega
        · rw [ite_eq_left (And.intro r h.2)]
          omega
      · omega
    · omega

theorem heavySplit :
    ∀ (u : Nat → Nat) (P Q R : Nat → Prop) (L : Nat), Heavy u P →
      (∀ m, P m → L < gap u m → Q m ∨ R m) → Heavy u Q ∨ Heavy u R := by
  intro u P Q R L heavy cover
  obtain ⟨d,pos,above⟩ := heavy
  by_cases hq : Heavy u Q
  · exact Or.inl hq
  right
  apply Classical.byContradiction
  intro hr
  have small (S : Nat → Prop) (light : ¬ Heavy u S) :
      ∃ T J : Nat, ∀ j n : Nat, J ≤ j → 2*d * mass u S (2^j) T n ≤ 2^j := by
    apply Classical.byContradiction
    intro bad
    apply light
    refine ⟨2*d, by omega, ?_⟩
    intro T J
    apply Classical.byContradiction
    intro low
    apply bad
    refine ⟨T,J,?_⟩
    intro j n hj
    exact Nat.le_of_not_gt (fun gt => low ⟨j,n,hj,gt⟩)
  obtain ⟨T,J₁,smallQ⟩ := small Q hq
  obtain ⟨V,J₂,smallR⟩ := small R hr
  obtain ⟨j,n,late,large⟩ := above (L+T+V) (J₁+J₂)
  have q := smallQ j n (by omega)
  have r := smallR j n (by omega)
  have bound := Nat.mul_le_mul_left d (massSplit u P Q R L (2^j) T V n cover)
  rw [Nat.mul_add] at bound
  rw [Nat.mul_assoc] at q r
  omega

end Green007.Gaps.Forcing
