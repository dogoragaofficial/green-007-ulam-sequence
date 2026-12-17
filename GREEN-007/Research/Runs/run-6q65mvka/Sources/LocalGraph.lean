import ShiftDefs
import Structure

namespace Green007.Gaps.Forcing

theorem hitIndependent :
    ∀ p r k h, Large h r → Independent k h (Hit p r) := by
  intro p r k h large v w hv hw lt dif hitV hitW
  rcases large with e | hr
  · have := hitV.1.1
    omega
  · exact translateFree r h hr hitV.1.2.2.1 v w (Nat.zero_lt_of_lt hv.1) lt hw.2.1
      hv.2.2 hw.2.2 dif hitV.2 hitW.2

theorem oddObstruction :
    ∀ k v w p a b, k < v → v < w → U v → U w → U (w-v) → k < a → k < b →
      Hit p a v → Hit p b w → U p → ¬ Split k (p+w) := by
  intro k v w p a b kv vw uv uw dif ka kb hitV hitW up split
  obtain ⟨R,B,freeR,freeB,cover⟩ := split
  have hp : On k (p+w) p := ⟨Nat.lt_trans ka hitV.1.2.1,by omega,up⟩
  have hv : On k (p+w) v := ⟨kv,by omega,uv⟩
  have hw : On k (p+w) w := ⟨by omega,by omega,uw⟩
  -- In either colour order every hit probe has the colour opposite p.
  have conflict (C D : Nat → Prop) (fc : Independent k (p+w) C)
      (fd : Independent k (p+w) D) (cd : ∀ i, On k (p+w) i → C i ∨ D i)
      (cp : C p) : False := by
    have opposite (x r : Nat) (hx : On k (p+w) x) (le : x ≤ w)
        (kr : k < r) (hit : Hit p r x) : D x := by
      obtain ⟨⟨_,rp,ur,pr⟩,sum⟩ := hit
      have kx := hx.1
      have hr : On k (p+w) r := ⟨kr,by omega,ur⟩
      have hs : On k (p+w) (r+x) := ⟨by omega,by omega,sum⟩
      have dr := (cd r hr).resolve_left (fun cr => fc r p hr hp rp pr cr cp)
      have cs := (cd (r+x) hs).resolve_right (fun ds =>
        fd r (r+x) hr hs (by omega) (by rw [show r+x-r=x by omega]; exact hx.2.2) dr ds)
      exact (cd x hx).resolve_left (fun cx =>
        fc x (r+x) hx hs (by omega) (by rwa [show r+x-x=r by omega]) cx cs)
    exact fd v w hv hw vw dif (opposite v a hv (by omega) ka hitV)
      (opposite w b hw (by omega) kb hitW)
  rcases cover p hp with rp | bp
  · exact conflict R B freeR freeB cover rp
  · exact conflict B R freeB freeR (fun i hi => (cover i hi).symm) bp

end Green007.Gaps.Forcing
