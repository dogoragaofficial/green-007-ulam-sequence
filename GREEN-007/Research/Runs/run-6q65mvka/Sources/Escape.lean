import LocalGraph
namespace Green007.Gaps.Forcing

set_option maxHeartbeats 600000 in
theorem fixedEscape : ∀ u : Nat → Nat, Greedy u → UnboundedGaps u → ∀ k a : Nat, ∃ h : Nat, k < h ∧ a < h ∧ ∀ m, h < gap u m → ∀ b, Large h b → Escape k h (u (m+2)) a b := by
  intro u hu un k a
  let Miss := fun v => ¬ (0 < a ∧ U a ∧ U (a+v))
  have missHit (p v : Nat) (hv : Miss v) : ¬ Hit p a v :=
    fun e => hv ⟨e.1.1,e.1.2.2.1,e.2⟩
  have ends (i : Nat) (hg : k+a < gap u i) :
      k+a < u (i+2) ∧ U (u (i+2)) ∧ Miss (u (i+2)) := by
    have gh := gapHalf u hu i
    unfold gap at gh hg
    have mem := Proofs.greedyToValues u hu
    refine ⟨by omega,(mem _).mpr ⟨i+2,by omega,rfl⟩,?_⟩
    rintro ⟨pos,_,um⟩
    obtain ⟨j,hj,ej⟩ := (mem _).mp um
    by_cases small : j < i+2
    · have := hu.2.2.1 _ _ hj small
      omega
    by_cases big : i+3 < j
    · have := hu.2.2.1 _ _ (by omega) big
      omega
    rcases (show j=i+2 ∨ j=i+3 by omega) with rfl|rfl <;> omega
  by_cases pair : ∃ v w : Nat, k+a < v ∧ v < w ∧ U v ∧ U w ∧ U (w-v) ∧ Miss v ∧ Miss w
  · obtain ⟨v,w,lo,vw,uv,uw,ud,mv,mw⟩ := pair
    refine ⟨w,by omega,by omega,?_⟩
    intro m _ b hb
    have ov : On k w v := ⟨by omega,by omega,uv⟩
    have ow : On k w w := ⟨by omega,by omega,uw⟩
    by_cases hit : Hit (u (m+2)) b v
    · exact ⟨w,ow,missHit _ _ mw,hitIndependent _ _ _ _ hb v w ov ow vw ud hit⟩
    exact ⟨v,ov,missHit _ _ mv,hit⟩
  obtain ⟨i,hi⟩ := un (k+a)
  let v := u (i+2)
  obtain ⟨(lo : k+a < v),(uv : U v),(mv : Miss v)⟩ := ends i hi
  refine ⟨v,by omega,by omega,?_⟩
  intro m hm b large
  let p := u (m+2)
  obtain ⟨_,(up : U p),(mp : Miss p)⟩ := ends m (by omega)
  refine ⟨v,⟨by omega,by omega,uv⟩,missHit _ _ mv,?_⟩
  rintro ⟨⟨pos,bp,ub,ud⟩,ubv⟩
  have vb : v < b := large.resolve_left (by omega)
  have both : 0 < a ∧ U a ∧ U (a+b) :=
    Classical.byContradiction (fun mb => pair ⟨b,p,by omega,bp,ub,up,ud,mb,mp⟩)
  have allU : 0 < a ∧ U a ∧ U (a+(b+v)) :=
    Classical.byContradiction (fun m => pair ⟨v,b+v,lo,by omega,uv,ubv,
      by rwa [Nat.add_sub_cancel],mv,m⟩)
  obtain ⟨pa,ua,uab⟩ := both
  have hv := (Proofs.valueRule _).mp allU.2.2
  rcases hv with e | e | ⟨_,l,r,_,unique⟩
  · omega
  · omega
  have h1 := unique a (b+v) ⟨pa,by omega,ua,ubv,rfl⟩
  have h2 := unique v (a+b) ⟨by omega,by omega,uv,uab,by omega⟩
  omega


set_option maxHeartbeats 800000 in
theorem uniformEscape : ∀ u : Nat → Nat, Greedy u → ∀ k : Nat, ∃ h : Nat, k < h ∧ ∀ m, h < gap u m → ∀ a b, Large h b → Escape k h (u (m+2)) a b := by
  intro u hu k
  by_cases un : UnboundedGaps u
  case neg =>
    have ex : ∃ j, ∀ m, gap u m ≤ j := by
      apply Classical.byContradiction
      intro no
      exact un (fun j => Classical.byContradiction (fun bad =>
        no ⟨j,fun m => Nat.le_of_not_gt (fun hm => bad ⟨m,hm⟩)⟩))
    obtain ⟨j,bj⟩ := ex
    exact ⟨j+k+1,by omega,fun m hm => False.elim ((Nat.not_lt_of_ge
      (show gap u m ≤ j+k+1 by have := bj m; omega)) hm)⟩
  have up (m : Nat) : U (u (m+2)) :=
    (Proofs.greedyToValues u hu _).mpr ⟨m+2,by omega,rfl⟩
  have bounded (M : Nat) : ∃ h : Nat, k < h ∧ M < h ∧
      ∀ m, h < gap u m → ∀ a b, a ≤ M → Large h b → Escape k h (u (m+2)) a b := by
    induction M with
    | zero =>
      obtain ⟨h,kh,mh,ok⟩ := fixedEscape u hu un k 0
      refine ⟨h,kh,mh,?_⟩
      intro m hm a b am lb
      obtain rfl : a=0 := by omega
      exact ok m hm b lb
    | succ M ih =>
      obtain ⟨h,kh,_,ok⟩ := ih
      obtain ⟨j,_,mj,test⟩ := fixedEscape u hu un k (M+1)
      refine ⟨h+j,by omega,by omega,?_⟩
      intro m hm a b am lb
      rcases (show a ≤ M ∨ a = M+1 by omega) with sm|rfl
      · obtain ⟨v,⟨lo,hi,uv⟩,na,nb⟩ := ok m (by omega) a b sm (by unfold Large at lb ⊢; omega)
        exact ⟨v,⟨lo,by omega,uv⟩,na,nb⟩
      · obtain ⟨v,⟨lo,hi,uv⟩,na,nb⟩ := test m (by omega) b (by unfold Large at lb ⊢; omega)
        exact ⟨v,⟨lo,by omega,uv⟩,na,nb⟩
  by_cases split : ∀ M, Split k M
  · obtain ⟨i,hi⟩ := un k
    obtain ⟨l,r,⟨hl,lr,hr,eq⟩,_⟩ := (hu.2.2.2 (i+2) (by omega)).1
    have le : u r ≤ u (i+2) := by
      by_cases small : r < i+2
      · exact Nat.le_of_lt (hu.2.2.1 _ _ (by omega) small)
      exact Nat.le_of_eq (congrArg u (show r=i+2 by omega))
    let v := u r
    let w := u (i+3)
    change u l + v = w at eq
    have kv : k < v := by
      unfold gap at hi
      have := hu.2.2.1 _ _ hl lr
      unfold v w at *
      omega
    have vw : v < w := by unfold v w; exact hu.2.2.1 _ _ (by omega) (by omega)
    have mem := Proofs.greedyToValues u hu
    have uv : U v := (mem v).mpr ⟨r,by omega,rfl⟩
    have uw : U w := (mem w).mpr ⟨i+3,by omega,rfl⟩
    have ud : U (w-v) := (mem _).mpr ⟨l,hl,by omega⟩
    obtain ⟨h,kh,wh,ok⟩ := bounded w
    refine ⟨h,kh,?_⟩
    intro m hm a b lb
    by_cases sm : a ≤ w
    · exact ok m hm a b sm lb
    apply Classical.byContradiction
    intro no
    let p := u (m+2)
    have hits (y : Nat) (o : On k h y) : ∃ t, k < t ∧ Hit p t y := by
      by_cases ha : Hit p a y
      · exact ⟨a,by omega,ha⟩
      have hb : Hit p b y := Classical.byContradiction (fun bad => no ⟨y,o,ha,bad⟩)
      have := hb.1.1
      exact ⟨b,by unfold Large at lb; omega,hb⟩
    obtain ⟨x,kx,s⟩ := hits v ⟨kv,by omega,uv⟩
    obtain ⟨y,ky,t⟩ := hits w ⟨by omega,by omega,uw⟩
    exact oddObstruction k v w p x y kv vw uv uw ud kx ky s t (up m) (split _)
  · have ex : ∃ M, ¬ Split k M := Classical.byContradiction
      (fun no => split (fun M => Classical.byContradiction (fun bad => no ⟨M,bad⟩)))
    obtain ⟨M,bad⟩ := ex
    obtain ⟨h,kh,mh,ok⟩ := bounded M
    refine ⟨h,kh,?_⟩
    intro m hm a b lb
    by_cases sm : a ≤ M
    · exact ok m hm a b sm lb
    apply Classical.byContradiction
    intro no
    let p := u (m+2)
    refine bad ⟨Hit p a,Hit p b,hitIndependent _ _ _ _ (Or.inr (by omega)),
      hitIndependent _ _ _ _ (by unfold Large at lb ⊢; omega),?_⟩
    intro v ov
    by_cases ha : Hit p a v
    · exact Or.inl ha
    exact Or.inr (Classical.byContradiction (fun hb => no ⟨v,⟨ov.1,
      Nat.le_trans ov.2.1 (Nat.le_of_lt mh),ov.2.2⟩,ha,hb⟩))

end Green007.Gaps.Forcing
