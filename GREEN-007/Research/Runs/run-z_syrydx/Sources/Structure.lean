import Probes
import Two
import ForceDefs
import Gaps

namespace Green007.Gaps.Forcing

theorem forcedAlternative :
    ∀ (u : Nat → Nat), Greedy u → ∀ m v : Nat, 0 < v → v < gap u m → U v →
      ∃ s t : Nat, s < t ∧ Edge (u (m+2)) v s t := by
  intro u hu m v hv hgap hV
  have hh := gapHalf u hu m
  unfold gap at hgap hh
  have inc := hu.2.2.1
  have mem := Proofs.greedyToValues u hu
  let p := u (m+2)
  have miss : ¬ U (p+v) := by
    intro h
    obtain ⟨i,hi,e⟩ := (mem _).mp h
    unfold p at e
    by_cases h' : i < m+2
    · have := inc i (m+2) hi h'
      omega
    by_cases h'' : m+3 < i
    · have := inc (m+3) i (by omega) h''
      omega
    rcases (show i = m+2 ∨ i = m+3 by omega) with rfl | rfl <;> omega
  have vp : v < p := by unfold p; omega
  have hp : U p := (mem _).mpr ⟨m+2, by omega, rfl⟩
  have existsAlt : ∃ c d : Nat, ValuePair ulam (p+v) c d ∧ ¬ (c = v ∧ d = p) := by
    apply Classical.byContradiction
    intro bad
    apply miss
    apply (Proofs.valueRule _).mpr
    refine Or.inr (Or.inr ⟨by omega, v,p,⟨hv,vp,hV,hp,by omega⟩,?_⟩)
    exact fun c d h => Classical.byContradiction (fun h' => bad ⟨c,d,h,h'⟩)
  obtain ⟨c,d,⟨_,lt,hc,hd,eq⟩,ne⟩ := existsAlt
  have dp : d ≤ p := by
    obtain ⟨i,hi,e⟩ := (mem _).mp hd
    by_cases h : i < m+2
    · exact Nat.le_of_lt (e ▸ inc i (m+2) hi h)
    unfold p at *
    rcases Nat.eq_or_lt_of_le (Nat.le_of_not_gt h) with h'|h'
    · subst i
      omega
    by_cases h'' : m+3 < i
    · have := inc (m+3) i (by omega) h''
      omega
    have : i = m+3 := by omega
    subst i
    omega
  refine ⟨c,d,lt,?_,?_,?_,?_,Nat.ne_of_lt lt,hc,hd,eq⟩ <;> omega

theorem mixedHoles :
    ∀ (u : Nat → Nat), Greedy u → ∀ m v s t : Nat,
      0 < v → v < gap u m → Edge (u (m+2)) v s t →
      ¬ U (u (m+2)-s) → ¬ U (u (m+3)-t) →
      let p := u (m+2)
      let z := u (m+3)
      let x := p-s
      let y := z-t
      0 < x ∧ 0 < y ∧ p < x+y ∧ x+y < z ∧ x+y+v = z ∧
        ¬ U x ∧ ¬ U y ∧ ¬ U (x+y) := by
  intro u hu m v s t hv hg e hx hy p z x y
  obtain ⟨_,hs,_,ht,_,_,_,eq⟩ := e
  unfold gap at hg
  have xh : 0 < x := by unfold x p; omega
  have yh : 0 < y := by unfold y z; omega
  have he : x+y+v = z := by unfold x y z p; omega
  have lo : u (m+2) < x+y := by unfold z at he; omega
  have hi : x+y < u (m+3) := by unfold z at he; omega
  refine ⟨xh,yh,lo,hi,he,hx,hy,?_⟩
  intro has
  obtain ⟨i,lb,same⟩ := (Proofs.greedyToValues u hu _).mp has
  by_cases h : i < m+2
  · have := hu.2.2.1 i (m+2) lb h
    omega
  by_cases h' : m+3 < i
  · have := hu.2.2.1 (m+3) i (by omega) h'
    omega
  rcases (show i=m+2 ∨ i=m+3 by omega) with rfl|rfl <;> omega

theorem mixedInjective :
    ∀ (u : Nat → Nat), Greedy u → ∀ m v s t i w a b : Nat,
      0 < v → v < gap u m → Edge (u (m+2)) v s t →
      0 < w → w < gap u i → Edge (u (i+2)) w a b →
      u (m+2)-s = u (i+2)-a → u (m+3)-t = u (i+3)-b →
      m = i ∧ v = w ∧ s = a ∧ t = b := by
  intro u hu m v s t i w a b hv hvg e hw hwg d h₁ h₂
  unfold gap at hvg hwg
  obtain ⟨_,_,_,_,_,_,_,_⟩ := e
  obtain ⟨_,_,_,_,_,_,_,_⟩ := d
  have sep (j k : Nat) (lt : j < k) : u (j+3) ≤ u (k+2) := by
    by_cases h : j+3 = k+2
    · exact Nat.le_of_eq (congrArg u h)
    exact Nat.le_of_lt (hu.2.2.1 _ _ (by omega) (by omega))
  have same : m=i := by
    by_cases h : m < i
    · have := sep m i h
      omega
    by_cases h' : i < m
    · have := sep i m h'
      omega
    omega
  subst i
  omega

theorem translateFree :
    ∀ a h : Nat, h < a → U a → Free (fun v => U (a+v)) h := by
  intro a h ha aU v w v0 vw wh _ wU diff av aw
  obtain ⟨l,r,_,unique⟩ : UniqueValueSum ulam (a+w) := by
    have hh := (Proofs.valueRule _).mp aw
    rcases hh with eq | eq | ⟨_,p⟩
    · omega
    · omega
    · exact p
  have eq₁ := unique w a ⟨by omega,by omega,wU,aU,by omega⟩
  have eq₂ := unique (w-v) (a+v) ⟨by omega,by omega,diff,av,by omega⟩
  omega

set_option maxHeartbeats 600000 in
theorem coverGap :
    ∀ (u : Nat → Nat), Greedy u → ∀ m h : Nat, 1 ≤ h → h < gap u m →
      Covered (Good (u (m+2)) (u (m+3))) h := by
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
  obtain ⟨a,b,⟨ha,ab,ua,_,e₁⟩,un₁⟩ := get p (by omega) ((mem p).mpr ⟨m+2, by omega,rfl⟩)
  obtain ⟨c,d,⟨hc,cd,_,ud,e₂⟩,un₂⟩ := get z (by omega) ((mem z).mpr ⟨m+3, by omega,rfl⟩)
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
  let R : Nat → Prop := fun v =>
    (U (z-b) ∧ U (a+v)) ∨ (¬ U (z-b) ∧ 2*v=b-a)
  let q := 2*c ≤ p ∧ U (p-c)
  let B : Nat → Prop := fun v =>
    (q ∧ U (p-c+v)) ∨ (¬ q ∧ 2*(p+v)=2*c+z)
  have blue : Free B h := by
    by_cases hq : q
    · have fr := translateFree (p-c) h (by have := hq.1; omega) hq.2
      intro v w v0 vw wh uv uw dif bv bw
      exact fr v w v0 vw wh uv uw dif
        ((bv.resolve_right (fun k => k.1 hq)).2) ((bw.resolve_right (fun k => k.1 hq)).2)
    · intro v w _ vw _ _ _ _ bv bw
      have := (bv.resolve_left (fun k => hq k.1)).2
      have := (bw.resolve_left (fun k => hq k.1)).2
      omega
  refine ⟨R,B,blue,?_,?_⟩
  · by_cases hb : U (z-b)
    · have sub (v : Nat) (rv : R v) : U (a+v) := (rv.resolve_right (fun k => k.1 hb)).2
      by_cases large : h < a
      · exact Or.inl (fun v w v0 vw wh uv uw dif rv rw =>
          translateFree a h large ua v w v0 vw wh uv uw dif (sub v rv) (sub w rw))
      · exact Or.inr ⟨a,ha,by omega,ua,sub⟩
    · left
      intro v w _ vw _ _ _ _ rv rw
      have := (rv.resolve_left (fun k => hb k.1)).2
      have := (rw.resolve_left (fun k => hb k.1)).2
      omega
  intro v v0 vh uv
  obtain ⟨s,t,st,edge⟩ := forcedAlternative u hu m v v0 (Nat.lt_of_le_of_lt vh hg) uv
  change Edge p v s t at edge
  obtain ⟨vs,sp,vt,tp,ne,us,ut,eq⟩ := edge
  have leftS := special p a b un₁ s (by omega) sp us
  have leftT := special p a b un₁ t (by omega) tp ut
  have rightS := special z c d un₂ s (by omega) (by omega) us
  have rightT := special z c d un₂ t (by omega) (by omega) ut
  have rb (x y : Nat) (xb : x=b) (sum : x+y=p+v) (uy : U y) (uz : U (z-x)) : R v := by
    subst x
    exact Or.inl ⟨uz, by rwa [show a+v=y by omega]⟩
  have bc (x y : Nat) (xc : x=c) (sum : x+y=p+v) (uy : U y) (ok : q) : B v := by
    have := ok.1
    exact Or.inl ⟨ok,by rwa [show p-c+v=y by omega]⟩
  have both (x y : Nat) (sum : x+y=p+v) (uy : U y)
      (lp : x=a ∨ x=b ∨ 2*x=p) (rz : x=c ∨ x=d ∨ 2*x=z)
      (uxp : U (p-x)) (uxz : U (z-x)) : R v ∨ B v := by
    by_cases xb : x=b
    · exact Or.inl (rb x y xb sum uy uxz)
    have xc : x=c := by omega
    exact Or.inr (bc x y xc sum uy ⟨by omega, by rwa [← xc]⟩)
  have badL (ls : U (p-s)) (lt : U (p-t)) : R v := by
    have sl := leftS ls
    have tl := leftT lt
    have tb : t=b := by omega
    by_cases hb : U (z-b)
    · exact rb t s tb (by omega) us (by rwa [tb])
    exact Or.inr ⟨hb,by omega⟩
  have badZ (rs : U (z-s)) (rt : U (z-t)) : B v := by
    have sr := rightS rs
    have tr := rightT rt
    have sc : s=c := by omega
    by_cases hq : q
    · exact bc s t sc eq ut hq
    exact Or.inr ⟨hq,by omega⟩
  by_cases ls : U (p-s)
  · by_cases lt : U (p-t)
    · exact Or.inr (Or.inl (badL ls lt))
    by_cases rs : U (z-s)
    · exact Or.inr (both s t eq ut (leftS ls) (rightS rs) ls rs)
    exact Or.inl ⟨uv,v0,by omega,t,s,⟨vt,tp,vs,sp,Ne.symm ne,ut,us,by omega⟩,lt,rs⟩
  by_cases rt : U (z-t)
  · by_cases lt : U (p-t)
    · exact Or.inr (both t s (by omega) us (leftT lt) (rightT rt) lt rt)
    by_cases rs : U (z-s)
    · exact Or.inr (Or.inr (badZ rs rt))
    exact Or.inl ⟨uv,v0,by omega,t,s,⟨vt,tp,vs,sp,Ne.symm ne,ut,us,by omega⟩,lt,rs⟩
  exact Or.inl ⟨uv,v0,by omega,s,t,⟨vs,sp,vt,tp,ne,us,ut,eq⟩,ls,rt⟩

theorem twoRows :
    ∀ (u : Nat → Nat), Greedy u → ∀ m : Nat, 57 < gap u m →
      Two (Good (u (m+2)) (u (m+3))) 57 := by
  intro u hu m hm
  exact twoProbes _ (coverGap u hu m 57 (by decide) hm)

theorem fourRows :
    ∀ (u : Nat → Nat), Greedy u → ∀ m : Nat, 77 < gap u m →
      Four (Good (u (m+2)) (u (m+3))) 77 := by
  intro u hu m hm
  exact fourProbes _ (coverGap u hu m 77 (by decide) hm)

end Green007.Gaps.Forcing

#print axioms Green007.Gaps.Forcing.prefix
#print axioms Green007.Gaps.Forcing.forcedAlternative
#print axioms Green007.Gaps.Forcing.mixedHoles
#print axioms Green007.Gaps.Forcing.mixedInjective
#print axioms Green007.Gaps.Forcing.translateFree
#print axioms Green007.Gaps.Forcing.coverGap
#print axioms Green007.Gaps.Forcing.twoProbes
#print axioms Green007.Gaps.Forcing.fourProbes
#print axioms Green007.Gaps.Forcing.twoRows
#print axioms Green007.Gaps.Forcing.fourRows

