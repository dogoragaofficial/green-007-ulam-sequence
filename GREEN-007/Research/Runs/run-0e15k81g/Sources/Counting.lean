import Enumeration
import Indexing
namespace Green007.Proofs

/-- Use the construction in E1 locally to retain its exact range witness. -/
theorem greedyToValues : Obligations.greedyToValues := by
  intro w gw
  have exhibit : ∃ v, Increasing v ∧ Enumerates v := by
    have least (P : Nat → Prop) (h : ∃ t, P t) : ∃ m, P m ∧ ∀ t, P t → m ≤ t := by
      obtain ⟨k, hk⟩ := h
      induction k using Nat.strongRecOn with
      | ind k ih =>
        by_cases smaller : ∃ t, t < k ∧ P t
        · obtain ⟨t, ht, hP⟩ := smaller
          exact ih t ht hP
        · exact ⟨k, hk, fun t ht => Nat.le_of_not_gt fun hlt => smaller ⟨t, hlt, ht⟩⟩
    have nextExists (t : Nat) := least (fun y => t < y ∧ ulam y = true) (unbounded t)
    let next := fun t => Classical.choose (nextExists t)
    let u : Nat → Nat := Nat.rec (motive := fun _ => Nat) 0 (fun _ v => next v)
    have step (i : Nat) :
        (u i < u (i + 1) ∧ ulam (u (i + 1)) = true) ∧
          ∀ x, u i < x ∧ ulam x = true → u (i + 1) ≤ x :=
      Classical.choose_spec (nextExists (u i))
    have grows (i : Nat) : i ≤ u i := by
      induction i with
      | zero => exact Nat.zero_le _
      | succ k ih => exact Nat.lt_of_le_of_lt ih (step k).1.1
    have inc : Increasing u := by
      intro i j _ hij
      change i + 1 ≤ j at hij
      induction hij with
      | refl => exact (step i).1.1
      | @step k _ ih => exact Nat.lt_trans ih (step k).1.1
    refine ⟨u, inc, ?_⟩
    intro x
    constructor
    · intro hx
      obtain ⟨i, hi, first⟩ := least (fun j => x ≤ u j) ⟨x, grows x⟩
      cases i with
      | zero =>
        change x ≤ 0 at hi
        have := (valueRule x).mp hx
        omega
      | succ k =>
        have before : u k < x :=
          Nat.lt_of_not_ge fun h => Nat.not_succ_le_self k (first k h)
        exact ⟨k + 1, Nat.succ_pos k, Nat.le_antisymm ((step k).2 x ⟨before, hx⟩) hi⟩
    · rintro ⟨i, hi, rfl⟩
      cases i with
      | zero => exact False.elim (Nat.not_succ_le_zero 0 hi)
      | succ k => exact (step k).1.2
  obtain ⟨v,inc,enum⟩ := exhibit
  have same := uniquePositive w v gw (valuesToGreedy v inc enum)
  intro x
  rw [enum x]
  constructor
  · rintro ⟨i,hi,e⟩
    exact ⟨i,hi,(same i hi).trans e⟩
  · rintro ⟨i,hi,e⟩
    exact ⟨i,hi,(same i hi).symm.trans e⟩

theorem countCorrespondence : Obligations.countCorrespondence := by
  intro u gu N
  have inc := gu.2.2.1
  have step (n : Nat) : A (n+1) = A n + (if ulam (n+1) then 1 else 0) := by
    unfold A countUpTo
    rw [List.range_succ, List.filter_append, List.length_append]
    cases h : ulam (n+1) <;> simp [h]
  induction N with
  | zero =>
    intro i hi
    have fst := gu.1
    have z : A 0 = 0 := rfl
    by_cases h : i = 1
    · subst i
      omega
    · have hlt := inc 1 i (by decide) (by omega)
      omega
  | succ n ih =>
    rw [step n]
    by_cases hit : ulam (n+1) = true
    · rw [ite_eq_left hit]
      obtain ⟨j,hj,ej⟩ := (greedyToValues u gu (n+1)).mp hit
      have upper := ih j hj
      have index : j = A n + 1 := by
        by_cases h : j = 1
        · omega
        · have lt := inc (j-1) j (by omega) (by omega)
          have lo := ih (j-1) (by omega)
          omega
      intro i hi
      have old := ih i hi
      by_cases h : i ≤ j
      · by_cases eq : i = j
        · subst i
          omega
        · have := inc i j hi (by omega)
          omega
      · have := inc j i hj (by omega)
        omega
    · rw [ite_eq_right hit]
      intro i hi
      have ne : u i ≠ n+1 := fun e => hit ((greedyToValues u gu _).mpr ⟨i,hi,e⟩)
      have := ih i hi
      omega

theorem indexCard : ∀ u : Nat → Nat, Greedy u → ∀ N : Nat,
    ∃ l : List Nat, l.Nodup ∧ (∀ i : Nat, i ∈ l ↔ 1 ≤ i ∧ u i ≤ N) ∧ l.length = A N := by
  intro u gu N
  refine ⟨(List.range (A N)).map Nat.succ, ?_, ?_, by simp⟩
  · exact List.nodup_range.map Nat.succ (fun _ _ ne eq => ne (Nat.succ.inj eq))
  · intro i
    rw [List.mem_map]
    constructor
    · rintro ⟨j,h,rfl⟩
      exact ⟨Nat.succ_pos j, (countCorrespondence u gu N _ (Nat.succ_pos j)).mp (List.mem_range.mp h)⟩
    · rintro ⟨hi,h⟩
      have := (countCorrespondence u gu N i hi).mpr h
      exact ⟨i-1,List.mem_range.mpr (by omega),by omega⟩

theorem valueCard : ∀ u : Nat → Nat, Greedy u → ∀ N : Nat,
    ∃ l : List Nat, l.Nodup ∧
      (∀ x : Nat, x ∈ l ↔ 1 ≤ x ∧ x ≤ N ∧ ∃ i : Nat, 1 ≤ i ∧ u i = x) ∧
      l.length = A N := by
  intro u gu N
  let offsets := (List.range N).filter (fun j => ulam (j+1))
  have noDup : offsets.Nodup := List.Nodup.sublist List.filter_sublist List.nodup_range
  refine ⟨offsets.map Nat.succ, ?_, ?_, List.length_map Nat.succ⟩
  · exact noDup.map Nat.succ (fun _ _ ne eq => ne (Nat.succ.inj eq))
  · intro x
    rw [List.mem_map]
    constructor
    · rintro ⟨j,h,rfl⟩
      obtain ⟨lo,yes⟩ := List.mem_filter.mp h
      exact ⟨Nat.succ_pos j,List.mem_range.mp lo,(greedyToValues u gu _).mp yes⟩
    · rintro ⟨hx,hn,attained⟩
      have contains := (greedyToValues u gu x).mpr attained
      refine ⟨x-1,List.mem_filter.mpr ⟨List.mem_range.mpr (by omega),?_⟩,by omega⟩
      change ulam (x-1+1) = true
      rwa [Nat.sub_add_cancel hx]

end Green007.Proofs

#print axioms Green007.Proofs.greedyToValues
#print axioms Green007.Proofs.countCorrespondence
#print axioms Green007.Proofs.indexCard
#print axioms Green007.Proofs.valueCard
