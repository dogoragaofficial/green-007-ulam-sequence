import Green007
import IndependentRule

open Green007Review

namespace Green007.Proofs

theorem pairShift : ∀ (u : Nat → Nat) (n x : Nat),
    UniqueIndexSum u n x ↔ OnePair (fun k => u (k + 1)) n x := by
  intro u n x
  let v := fun k => u (k+1)
  have link (a b : Nat) :
      IndexPair u n x (a+1) (b+1) ↔ Represents v n x (a,b) := by
    change (1 ≤ a+1 ∧ a+1 < b+1 ∧ b+1 ≤ n ∧ u (a+1) + u (b+1) = x) ↔
      (a < b ∧ b < n ∧ u (a+1) + u (b+1) = x)
    omega
  constructor
  · rintro ⟨i,j,h,only⟩
    obtain _ | i := i
    · exact False.elim (Nat.not_succ_le_zero _ h.1)
    obtain _ | j := j
    · exact False.elim (Nat.not_succ_le_zero _ h.2.1)
    refine ⟨(i,j), (link i j).mp h, ?_⟩
    rintro ⟨a,b⟩ hab
    obtain ⟨ea,eb⟩ := only _ _ ((link a b).mpr hab)
    exact Prod.ext (Nat.succ.inj ea) (Nat.succ.inj eb)
  · rintro ⟨⟨a,b⟩,h,only⟩
    refine ⟨a+1,b+1,(link a b).mpr h,?_⟩
    intro i j hij
    obtain _ | i := i
    · exact False.elim (Nat.not_succ_le_zero _ hij.1)
    obtain _ | j := j
    · exact False.elim (Nat.not_succ_le_zero _ hij.2.1)
    have e : (i,j) = (a,b) := only _ ((link i j).mp hij)
    cases e
    exact ⟨rfl,rfl⟩

theorem greedyShift : ∀ u : Nat → Nat, Greedy u ↔ IsUlam (fun k => u (k+1)) := by
  intro u
  constructor
  · rintro ⟨one,two,inc,step⟩
    refine ⟨one,two,?_⟩
    intro k
    obtain ⟨repr,gap⟩ := step (k+2) (by omega)
    refine ⟨⟨inc (k+2) (k+3) (by omega) (by omega),
      (pairShift u (k+2) _).mp repr⟩, ?_⟩
    rintro x ⟨gt,ok⟩
    exact Nat.le_of_not_gt (fun lt => gap x gt lt ((pairShift u (k+2) x).mpr ok))
  · rintro ⟨one,two,step⟩
    change u 1 = 1 at one
    change u 2 = 2 at two
    have next (i : Nat) (pos : 1 ≤ i) : u i < u (i+1) := by
      match i with
      | 0 => omega
      | 1 =>
        change u 1 < u 2
        rw [one, two]
        decide
      | k+2 => exact (step k).1.1
    refine ⟨one,two,?_,?_⟩
    · intro i j pos lt
      induction lt with
      | refl => exact next i pos
      | @step n hn ih => exact Nat.lt_trans ih (next n (Nat.le_trans pos (Nat.le_of_lt hn)))
    · intro n hn
      match n with
      | 0 | 1 => omega
      | k+2 =>
        refine ⟨(pairShift u (k+2) _).mpr (step k).1.2,?_⟩
        intro x lo hi rep
        exact Nat.not_le_of_lt hi ((step k).2 x ⟨lo,(pairShift u (k+2) x).mp rep⟩)

theorem exactImage : ∀ v : Nat → Nat,
    IsUlam v ↔ ∃ u : Nat → Nat, Greedy u ∧ (fun k => u (k+1)) = v := by
  intro v
  constructor
  · intro h
    let u : Nat → Nat := fun i => v (i-1)
    exact ⟨u, (greedyShift u).mpr h, rfl⟩
  · rintro ⟨u,h,rfl⟩
    exact (greedyShift u).mp h

theorem uniquePositive : ∀ u v : Nat → Nat, Greedy u → Greedy v →
    ∀ i : Nat, 1 ≤ i → u i = v i := by
  intro u v gu gv i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro pos
    match i with
    | 0 => omega
    | 1 => exact gu.1.trans gv.1.symm
    | 2 => exact gu.2.1.trans gv.2.1.symm
    | n+3 =>
      have prev := ih (n+2) (by omega) (by omega)
      have same (x : Nat) : UniqueIndexSum u (n+2) x ↔ UniqueIndexSum v (n+2) x := by
        have pair (a b : Nat) : IndexPair u (n+2) x a b ↔ IndexPair v (n+2) x a b := by
          unfold IndexPair
          by_cases bounds : 1 ≤ a ∧ a < b ∧ b ≤ n+2
          · rw [ih a (by omega) (by omega), ih b (by omega) (by omega)]
          · omega
        unfold UniqueIndexSum
        simp only [pair]
      obtain ⟨pu,nu⟩ := gu.2.2.2 (n+2) (by omega)
      obtain ⟨pv,nv⟩ := gv.2.2.2 (n+2) (by omega)
      have au := gu.2.2.1 (n+2) (n+3) (by omega) (by omega)
      have av := gv.2.2.1 (n+2) (n+3) (by omega) (by omega)
      apply Nat.le_antisymm
      · exact Nat.le_of_not_gt (fun h => nu _ (prev.symm ▸ av) h ((same _).mpr pv))
      · exact Nat.le_of_not_gt (fun h => nv _ (prev ▸ au) h ((same _).mp pu))

end Green007.Proofs

#print axioms Green007.Proofs.pairShift
#print axioms Green007.Proofs.greedyShift
#print axioms Green007.Proofs.exactImage
#print axioms Green007.Proofs.uniquePositive
