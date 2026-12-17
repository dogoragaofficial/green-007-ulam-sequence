import Structure
namespace Green007.Gaps.Forcing

theorem restrictCover : ∀ (P : Nat → Prop) (i j : Nat), i ≤ j → Covered P j → Covered P i := by
  rintro P i j hij ⟨R,B,freeB,red,cover⟩
  have restrict (D : Nat → Prop) (f : Free D j) : Free D i :=
    fun v w hv vw hi => f v w hv vw (Nat.le_trans hi hij)
  refine ⟨R,B,restrict B freeB,?_,fun v hv hi => cover v hv (Nat.le_trans hi hij)⟩
  rcases red with fr | ⟨a,pos,_,ua,tr⟩
  · exact Or.inl (restrict R fr)
  by_cases ha : a ≤ i
  · exact Or.inr ⟨a,pos,ha,ua,tr⟩
  exact Or.inl (fun v w hv vw hi uv uw ud rv rw =>
    translateFree a i (by omega) ua v w hv vw hi uv uw ud (tr v rv) (tr w rw))

set_option maxHeartbeats 600000 in
theorem twoThreshold : ∀ h : Nat, (∀ P : Nat → Prop, Covered P h → Two P h) ↔ 57 ≤ h := by
  intro h
  constructor
  · intro always
    apply Nat.le_of_not_gt
    intro low
    let P := fun v : Nat => v = 47
    let R : List Nat := [1,2,4,6,11,16,26,36]
    let B : List Nat := [3,8,13,18,28,38,48,53]
    have blue : Free (fun v => v ∈ B) 56 := by
      have check : ∀ x ∈ B, ∀ y ∈ B, x < y → y-x ∉ prefixList := by decide +kernel
      exact fun v w _ vw hw _ _ ud bv bw => check v bv w bw vw ((«prefix» _ (by omega)).mp ud)
    have red : ∀ v, v ∈ R → U (2+v) := by
      have check : ∀ x ∈ R, 2+x ≤ 154 ∧ 2+x ∈ prefixList := by decide +kernel
      exact fun v hv => («prefix» _ (check v hv).1).mpr (check v hv).2
    have top : Covered P 56 := by
      refine ⟨fun v => v ∈ R,fun v => v ∈ B,blue,
        Or.inr ⟨2,by decide,by decide,(«prefix» 2 (by decide)).mpr (by decide),red⟩,?_⟩
      intro v _ hv uv
      have check : ∀ x ∈ prefixList, x ≤ 56 → (x = 47) ∨ x ∈ R ∨ x ∈ B := by decide +kernel
      exact check v ((«prefix» _ (by omega)).mp uv) hv
    obtain ⟨a,b,_,_,_,pa,pb⟩ := always P (restrictCover P h 56 (by omega) top)
    unfold P at pa pb
    omega
  · intro high P cov
    obtain ⟨a,b,ha,ab,bh,pa,pb⟩ := twoProbes P (restrictCover P 57 h high cov)
    exact ⟨a,b,ha,ab,by omega,pa,pb⟩

set_option maxHeartbeats 600000 in
theorem fourThreshold : ∀ h : Nat, (∀ P : Nat → Prop, Covered P h → Four P h) ↔ 77 ≤ h := by
  intro h
  constructor
  · intro always
    apply Nat.le_of_not_gt
    intro low
    let P := fun v : Nat => v = 47 ∨ v = 53 ∨ v = 72
    let R : List Nat := [1,2,4,6,11,16,26,36]
    let B : List Nat := [3,8,13,18,28,38,48,57,62,69]
    have blue : Free (fun v => v ∈ B) 76 := by
      have check : ∀ x ∈ B, ∀ y ∈ B, x < y → y-x ∉ prefixList := by decide +kernel
      exact fun v w _ vw hw _ _ ud bv bw => check v bv w bw vw ((«prefix» _ (by omega)).mp ud)
    have red : ∀ v, v ∈ R → U (2+v) := by
      have check : ∀ x ∈ R, 2+x ≤ 154 ∧ 2+x ∈ prefixList := by decide +kernel
      exact fun v hv => («prefix» _ (check v hv).1).mpr (check v hv).2
    have top : Covered P 76 := by
      refine ⟨fun v => v ∈ R,fun v => v ∈ B,blue,
        Or.inr ⟨2,by decide,by decide,(«prefix» 2 (by decide)).mpr (by decide),red⟩,?_⟩
      intro v _ hv uv
      have check : ∀ x ∈ prefixList, x ≤ 76 → (x = 47 ∨ x = 53 ∨ x = 72) ∨ x ∈ R ∨ x ∈ B := by decide +kernel
      exact check v ((«prefix» _ (by omega)).mp uv) hv
    obtain ⟨a,b,c,d,_,_,_,_,_,pa,pb,pc,pd⟩ := always P (restrictCover P h 76 (by omega) top)
    unfold P at pa pb pc pd
    omega
  · intro high P cov
    obtain ⟨a,b,c,d,ha,ab,bc,cd,dh,pa,pb,pc,pd⟩ := fourProbes P (restrictCover P 77 h high cov)
    exact ⟨a,b,c,d,ha,ab,bc,cd,by omega,pa,pb,pc,pd⟩

set_option maxHeartbeats 600000 in
theorem fourOnly : ∀ h : Nat, h ≤ 128 → Covered (fun v => v = 1 ∨ v = 2 ∨ v = 6 ∨ v = 36) h := by
  intro h hi
  apply restrictCover _ _ 128 hi
  let R : List Nat := [3,8,13,18,28,38,47,57,62,69,99,106]
  let B : List Nat := [4,11,16,26,48,53,72,77,82,87,97,102,114,126]
  have ind (D : List Nat) (check : ∀ x ∈ D, ∀ y ∈ D, x < y → y-x ∉ prefixList) :
      Free (fun v => v ∈ D) 128 :=
    fun v w _ vw hw _ _ ud bv bw => check v bv w bw vw ((«prefix» _ (by omega)).mp ud)
  refine ⟨fun v => v ∈ R,fun v => v ∈ B,ind B (by decide +kernel),Or.inl (ind R (by decide +kernel)),?_⟩
  have check : ∀ v ∈ prefixList, v ≤ 128 → (v = 1 ∨ v = 2 ∨ v = 6 ∨ v = 36) ∨ v ∈ R ∨ v ∈ B := by
    decide +kernel
  intro v _ hv uv
  exact check v ((«prefix» _ (by omega)).mp uv) hv

end Green007.Gaps.Forcing
#print axioms Green007.Gaps.Forcing.restrictCover
#print axioms Green007.Gaps.Forcing.twoThreshold
#print axioms Green007.Gaps.Forcing.fourThreshold
#print axioms Green007.Gaps.Forcing.fourOnly
