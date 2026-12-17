import LocalGraph

namespace Green007.Gaps.Forcing
example : ∀ p r k h, Large h r → Independent k h (Hit p r) := hitIndependent
example : ∀ k v w p a b, k < v → v < w → U v → U w → U (w-v) → k < a → k < b →
      Hit p a v → Hit p b w → U p → ¬ Split k (p+w) := oddObstruction
#print axioms hitIndependent
#print axioms oddObstruction
end Green007.Gaps.Forcing
