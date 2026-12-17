import Init
namespace Green007

/-- The extra domain bounds specify a positive denominator and a band containing the
    closed middle third. The split itself needs less. -/
theorem phaseSplit (a b p d h : Nat) (_hd : 0 < d) (hw : d < 4*h) (_ht : 3*h ≤ d)
    (ha : h ≤ a*p%d ∧ a*p%d + h ≤ d)
    (hb : h ≤ b*p%d ∧ b*p%d + h ≤ d)
    (hc : h ≤ (a+b)*p%d ∧ (a+b)*p%d + h ≤ d) :
    (a*p%d + 2*h ≤ d ∧ b*p%d + 2*h ≤ d ∧ 2*h ≤ (a+b)*p%d ∧
        a*p%d + b*p%d = (a+b)*p%d) ∨
    (2*h ≤ a*p%d ∧ 2*h ≤ b*p%d ∧ (a+b)*p%d + 2*h ≤ d ∧
        a*p%d + b*p%d = (a+b)*p%d + d) := by
  have eq : (a+b)*p%d = (a*p%d + b*p%d)%d := by
    rw [Nat.add_mul, Nat.add_mod (a*p) (b*p)]
  by_cases small : a*p%d + b*p%d < d
  · rw [Nat.mod_eq_of_lt small] at eq
    left
    omega
  · have le : d ≤ a*p%d + b*p%d := by omega
    have once : a*p%d + b*p%d - d < d := by omega
    rw [Nat.mod_eq_sub_mod le, Nat.mod_eq_of_lt once] at eq
    right
    omega

theorem interiorPairs (U : Nat → Prop) (K N p d h : Nat)
    (hd : 0 < d) (hw : d < 4*h) (ht : 3*h ≤ d)
    (band : ∀ t : Nat, K < t → t ≤ N → U t → h ≤ t*p%d ∧ t*p%d + h ≤ d)
    (x : Nat) (hx : x ≤ N) (hlo : d < x*p%d + 2*h) (hhi : x*p%d < 2*h)
    (a b : Nat) :
    (0 < a ∧ a < b ∧ U a ∧ U b ∧ a+b=x) ↔
    ((0 < a ∧ a < b ∧ U a ∧ U b ∧ a+b=x) ∧ a ≤ K) := by
  constructor
  · intro pair
    refine ⟨pair, ?_⟩
    obtain ⟨_, hab, ha, hb, rfl⟩ := pair
    by_cases hK : a ≤ K
    · exact hK
    have A := band a (by omega) (by omega) ha
    have B := band b (by omega) (by omega) hb
    have split := phaseSplit a b p d h hd hw ht A B (by omega)
    omega
  · exact fun both => both.1

#print axioms Green007.phaseSplit
#print axioms Green007.interiorPairs
end Green007
