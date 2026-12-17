import Prefix
namespace Green007.Gaps.Forcing

set_option synthInstance.maxSize 4096 in
set_option maxHeartbeats 1000000 in
set_option maxRecDepth 8192 in
/-- Two free sets miss at least four probes by a clique and two odd cycles.
    For a short translate one of four explicit edge packings survives. -/
theorem fourProbes : ∀ P : Nat → Prop, Covered P 77 → Four P 77 := by
  rintro P ⟨R,B,freeB,hr,cover⟩
  have membership (v : Nat) (hv : v ≤ 77) (h : v ∈ prefixList) : U v :=
    («prefix» v (by omega)).mpr h
  have adj (v w : Nat)
      (e : 0 < v ∧ v < w ∧ w ≤ 77 ∧ v ∈ prefixList ∧ w ∈ prefixList ∧ w-v ∈ prefixList) :
      (P v ∨ R v ∨ B v) ∧ (P w ∨ R w ∨ B w) ∧
        ∀ A : Nat → Prop, Free A 77 → A v → A w → False := by
    obtain ⟨pos,lt,hw,a,b,c⟩ := e
    have hv : v ≤ 77 := by omega
    have uv := membership v hv a
    have uw := membership w hw b
    exact ⟨cover v pos hv uv,cover w (by omega) hw uw,
      fun A f => f v w pos lt hw uv uw (membership (w-v) (by omega) c)⟩
  rcases hr with freeR | ⟨a,_,ha,ua,tr⟩
  · -- Two free sets. The four-clique requires two good probes.
    let E := fun v w : Nat =>
      (P v ∨ R v ∨ B v) ∧ (P w ∨ R w ∨ B w) ∧
      (R v → R w → False) ∧ (B v → B w → False)
    have edge (v w : Nat)
        (e : 0 < v ∧ v < w ∧ w ≤ 77 ∧ v ∈ prefixList ∧ w ∈ prefixList ∧ w-v ∈ prefixList) :
        E v w := by
      obtain ⟨h,k,m⟩ := adj v w e
      exact ⟨h,k,m R freeR,m B freeB⟩
    have sym (v w : Nat) (e : E v w) : E w v :=
      ⟨e.2.1, e.1, fun h k => e.2.2.1 k h, fun h k => e.2.2.2 k h⟩
    have toB (v w : Nat) (e : E v w) (h : ¬ P w) (rv : R v) : B w :=
      (e.2.1.resolve_left h).resolve_left (e.2.2.1 rv)
    have toR (v w : Nat) (e : E v w) (h : ¬ P w) (bv : B v) : R w :=
      (e.2.1.resolve_left h).resolve_right (e.2.2.2 bv)
    have tri (i j k : Nat) (ij : E i j) (ik : E i k) (jk : E j k) : P i ∨ P j ∨ P k := by
      by_cases pi : P i
      · exact Or.inl pi
      by_cases pj : P j
      · exact Or.inr (Or.inl pj)
      by_cases pk : P k
      · exact Or.inr (Or.inr pk)
      rcases ij.1.resolve_left pi with r | b
      · exact False.elim (jk.2.2.2 (toB i j ij pj r) (toB i k ik pk r))
      · exact False.elim (jk.2.2.1 (toR i j ij pj b) (toR i k ik pk b))
    have clique : ∃ a b : Nat, 0 < a ∧ a < b ∧ b ≤ 4 ∧ P a ∧ P b := by
      have use4 (i j k l : Nat) (ij : E i j) (ik : E i k) (il : E i l)
          (jk : E j k) (jl : E j l) (kl : E k l) :
          (P i ∧ P j) ∨ (P i ∧ P k) ∨ (P i ∧ P l) ∨
          (P j ∧ P k) ∨ (P j ∧ P l) ∨ (P k ∧ P l) := by
        by_cases pi : P i
        · rcases tri j k l jk jl kl with h | h | h
          · exact Or.inl ⟨pi,h⟩
          · exact Or.inr (Or.inl ⟨pi,h⟩)
          · exact Or.inr (Or.inr (Or.inl ⟨pi,h⟩))
        refine Or.inr (Or.inr (Or.inr ?_))
        rcases (tri i j k ij ik jk).resolve_left pi with h | h
        · rcases (tri i k l ik il kl).resolve_left pi with g | g
          · exact Or.inl ⟨h,g⟩
          · exact Or.inr (Or.inl ⟨h,g⟩)
        · rcases (tri i j l ij il jl).resolve_left pi with g | g
          · exact Or.inl ⟨g,h⟩
          · exact Or.inr (Or.inr ⟨h,g⟩)
      rcases use4 1 2 3 4 (edge 1 2 (by decide)) (edge 1 3 (by decide))
          (edge 1 4 (by decide)) (edge 2 3 (by decide)) (edge 2 4 (by decide))
          (edge 3 4 (by decide)) with h | h | h | h | h | h
      · exact ⟨1,2,by decide,by decide,by decide,h⟩
      · exact ⟨1,3,by decide,by decide,by decide,h⟩
      · exact ⟨1,4,by decide,by decide,by decide,h⟩
      · exact ⟨2,3,by decide,by decide,by decide,h⟩
      · exact ⟨2,4,by decide,by decide,by decide,h⟩
      · exact ⟨3,4,by decide,by decide,by decide,h⟩
    have odd (i j k l m : Nat) (ij : E i j) (jk : E j k) (kl : E k l)
        (lm : E l m) (mi : E m i) :
        ∃ x, P x ∧ (x = i ∨ x = j ∨ x = k ∨ x = l ∨ x = m) := by
      have h : P i ∨ P j ∨ P k ∨ P l ∨ P m := by
        by_cases pi : P i
        · exact Or.inl pi
        by_cases pj : P j
        · exact Or.inr (Or.inl pj)
        by_cases pk : P k
        · exact Or.inr (Or.inr (Or.inl pk))
        by_cases pl : P l
        · exact Or.inr (Or.inr (Or.inr (Or.inl pl)))
        by_cases pm : P m
        · exact Or.inr (Or.inr (Or.inr (Or.inr pm)))
        rcases ij.1.resolve_left pi with r | b
        · have rm := toR l m lm pm (toB k l kl pl (toR j k jk pk (toB i j ij pj r)))
          exact False.elim (mi.2.2.1 rm r)
        · have bm := toB l m lm pm (toR k l kl pl (toB j k jk pk (toR i j ij pj b)))
          exact False.elim (mi.2.2.2 bm b)
      rcases h with h | h | h | h | h
      · exact ⟨i,h,Or.inl rfl⟩
      · exact ⟨j,h,Or.inr (Or.inl rfl)⟩
      · exact ⟨k,h,Or.inr (Or.inr (Or.inl rfl))⟩
      · exact ⟨l,h,Or.inr (Or.inr (Or.inr (Or.inl rfl)))⟩
      · exact ⟨m,h,Or.inr (Or.inr (Or.inr (Or.inr rfl)))⟩
    obtain ⟨i,j,hi,hij,hj,pi,pj⟩ := clique
    obtain ⟨x,px,hx⟩ := odd 6 8 11 47 53
      (edge 6 8 (by decide)) (edge 8 11 (by decide)) (edge 11 47 (by decide))
      (edge 47 53 (by decide)) (sym 6 53 (edge 6 53 (by decide)))
    obtain ⟨y,py,hy⟩ := odd 16 18 36 72 69
      (edge 16 18 (by decide)) (edge 18 36 (by decide)) (edge 36 72 (by decide))
      (sym 69 72 (edge 69 72 (by decide))) (sym 16 69 (edge 16 69 (by decide)))
    by_cases h : x < y
    · exact ⟨i,j,x,y,hi,hij,by omega,h,by omega,pi,pj,px,py⟩
    · exact ⟨i,j,y,x,hi,hij,by omega,by omega,by omega,pi,pj,py,px⟩
  · -- At least one of four packings avoids the short translate.
    let intact := fun a v w : Nat => a+v ∉ prefixList ∧ a+w ∉ prefixList
    have packs : ∀ b : Fin 78, b.val ∈ prefixList →
        (intact b 8 77 ∧ intact b 47 48 ∧ intact b 53 57 ∧ intact b 69 72) ∨
        (intact b 1 2 ∧ intact b 4 6 ∧ intact b 36 38 ∧ intact b 47 48) ∨
        (intact b 4 6 ∧ intact b 18 26 ∧ intact b 36 38 ∧ intact b 53 57) ∨
        (intact b 18 26 ∧ intact b 36 38 ∧ intact b 47 48 ∧ intact b 69 72) := by
      unfold intact
      decide +kernel
    have hit (v w : Nat)
        (e : 0 < v ∧ v < w ∧ w ≤ 77 ∧ v ∈ prefixList ∧ w ∈ prefixList ∧ w-v ∈ prefixList)
        (h : intact a v w) : P v ∨ P w := by
      obtain ⟨m,n,k⟩ := adj v w e
      have hv : a + v ≤ 154 := by omega
      have hw : a + w ≤ 154 := by omega
      rcases m with pv | rv | bv
      · exact Or.inl pv
      · exact False.elim (h.1 ((«prefix» _ hv).mp (tr _ rv)))
      rcases n with pw | rw | bw
      · exact Or.inr pw
      · exact False.elim (h.2 ((«prefix» _ hw).mp (tr _ rw)))
      exact False.elim (k B freeB bv bw)
    have between (v w : Nat)
        (e : 0 < v ∧ v < w ∧ w ≤ 77 ∧ v ∈ prefixList ∧ w ∈ prefixList ∧ w-v ∈ prefixList)
        (h : intact a v w) : ∃ x, v ≤ x ∧ x ≤ w ∧ P x := by
      rcases hit v w e h with h' | h'
      · exact ⟨v,Nat.le_refl _,Nat.le_of_lt e.2.1,h'⟩
      · exact ⟨w,Nat.le_of_lt e.2.1,Nat.le_refl _,h'⟩
    have fact := («prefix» a (by omega)).mp ua
    rcases packs ⟨a,by omega⟩ fact with
      ⟨A,B',C,D⟩ | ⟨E,F,G,B'⟩ | ⟨F,H,G,C⟩ | ⟨H,G,B',D⟩
    · obtain ⟨x,hx,ux,px⟩ := between 47 48 (by decide) B'
      obtain ⟨y,hy,uy,py⟩ := between 53 57 (by decide) C
      obtain ⟨z,hz,uz,pz⟩ := between 69 72 (by decide) D
      rcases hit 8 77 (by decide) A with h | h
      · exact ⟨8,x,y,z,by decide,by omega,by omega,by omega,by omega,h,px,py,pz⟩
      · exact ⟨x,y,z,77,by omega,by omega,by omega,by omega,by decide,px,py,pz,h⟩
    · obtain ⟨x,hx,ux,px⟩ := between 1 2 (by decide) E
      obtain ⟨y,hy,uy,py⟩ := between 4 6 (by decide) F
      obtain ⟨z,hz,uz,pz⟩ := between 36 38 (by decide) G
      obtain ⟨w,hw,uw,pw⟩ := between 47 48 (by decide) B'
      exact ⟨x,y,z,w,by omega,by omega,by omega,by omega,by omega,px,py,pz,pw⟩
    · obtain ⟨x,hx,ux,px⟩ := between 4 6 (by decide) F
      obtain ⟨y,hy,uy,py⟩ := between 18 26 (by decide) H
      obtain ⟨z,hz,uz,pz⟩ := between 36 38 (by decide) G
      obtain ⟨w,hw,uw,pw⟩ := between 53 57 (by decide) C
      exact ⟨x,y,z,w,by omega,by omega,by omega,by omega,by omega,px,py,pz,pw⟩
    · obtain ⟨x,hx,ux,px⟩ := between 18 26 (by decide) H
      obtain ⟨y,hy,uy,py⟩ := between 36 38 (by decide) G
      obtain ⟨z,hz,uz,pz⟩ := between 47 48 (by decide) B'
      obtain ⟨w,hw,uw,pw⟩ := between 69 72 (by decide) D
      exact ⟨x,y,z,w,by omega,by omega,by omega,by omega,by omega,px,py,pz,pw⟩

end Green007.Gaps.Forcing
