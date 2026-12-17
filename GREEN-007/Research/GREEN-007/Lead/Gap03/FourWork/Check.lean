import Prefix
open Green007.Gaps.Forcing
#check «prefix»
#synth Decidable (∀ a : Fin 78, a.val ∈ prefixList → a.val ∈ prefixList)
#check Nat.not_le.mpr
#check not_or.mp
