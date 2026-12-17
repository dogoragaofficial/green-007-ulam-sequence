import ForceDefs
import Construction
namespace Green007.Gaps.Forcing
set_option maxHeartbeats 900000 in
set_option maxRecDepth 8192 in
theorem «prefix» : ∀ i : Nat, i ≤ 154 → (U i ↔ i ∈ prefixList) := by
  have check : ((List.range 155).filter (bitAt (table 154))) = prefixList := by
    decide +kernel
  intro i hi
  rw [← check, List.mem_filter, Proofs.prefixStable 154 i hi]
  have h : i ∈ List.range 155 := List.mem_range.mpr (by omega)
  exact ⟨fun v => ⟨h,v⟩,fun v => v.2⟩
end Green007.Gaps.Forcing
