import Structure
import ShiftDefs
namespace Green007.Gaps.Forcing
set_option maxHeartbeats 600000 in
theorem coverTwo : ∀ u : Nat → Nat, Greedy u → ∀ m h, 0 < h → h < gap u m → ∃ a b e, Large h b ∧ ∀ v, On 0 h v → Good (u (m+2)) (u (m+3)) v ∨ v = e ∨ Hit (u (m+2)) a v ∨ Hit (u (m+2)) b v := by
  intro u hu m h h1 hg
  have hh := gapHalf u hu m
  unfold gap at hh hg
  let p := u (m+2)
  let z := u (m+3)
  change 2 * (z-p) < z at hh
  change h < z-p at hg
  have mem := Proofs.greedyToValues u hu
  have get (e : Nat) (he : 2 < e) (hU : U e) : UniqueValueSum ulam e := by
    rcases (Proofs.valueRule e).mp hU with he'|he'|⟨_,ans⟩
    · omega
    · omega
    · exact ans
  have special (e l r : Nat) (un : ∀ i j, ValuePair ulam e i j → i=l ∧ j=r)
      (x : Nat) (hx : 0 < x) (lt : x < e) (ux : U x) (ex : U (e-x)) :
      x=l ∨ x=r ∨ 2*x=e := by
    by_cases sm : x < e-x
    · exact Or.inl (un x (e-x) ⟨hx,sm,ux,ex,by omega⟩).1
    by_cases lg : e-x < x
    · exact Or.inr (Or.inl (un (e-x) x ⟨by omega,lg,ex,ux,by omega⟩).2)
    omega
  obtain ⟨a,b,⟨ha,ab,ua,ub,e₁⟩,un₁⟩ := get p (by omega) ((mem p).mpr ⟨m+2, by omega,rfl⟩)
  obtain ⟨c,d,⟨hc,cd,uc,ud,e₂⟩,un₂⟩ := get z (by omega) ((mem z).mpr ⟨m+3, by omega,rfl⟩)
  have dp : d ≤ p := by
    obtain ⟨i,hi,eq⟩ := (mem d).mp ud
    by_cases lt : i < m+2
    · exact Nat.le_of_lt (eq ▸ hu.2.2.1 i (m+2) hi lt)
    by_cases gt : m+3 < i
    · have h' : z < u i := hu.2.2.1 (m+3) i (by omega) gt
      omega
    rcases (show i=m+2 ∨ i=m+3 by omega) with rfl|rfl
    · exact Nat.le_of_eq eq.symm
    · change z=d at eq
      omega

  classical
  let q := 2*c ≤ p ∧ U (p-c)
  let r := if q then p-c else 0
  let e := (2*c+z)/2 - p
  have large : Large h r := by
    unfold Large r
    split
    · right
      have q1 : 2*c ≤ p := by exact (show q from by assumption).1
      omega
    · exact Or.inl rfl
  have al : Link p a := ⟨ha,by omega,ua,by rwa [show p-a=b by omega]⟩
  refine ⟨a,r,e,large,?_⟩
  rintro v ⟨v0,vh,uv⟩
  obtain ⟨s,t,st,edge⟩ := forcedAlternative u hu m v v0 (Nat.lt_of_le_of_lt vh hg) uv
  change Edge p v s t at edge
  obtain ⟨vs,sp,vt,tp,ne,us,ut,eq⟩ := edge
  have leftS := special p a b un₁ s (by omega) sp us
  have leftT := special p a b un₁ t (by omega) tp ut
  have rightS := special z c d un₂ s (by omega) (by omega) us
  have rightT := special z c d un₂ t (by omega) (by omega) ut
  have red (x y : Nat) (xb : x=b) (sum : x+y=p+v) (uy : U y) : Hit p a v :=
    ⟨al,by rwa [show a+v=y by omega]⟩
  have blue (x y : Nat) (xc : x=c) (sum : x+y=p+v) (uy : U y) (ok : q) : Hit p r v := by
    have := ok.1
    have er : r=p-c := by simp [r,ok]
    rw [er]
    exact ⟨⟨by omega,by omega,ok.2,by rwa [show p-(p-c)=c by omega]⟩,
      by rwa [show p-c+v=y by omega]⟩
  have both (x y : Nat) (sum : x+y=p+v) (uy : U y)
      (lp : x=a ∨ x=b ∨ 2*x=p) (rz : x=c ∨ x=d ∨ 2*x=z)
      (uxp : U (p-x)) : v=e ∨ Hit p a v ∨ Hit p r v := by
    by_cases xb : x=b
    · exact Or.inr (Or.inl (red x y xb sum uy))
    have xc : x=c := by omega
    exact Or.inr (Or.inr (blue x y xc sum uy ⟨by omega,by rwa [← xc]⟩))
  have badL (ls : U (p-s)) (lt : U (p-t)) : v=e ∨ Hit p a v ∨ Hit p r v := by
    have sl := leftS ls
    have tl := leftT lt
    exact Or.inr (Or.inl (red t s (by omega) (by omega) us))
  have badZ (rs : U (z-s)) (rt : U (z-t)) : v=e ∨ Hit p a v ∨ Hit p r v := by
    have sr := rightS rs
    have tr := rightT rt
    by_cases hq : q
    · exact Or.inr (Or.inr (blue s t (by omega) eq ut hq))
    left
    unfold e
    omega
  by_cases ls : U (p-s)
  · by_cases lt : U (p-t)
    · exact Or.inr (badL ls lt)
    by_cases rs : U (z-s)
    · exact Or.inr (both s t eq ut (leftS ls) (rightS rs) ls)
    exact Or.inl ⟨uv,v0,by omega,t,s,⟨vt,tp,vs,sp,Ne.symm ne,ut,us,by omega⟩,lt,rs⟩
  by_cases rt : U (z-t)
  · by_cases lt : U (p-t)
    · exact Or.inr (both t s (by omega) us (leftT lt) (rightT rt) lt)
    by_cases rs : U (z-s)
    · exact Or.inr (badZ rs rt)
    exact Or.inl ⟨uv,v0,by omega,t,s,⟨vt,tp,vs,sp,Ne.symm ne,ut,us,by omega⟩,lt,rs⟩
  exact Or.inl ⟨uv,v0,by omega,s,t,⟨vs,sp,vt,tp,ne,us,ut,eq⟩,ls,rt⟩
end Green007.Gaps.Forcing
