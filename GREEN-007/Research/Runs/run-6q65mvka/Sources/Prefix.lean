import ForceDefs
import Construction
namespace Green007.Gaps.Forcing
set_option maxHeartbeats 900000 in
set_option maxRecDepth 8192 in
theorem «prefix» : ∀ i : Nat, i ≤ 154 → (U i ↔ i ∈ prefixList) := by
  let C := fun i : Nat => ((401764670067661535392867611447098716633508190 : Nat) >>> i) % 2 == 1
  have check : ((List.range 155).filter C) = prefixList := by decide +kernel
  have rule : (List.range 155).all (fun n =>
      C n == (n == 1 || n == 2 || (2 < n && repCount C n == 1))) = true := by
    decide +kernel
  have same (i : Nat) (hi : i ≤ 154) : ulam i = C i := by
    induction i using Nat.strongRecOn with
    | ind i ih =>
      have counts : repCount ulam i = repCount C i := by
        unfold repCount
        apply congrArg List.length
        apply List.filter_congr
        intro a ha
        have ai := List.mem_range.mp ha
        by_cases hp : 0 < a
        · rw [ih a ai (by omega), ih (i-a) (by omega) (by omega)]
        · simp [hp]
      have h := List.all_eq_true.mp rule i (List.mem_range.mpr (by omega))
      have c := beq_iff_eq.mp h
      apply Bool.eq_iff_iff.mpr
      rw [Proofs.valueRule, ← Proofs.oneRepresentation, counts, c]
      simp only [Bool.or_eq_true, beq_iff_eq, Bool.and_eq_true, decide_eq_true_eq, or_assoc]
  intro i hi
  rw [← check, List.mem_filter, U, same i hi]
  have h : i ∈ List.range 155 := List.mem_range.mpr (by omega)
  exact ⟨fun v => ⟨h,v⟩,fun v => v.2⟩
end Green007.Gaps.Forcing
