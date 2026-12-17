import Prefix
namespace Green007.Gaps.Forcing

set_option maxHeartbeats 900000 in
theorem twoProbes : ∀ P : Nat → Prop, Covered P 57 → Two P 57 := by
  intro P cov
  obtain ⟨R,B,blue,red,cover⟩ := cov
  have item (v : Nat) (hv : v ≤ 57) (hm : v ∈ prefixList) : U v :=
    («prefix» v (by omega)).mpr hm
  have rb (v : Nat) (lo : 0 < v) (hi : v ≤ 57) (mem : U v) (miss : ¬ P v) :
      R v ∨ B v :=
    (cover v lo hi mem).resolve_left miss
  rcases red with free | ⟨a,_,ha,ua,trans⟩
  · -- Every triangle has a probe outside the two independent sets.
    have triangle (x y z : Nat) (hx : 0 < x) (hxy : x < y) (hyz : y < z) (hz : z ≤ 57)
        (ux : U x) (uy : U y) (uz : U z) (dxy : U (y-x)) (dyz : U (z-y)) (dxz : U (z-x)) :
        ∃ v, x ≤ v ∧ v ≤ z ∧ P v := by
      by_cases px : P x
      · exact ⟨x,by omega,by omega,px⟩
      by_cases py : P y
      · exact ⟨y,by omega,by omega,py⟩
      by_cases pz : P z
      · exact ⟨z,by omega,by omega,pz⟩
      exfalso
      have clash (C : Nat → Prop) (h : Free C 57) :
          (C x → C y → False) ∧ (C y → C z → False) ∧ (C x → C z → False) :=
        ⟨h x y hx hxy (by omega) ux uy dxy, h y z (by omega) hyz hz uy uz dyz,
          h x z hx (by omega) hz ux uz dxz⟩
      have cr := clash R free
      have cb := clash B blue
      rcases rb x hx (by omega) ux px with xr | xb
      · have yb := (rb y (by omega) (by omega) uy py).resolve_left (cr.1 xr)
        have zb := (rb z (by omega) hz uz pz).resolve_left (cr.2.2 xr)
        exact cb.2.1 yb zb
      · have yr := (rb y (by omega) (by omega) uy py).resolve_right (cb.1 xb)
        have zr := (rb z (by omega) hz uz pz).resolve_right (cb.2.2 xb)
        exact cr.2.1 yr zr
    have ux (i : Nat) (hi : i ≤ 57) (mem : i ∈ prefixList) := item i hi mem
    obtain ⟨v,x,y,pv⟩ := triangle 1 2 3 (by decide) (by decide) (by decide) (by decide)
      (ux _ (by decide) (by decide)) (ux _ (by decide) (by decide)) (ux _ (by decide) (by decide))
      (ux _ (by decide) (by decide)) (ux _ (by decide) (by decide)) (ux _ (by decide) (by decide))
    obtain ⟨w,r,s,pw⟩ := triangle 4 6 8 (by decide) (by decide) (by decide) (by decide)
      (ux _ (by decide) (by decide)) (ux _ (by decide) (by decide)) (ux _ (by decide) (by decide))
      (ux _ (by decide) (by decide)) (ux _ (by decide) (by decide)) (ux _ (by decide) (by decide))
    exact ⟨v,w,by omega,by omega,by omega,pv,pw⟩
  · -- On each of two disjoint edges both translates miss, and blue loses at least one endpoint.
    have edge (x y : Nat) (lo : 0 < x) (lt : x < y) (hi : y ≤ 57)
        (ux : U x) (uy : U y) (dxy : U (y-x))
        (mx : a+x ∉ prefixList) (my : a+y ∉ prefixList) :
        ∃ v, x ≤ v ∧ v ≤ y ∧ P v := by
      by_cases px : P x
      · exact ⟨x,by omega,by omega,px⟩
      by_cases py : P y
      · exact ⟨y,by omega,by omega,py⟩
      exfalso
      apply blue x y lo lt hi ux uy dxy
      · exact (rb x lo (by omega) ux px).resolve_left
          fun rx => mx ((«prefix» (a+x) (by omega)).mp (trans x rx))
      · exact (rb y (by omega) hi uy py).resolve_left
          fun ry => my ((«prefix» (a+y) (by omega)).mp (trans y ry))
    have coverCheck : ∀ i ∈ prefixList, i ≤ 57 →
        (i+11 ∉ prefixList ∧ i+13 ∉ prefixList ∧ i+26 ∉ prefixList ∧ i+28 ∉ prefixList) ∨
        (i+47 ∉ prefixList ∧ i+48 ∉ prefixList ∧ i+53 ∉ prefixList ∧ i+57 ∉ prefixList) := by
      decide +kernel
    rcases coverCheck a ((«prefix» a (by omega)).mp ua) ha with ⟨e,f,g,h⟩ | ⟨e,f,g,h⟩
    · obtain ⟨v,x,y,pv⟩ := edge 11 13 (by decide) (by decide) (by decide)
        (item _ (by decide) (by decide)) (item _ (by decide) (by decide)) (item _ (by decide) (by decide)) e f
      obtain ⟨w,r,s,pw⟩ := edge 26 28 (by decide) (by decide) (by decide)
        (item _ (by decide) (by decide)) (item _ (by decide) (by decide)) (item _ (by decide) (by decide)) g h
      exact ⟨v,w,by omega,by omega,by omega,pv,pw⟩
    · obtain ⟨v,x,y,pv⟩ := edge 47 48 (by decide) (by decide) (by decide)
        (item _ (by decide) (by decide)) (item _ (by decide) (by decide)) (item _ (by decide) (by decide)) e f
      obtain ⟨w,r,s,pw⟩ := edge 53 57 (by decide) (by decide) (by decide)
        (item _ (by decide) (by decide)) (item _ (by decide) (by decide)) (item _ (by decide) (by decide)) g h
      exact ⟨v,w,by omega,by omega,by omega,pv,pw⟩

end Green007.Gaps.Forcing

open Green007.Gaps.Forcing
example : ∀ P : Nat → Prop, Covered P 57 → Two P 57 := twoProbes
#print axioms Green007.Gaps.Forcing.twoProbes
