import Green007

/- GREEN-007 / Construction01. Author draft for V1–V4. -/
namespace Green007.Proofs

/-- V1. Each stage appends one bit to the table starting at index zero. -/
theorem tableSize : Obligations.tableSize := by
  intro N
  induction N with
  | zero => rfl
  | succ n ih => rw [table, Array.size_push, ih]

/-- V2. Go from the stage x to any later stage by preserving an old index. -/
theorem prefixStable : Obligations.prefixStable := by
  intro N x hx
  induction hx with
  | refl => rfl
  | @step n hn ih =>
    have hne : x ≠ (table n).size := by
      rw [tableSize n]
      exact Nat.ne_of_lt (Nat.lt_succ_of_le hn)
    unfold bitAt at ih ⊢
    rw [table, Array.getElem?_push, ite_eq_right hne]
    exact ih

/-- V3. The filtered list indexes pairs by their smaller summand. -/
theorem oneRepresentation : Obligations.oneRepresentation := by
  intro s x
  let test := fun a : Nat => decide (0 < a ∧ a < x - a) && s a && s (x - a)
  let hits := (List.range x).filter test
  change hits.length = 1 ↔ UniqueValueSum s x
  have asPair (a : Nat) : a ∈ hits ↔ ValuePair s x a (x - a) := by
    simp only [hits, test, List.mem_filter, List.mem_range, Bool.and_eq_true,
      decide_eq_true_eq, ValuePair]
    constructor
    · rintro ⟨ha, ⟨⟨hp, hlt⟩, hs⟩, ht⟩
      exact ⟨hp, hlt, hs, ht, Nat.add_sub_of_le (Nat.le_of_lt ha)⟩
    · rintro ⟨hp, hlt, hs, ht, _⟩
      exact ⟨Nat.lt_of_sub_pos (Nat.lt_trans hp hlt), ⟨⟨hp, hlt⟩, hs⟩, ht⟩
  have fromPair {a b : Nat} (h : ValuePair s x a b) : a ∈ hits ∧ x - a = b := by
    have eq : x - a = b := by rw [← h.2.2.2.2, Nat.add_sub_cancel_left]
    refine ⟨(asPair a).mpr ?_, eq⟩
    rw [eq]
    exact h
  constructor
  · intro h
    obtain ⟨a, ha⟩ := List.length_eq_one_iff.mp h
    have hmem : a ∈ hits := by
      rw [ha]
      exact List.mem_singleton_self a
    refine ⟨a, x - a, (asPair a).mp hmem, ?_⟩
    intro c b hcb
    obtain ⟨hc, hb⟩ := fromPair hcb
    rw [ha, List.mem_singleton] at hc
    exact ⟨hc, by rw [← hb, hc]⟩
  · rintro ⟨a, b, hab, unique⟩
    have nd : hits.Nodup := List.Nodup.sublist List.filter_sublist List.nodup_range
    have all : hits.count a = hits.length := by
      apply List.count_eq_length.mpr
      intro c hc
      exact (unique c (x - c) ((asPair c).mp hc)).1.symm
    exact all.symm.trans (nd.count_of_mem (fromPair hab).1)

/-- V4. The new bit depends only on already stable lookups for positive summands. -/
theorem valueRule : Obligations.valueRule := by
  intro x
  cases x with
  | zero =>
    change false = true ↔ _
    simp
  | succ n =>
    have step : ulam (n + 1) =
        (n + 1 == 1 || n + 1 == 2 || repCount (bitAt (table n)) (n + 1) == 1) := by
      unfold ulam bitAt
      rw [table, Array.getElem?_push, ite_eq_left (tableSize n).symm]
      rfl
    have counts : repCount (bitAt (table n)) (n + 1) = repCount ulam (n + 1) := by
      unfold repCount
      apply congrArg List.length
      apply List.filter_congr
      intro a ha
      have ha' := Nat.le_of_lt_succ (List.mem_range.mp ha)
      by_cases hp : 0 < a
      · have hb := Nat.le_of_lt_succ (Nat.sub_lt (Nat.succ_pos n) hp)
        rw [prefixStable n a ha', prefixStable n _ hb]
      · simp [hp]
    rw [step, counts]
    simp only [Bool.or_eq_true, beq_iff_eq, oneRepresentation ulam (n + 1), or_assoc]
    match n with
    | 0 => simp
    | 1 => simp
    | m + 2 =>
      have h : 2 < m + 2 + 1 := Nat.lt_succ_of_le (Nat.le_add_left 2 m)
      rw [and_iff_right h]

end Green007.Proofs

#print axioms Green007.Proofs.tableSize
#print axioms Green007.Proofs.prefixStable
#print axioms Green007.Proofs.oneRepresentation
#print axioms Green007.Proofs.valueRule
