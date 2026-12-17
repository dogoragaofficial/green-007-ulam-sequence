import Splitting
import ProbesTail
namespace Green007.Gaps.Forcing

theorem heavyOfFailure : ∀ u : Nat → Nat, Greedy u → ¬ Green007.positiveLowerDensity → Heavy u (fun _ => True) := by
  intro u hu failure
  refine ⟨8,by decide,?_⟩
  intro T J
  have full (X n : Nat) : mass u (fun _ => True) X T n = charge u X T n := by
    induction n with
    | zero => rfl
    | succ m ih => simp only [mass,charge,ih,true_and]
  apply Classical.byContradiction
  intro no
  apply failure
  apply lowerOfBudget u hu T J
  intro j hj n
  have le : 8 * mass u (fun _ => True) (2^j) T n ≤ 2^j :=
    Nat.le_of_not_gt (fun e => no ⟨j,n,hj,e⟩)
  rw [full] at le
  omega

set_option maxHeartbeats 600000 in
theorem heavyProbe : ∀ (u : Nat → Nat), Greedy u → ∀ (P : Nat → Prop) (k : Nat), Heavy u P → ∃ v, k < v ∧ U v ∧ Heavy u (fun m => P m ∧ Works u v m) := by
  intro u hu P k hp
  obtain ⟨h,kh,ok⟩ := goodTail u hu k
  let Q := fun d m => P m ∧ ∃ v, k < v ∧ v ≤ d ∧ Works u v m
  have head : Heavy u (Q h) := by
    have incl (m : Nat) (pm : P m) (hm : h < gap u m) : Q h m ∨ Q h m :=
      Or.inl ⟨pm,ok m hm⟩
    exact (heavySplit u P (Q h) (Q h) h hp incl).elim id id
  clear ok kh
  induction h with
  | zero =>
    have zeroMass (X T n : Nat) : mass u (Q 0) X T n = 0 := by
      induction n with
      | zero => rfl
      | succ m ih =>
        have bad : ¬ Q 0 m := by
          rintro ⟨_,v,lo,hi,_⟩
          omega
        simp [mass,ih,bad]
    obtain ⟨d,_,ht⟩ := head
    obtain ⟨j,n,_,contra⟩ := ht 0 0
    rw [zeroMass,Nat.mul_zero] at contra
    exact False.elim (Nat.not_lt_zero _ contra)
  | succ h ih =>
    by_cases test : k < h+1 ∧ U (h+1)
    · let R := fun m => P m ∧ Works u (h+1) m
      have incl (m : Nat) (m1 : Q (h+1) m) (_ : 0 < gap u m) : Q h m ∨ R m := by
        obtain ⟨pm,v,lo,hi,w⟩ := m1
        by_cases lv : v ≤ h
        · exact Or.inl ⟨pm,v,lo,lv,w⟩
        obtain rfl : v=h+1 := by omega
        exact Or.inr ⟨pm,w⟩
      rcases heavySplit u (Q (h+1)) (Q h) R 0 head incl with prev | chosen
      · exact ih prev
      exact ⟨h+1,test.1,test.2,chosen⟩
    · have incl (m : Nat) (m1 : Q (h+1) m) (_ : 0 < gap u m) : Q h m ∨ Q h m := by
        obtain ⟨pm,v,lo,hi,w⟩ := m1
        by_cases lv : v ≤ h
        · exact Or.inl ⟨pm,v,lo,lv,w⟩
        obtain rfl : v=h+1 := by omega
        exact False.elim (test ⟨lo,w.1⟩)
      exact ih ((heavySplit u (Q (h+1)) (Q h) (Q h) 0 head incl).elim id id)

set_option maxHeartbeats 600000 in
theorem persistentProbes : ∀ u : Nat → Nat, Greedy u → ¬ Green007.positiveLowerDensity → ∃ f : Nat → Nat, Persistent u f := by
  intro u hu fail
  let State := {s : Nat × (Nat → Prop) // Heavy u s.2}
  let choice := fun (s : State) => heavyProbe u hu s.val.2 s.val.1 s.property
  let pick := fun s : State => Classical.choose (choice s)
  let step := fun s : State => (⟨(pick s, fun m => s.val.2 m ∧ Works u (pick s) m),
      (Classical.choose_spec (choice s)).2.2⟩ : State)
  let init : State := ⟨(0, fun _ => True),heavyOfFailure u hu fail⟩
  let path : Nat → State := Nat.rec (motive := fun _ => State) init (fun _ s => step s)
  let f := fun i => pick (path i)
  have succ (i : Nat) : (path i).val.1 < f i ∧ U (f i) :=
    ⟨(Classical.choose_spec (choice (path i))).1,(Classical.choose_spec (choice (path i))).2.1⟩
  have incr (i : Nat) : f i < f (i+1) := (succ (i+1)).1
  refine ⟨f,fun i => (succ i).2,?_,?_⟩
  · intro i j ij
    induction ij with
    | refl => exact incr i
    | @step r _ ih => exact Nat.lt_trans ih (incr r)
  · intro l
    have same : (path l).val.2 = Shared u f l := by
      funext m
      apply propext
      induction l with
      | zero => exact ⟨fun _ i hi => by omega,fun _ => True.intro⟩
      | succ l ih =>
        change ((path l).val.2 m ∧ Works u (f l) m) ↔ _
        constructor
        · rintro ⟨prev,last⟩ i hi
          by_cases lt : i < l
          · exact ih.mp prev i lt
          obtain rfl : i=l := by omega
          exact last
        · intro all
          exact ⟨ih.mpr (fun i hi => all i (by omega)), all l (by omega)⟩
    rw [← same]
    exact (path l).property

theorem lowerOfNoPersistence : ∀ u : Nat → Nat, Greedy u → (¬ ∃ f : Nat → Nat, Persistent u f) → Green007.positiveLowerDensity := by
  intro u hu no
  exact Classical.byContradiction (fun fail => no (persistentProbes u hu fail))

end Green007.Gaps.Forcing
#print axioms Green007.Gaps.Forcing.massSplit
#print axioms Green007.Gaps.Forcing.heavySplit
#print axioms Green007.Gaps.Forcing.heavyOfFailure
#print axioms Green007.Gaps.Forcing.heavyProbe
#print axioms Green007.Gaps.Forcing.persistentProbes
#print axioms Green007.Gaps.Forcing.lowerOfNoPersistence
