import Construction

/- GREEN-007 / Correspondence01 / Enumeration. Preliminary author proofs. -/
namespace Green007.Proofs

/-- E2. A last member and its predecessor would force a still larger member. -/
theorem unbounded : Obligations.unbounded := by
  have largest (P : Nat → Prop) (s : Nat) (hs : P s) (B : Nat)
      (bound : ∀ t, P t → t ≤ B) : ∃ m, P m ∧ ∀ t, P t → t ≤ m := by
    induction B with
    | zero => exact ⟨s, hs, fun t ht => Nat.le_trans (bound t ht) (Nat.zero_le s)⟩
    | succ k ih =>
      by_cases last : P (k + 1)
      · exact ⟨k + 1, last, bound⟩
      · apply ih
        intro t ht
        have ne : t ≠ k + 1 := fun e => last (e ▸ ht)
        have := bound t ht
        omega
  intro B
  apply Classical.byContradiction
  intro deny
  have bound (t : Nat) (ht : ulam t = true) : t ≤ B :=
    Nat.le_of_not_gt fun h => deny ⟨t, h, ht⟩
  have one := (valueRule 1).mpr (Or.inl rfl)
  have two := (valueRule 2).mpr (Or.inr (Or.inl rfl))
  obtain ⟨b, hb, top⟩ := largest (fun t => ulam t = true) 2 two B bound
  have h2 := top 2 two
  obtain ⟨a, ⟨ha, hab⟩, prev⟩ :=
    largest (fun t => ulam t = true ∧ t < b) 1 ⟨one, by omega⟩ b
      (fun _ ht => Nat.le_of_lt ht.2)
  have h1 := prev 1 ⟨one, by omega⟩
  have unique : UniqueValueSum ulam (a + b) := by
    refine ⟨a, b, ⟨h1, hab, ha, hb, rfl⟩, ?_⟩
    rintro c d ⟨_, hcd, hc, hd, heq⟩
    have dmax := top d hd
    have cmax := prev c ⟨hc, Nat.lt_of_lt_of_le hcd dmax⟩
    omega
  have hit := (valueRule (a + b)).mpr (Or.inr (Or.inr ⟨by omega, unique⟩))
  have := top (a + b) hit
  omega

/-- C2. At or below the next value, all positive summands already occur in the prefix. -/
theorem valuesToGreedy : Obligations.valuesToGreedy := by
  intro u inc enumerates
  have member (i : Nat) (hi : 1 ≤ i) : ulam (u i) = true :=
    (enumerates (u i)).mpr ⟨i, hi, rfl⟩
  have pos (i : Nat) (hi : 1 ≤ i) : 0 < u i := by
    rcases (valueRule (u i)).mp (member i hi) with h | h | ⟨h, _⟩ <;> omega
  have mono {i j : Nat} (hi : 1 ≤ i) (hij : i ≤ j) : u i ≤ u j := by
    rcases Nat.eq_or_lt_of_le hij with h | h
    · exact Nat.le_of_eq (congrArg u h)
    · exact Nat.le_of_lt (inc i j hi h)
  have reflect {i j : Nat} (hj : 1 ≤ j) (hlt : u i < u j) : i < j :=
    Nat.lt_of_not_ge fun h => Nat.not_le_of_lt hlt (mono hj h)
  have inj {i j : Nat} (hi : 1 ≤ i) (hj : 1 ≤ j) (eq : u i = u j) : i = j := by
    apply Nat.le_antisymm
    · exact Nat.le_of_not_gt fun h => Nat.ne_of_lt (inc j i hj h) eq.symm
    · exact Nat.le_of_not_gt fun h => Nat.ne_of_lt (inc i j hi h) eq
  have first : u 1 = 1 := by
    obtain ⟨i, hi, eq⟩ := (enumerates 1).mp ((valueRule 1).mpr (Or.inl rfl))
    have low := pos 1 (by decide)
    have high := mono (by decide : 1 ≤ 1) hi
    omega
  have second : u 2 = 2 := by
    obtain ⟨i, hi, eq⟩ := (enumerates 2).mp ((valueRule 2).mpr (Or.inr (Or.inl rfl)))
    have h2 : 2 ≤ i := reflect (i := 1) hi (by omega)
    have low := inc 1 2 (by decide) (by decide)
    have high := mono (by decide : 1 ≤ 2) h2
    omega
  refine ⟨first, second, inc, ?_⟩
  intro n hn
  have toValues {x i j : Nat} (h : IndexPair u n x i j) :
      ValuePair ulam x (u i) (u j) := by
    obtain ⟨hi, hij, _, sum⟩ := h
    exact ⟨pos i hi, inc i j hi hij, member i hi, member j (by omega), sum⟩
  have toIndices {x a b : Nat} (hx : x ≤ u (n + 1)) (h : ValuePair ulam x a b) :
      ∃ i j, IndexPair u n x i j ∧ u i = a ∧ u j = b := by
    obtain ⟨hp, hab, ha, hb, sum⟩ := h
    obtain ⟨i, hi, ei⟩ := (enumerates a).mp ha
    obtain ⟨j, hj, ej⟩ := (enumerates b).mp hb
    have hij := reflect (i := i) hj (by omega)
    have hjn := reflect (i := j) (j := n + 1) (Nat.succ_pos n) (by omega)
    exact ⟨i, j, ⟨hi, hij, Nat.le_of_lt_succ hjn, by rw [ei, ej, sum]⟩, ei, ej⟩
  have transfer {x : Nat} (hx : x ≤ u (n + 1)) :
      UniqueIndexSum u n x ↔ UniqueValueSum ulam x := by
    constructor
    · rintro ⟨i, j, h, only⟩
      refine ⟨u i, u j, toValues h, ?_⟩
      intro c d pair
      obtain ⟨k, l, kl, ek, el⟩ := toIndices hx pair
      obtain ⟨rfl, rfl⟩ := only k l kl
      exact ⟨ek.symm, el.symm⟩
    · rintro ⟨a, b, h, only⟩
      obtain ⟨i, j, ij, ei, ej⟩ := toIndices hx h
      refine ⟨i, j, ij, ?_⟩
      intro k l kl
      obtain ⟨ek, el⟩ := only (u k) (u l) (toValues kl)
      obtain ⟨hi, hij, _, _⟩ := ij
      obtain ⟨hk, hkl, _, _⟩ := kl
      exact ⟨inj hk hi (ek.trans ei.symm), inj (by omega) (by omega) (el.trans ej.symm)⟩
  have low := mono (by decide : 1 ≤ 2) hn
  have step := inc n (n + 1) (by omega) (Nat.lt_succ_self n)
  constructor
  · apply (transfer (Nat.le_refl _)).mpr
    rcases (valueRule (u (n + 1))).mp (member (n + 1) (Nat.succ_pos n)) with h | h | ⟨_, h⟩
    · omega
    · omega
    · exact h
  · intro x hn' hx hsum
    have unique := (transfer (Nat.le_of_lt hx)).mp hsum
    have hit := (valueRule x).mpr (Or.inr (Or.inr ⟨by omega, unique⟩))
    obtain ⟨i, hi, eq⟩ := (enumerates x).mp hit
    have left := reflect (i := n) hi (by omega)
    have right := reflect (i := i) (j := n + 1) (Nat.succ_pos n) (by omega)
    omega

/-- E1. Choose successive least members, prove that none are skipped, then use C2. -/
theorem greedyExists : Obligations.greedyExists := by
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
  refine ⟨u, valuesToGreedy u inc ?_⟩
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

end Green007.Proofs

#print axioms Green007.Proofs.unbounded
#print axioms Green007.Proofs.valuesToGreedy
#print axioms Green007.Proofs.greedyExists
