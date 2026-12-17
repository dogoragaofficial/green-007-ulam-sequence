import Cover
import Escape
namespace Green007.Gaps.Forcing

theorem goodTail : ∀ u : Nat → Nat, Greedy u → ∀ k : Nat, ∃ h : Nat, k < h ∧ ∀ m, h < gap u m → ∃ v, k < v ∧ v ≤ h ∧ Good (u (m+2)) (u (m+3)) v := by
  intro u hu k
  obtain ⟨j,kj,first⟩ := uniformEscape u hu k
  obtain ⟨h,jh,second⟩ := uniformEscape u hu j
  refine ⟨h,by omega,?_⟩
  intro m hm
  obtain ⟨a,b,e,lb,cover⟩ := coverTwo u hu m h (by omega) hm
  obtain ⟨v,⟨kv,vj,uv⟩,av,bv⟩ := first m (by omega) a b (by unfold Large at lb ⊢; omega)
  obtain ⟨w,⟨jw,wh,uw⟩,aw,bw⟩ := second m hm a b lb
  rcases cover v ⟨by omega,by omega,uv⟩ with hit | ev | ha | hb
  · exact ⟨v,kv,by omega,hit⟩
  · rcases cover w ⟨by omega,wh,uw⟩ with hit | ew | ha | hb
    · exact ⟨w,by omega,wh,hit⟩
    · omega
    · exact False.elim (aw ha)
    · exact False.elim (bw hb)
  · exact False.elim (av ha)
  · exact False.elim (bv hb)

theorem manyGood : ∀ u : Nat → Nat, Greedy u → ∀ n k : Nat, ∃ h, k < h ∧ ∀ m, h < gap u m → Many (Good (u (m+2)) (u (m+3))) n k h := by
  intro u hu n k
  induction n with
  | zero =>
    exact ⟨k+1,by omega,fun _ _ => ⟨fun _ => 0,fun _ _ _ e => by omega,fun _ e => by omega⟩⟩
  | succ n ih =>
    obtain ⟨j,kj,first⟩ := ih
    obtain ⟨h,jh,second⟩ := goodTail u hu j
    refine ⟨h,by omega,?_⟩
    intro m hm
    obtain ⟨f,inc,good⟩ := first m (by omega)
    obtain ⟨v,jv,vh,gv⟩ := second m hm
    refine ⟨fun i => if i < n then f i else v,?_,?_⟩
    · intro i l il ln
      have ilt : i < n := by omega
      simp only [ilt,↓reduceIte]
      split
      · exact inc i l il (by omega)
      · exact Nat.lt_of_le_of_lt (good i ilt).2.1 jv
    · intro i hi
      dsimp only
      split
      · obtain ⟨lo,up,g⟩ := good i (by omega)
        exact ⟨lo,by omega,g⟩
      · exact ⟨by omega,vh,gv⟩

set_option maxHeartbeats 600000 in
theorem manyPairs : ∀ u : Nat → Nat, Greedy u → ∀ n k : Nat, ∃ h, k < h ∧ ∀ m, h < gap u m → let p := u (m+2); let z := u (m+3); ∃ f s t x y : Nat → Nat, (∀ i j, i < j → j < n → f i < f j ∧ x j + y j < x i + y i ∧ (x i ≠ x j ∨ y i ≠ y j)) ∧ ∀ i, i < n → k < f i ∧ f i ≤ h ∧ U (f i) ∧ Edge p (f i) (s i) (t i) ∧ x i = p - s i ∧ y i = z - t i ∧ 0 < x i ∧ 0 < y i ∧ ¬ U (x i) ∧ ¬ U (y i) ∧ p < x i + y i ∧ x i + y i < z ∧ ¬ U (x i + y i) ∧ x i + y i + f i = z := by
  intro u hu n k
  obtain ⟨h,kh,allGood⟩ := manyGood u hu n k
  refine ⟨h,kh,?_⟩
  intro m hm
  let p := u (m+2)
  let z := u (m+3)
  obtain ⟨f,inc,good⟩ := allGood m hm
  let W := fun (i : Nat) (c : Nat × Nat) =>
    Edge p (f i) c.1 c.2 ∧ ¬ U (p-c.1) ∧ ¬ U (z-c.2)
  have pick (i : Nat) : ∃ c : Nat × Nat, i < n → W i c := by
    by_cases hi : i < n
    · obtain ⟨s,t,edge,x,y⟩ := (good i hi).2.2.2.2.2
      exact ⟨(s,t),fun _ => ⟨edge,x,y⟩⟩
    exact ⟨(0,0),fun e => False.elim (hi e)⟩
  let s := fun i => (Classical.choose (pick i)).1
  let t := fun i => (Classical.choose (pick i)).2
  let x := fun i => p - s i
  let y := fun i => z - t i
  have info (i : Nat) (hi : i < n) :
      k < f i ∧ f i ≤ h ∧ U (f i) ∧ Edge p (f i) (s i) (t i) ∧
      x i = p - s i ∧ y i = z - t i ∧ 0 < x i ∧ 0 < y i ∧ ¬ U (x i) ∧ ¬ U (y i) ∧
      p < x i + y i ∧ x i + y i < z ∧ ¬ U (x i + y i) ∧ x i + y i + f i = z := by
    obtain ⟨lo,le,uv,pos,_,_⟩ := good i hi
    obtain ⟨edge,nx,ny⟩ := Classical.choose_spec (pick i) hi
    obtain ⟨xp,yp,left,right,eq,_,_,absent⟩ :=
      mixedHoles u hu m (f i) (s i) (t i) pos (by omega) edge nx ny
    exact ⟨lo,le,uv,edge,rfl,rfl,xp,yp,nx,ny,left,right,absent,eq⟩
  have sums (i : Nat) (hi : i < n) : x i + y i + f i = z := by
    obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,eq⟩ := info i hi
    exact eq
  refine ⟨f,s,t,x,y,?_,info⟩
  intro i j ij jn
  have l := inc i j ij jn
  have r := sums i (by omega)
  have r' := sums j jn
  exact ⟨l,by omega,by omega⟩

end Green007.Gaps.Forcing
#print axioms Green007.Gaps.Forcing.coverTwo
#print axioms Green007.Gaps.Forcing.hitIndependent
#print axioms Green007.Gaps.Forcing.oddObstruction
#print axioms Green007.Gaps.Forcing.fixedEscape
#print axioms Green007.Gaps.Forcing.uniformEscape
#print axioms Green007.Gaps.Forcing.goodTail
#print axioms Green007.Gaps.Forcing.manyGood
#print axioms Green007.Gaps.Forcing.manyPairs
