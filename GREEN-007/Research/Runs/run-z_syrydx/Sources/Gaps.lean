import GapDefs
import Counting

namespace Green007.Gaps

theorem gapHalf : ∀ (u : Nat → Nat), Greedy u → ∀ m : Nat, 2 * gap u m < u (m+3) := by
  intro u hu m
  have inc := hu.2.2.1
  obtain ⟨i,j,⟨hi,hij,hj,h⟩,_⟩ := (hu.2.2.2 (m+2) (by omega)).1
  have lt := inc i j hi hij
  have le : u j ≤ u (m+2) := by
    rcases Nat.eq_or_lt_of_le hj with hj' | hj'
    · exact Nat.le_of_eq (congrArg u hj')
    · exact Nat.le_of_lt (inc j (m+2) (by omega) hj')
  change u i + u j = u (m+3) at h
  unfold gap
  omega

theorem layer : ∀ (u : Nat → Nat) (X t n : Nat),
    charge u X t n ≤ charge u X (2*t) n + t * events u X t n := by
  intro u X t n
  induction n with
  | zero => simp [charge,events]
  | succ m ih =>
    rw [charge,charge,events,Nat.mul_add]
    by_cases inB : X ≤ u (m+3) ∧ u (m+3) < 2*X
    · by_cases gt : t < gap u m
      · simp only [inB.1,inB.2,gt,and_self,ite_true,Nat.mul_one]
        omega
      · simp only [inB.1,inB.2,gt,true_and,ite_true,ite_false,Nat.mul_zero]
        omega
    · have h : ¬ (X ≤ u (m+3) ∧ u (m+3) < 2*X ∧ t < gap u m) :=
        fun e => inB ⟨e.1,e.2.1⟩
      simp only [inB,h,ite_false,Nat.mul_zero,Nat.add_zero]
      exact ih

theorem budgetOfDirect : ∀ (u : Nat → Nat), Greedy u → ∀ k J : Nat,
    Direct u k J → Budget u (2^k) J := by
  intro u hu k J test j hj n
  have tail (r : Nat) (hjr : j ≤ r) : charge u (2^j) (2^r) n = 0 := by
    have le : 2^j ≤ (2:Nat)^r := Nat.pow_le_pow_right (by decide) hjr
    induction n with
    | zero => rfl
    | succ m ih =>
      rw [charge,ih]
      have h := gapHalf u hu m
      split <;> omega
  by_cases hk : j ≤ k
  · rw [tail k hk]
    omega
  have step (r : Nat) (lo : k ≤ r) (hi : r ≤ j) :
      ∃ v : Nat, v*v ≤ 16 * 2^j * 2^r ∧
        16 * charge u (2^j) (2^k) n + 2 * 2^(j-r+k) ≤
          16 * charge u (2^j) (2^r) n + 2 * 2^j + v := by
    induction lo with
    | refl =>
      refine ⟨0, Nat.zero_le _, ?_⟩
      rw [Nat.sub_add_cancel hi]
      omega
    | @step r lo ih =>
      obtain ⟨v,hv,b⟩ := ih (by omega)
      obtain ⟨w,hw,cap⟩ := test j hj r lo hi n
      refine ⟨v+w, ?_, ?_⟩
      · have mixed : v*w ≤ 4 * (2^j * 2^r) := by
          apply Nat.le_of_mul_le_mul_right _ (show 0 < 4 by decide)
          by_cases h : v ≤ 4*w
          · have h' := Nat.mul_le_mul_right w h
            rw [Nat.mul_assoc] at h'
            omega
          · have h' := Nat.mul_le_mul_left v (show 4*w ≤ v by omega)
            rw [Nat.mul_left_comm, Nat.mul_comm 4] at h'
            rw [Nat.mul_assoc 16] at hv
            omega
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm w v,
            Nat.pow_succ, ← Nat.mul_assoc (16 * 2^j), Nat.mul_assoc 16]
        rw [Nat.mul_assoc 16] at hv
        omega
      · have l := Nat.mul_le_mul_left 16 (layer u (2^j) (2^r) n)
        rw [Nat.mul_add, ← Nat.mul_assoc 16] at l
        rw [Nat.pow_succ, Nat.mul_comm (2^r) 2]
        have e : j-r+k = j-r.succ+k+1 := by omega
        rw [e,Nat.pow_succ] at b cap
        omega
  obtain ⟨v,hv,h⟩ := step j (by omega) (by omega)
  rw [tail j (by omega)] at h
  have vbound : v ≤ 4 * 2^j := by
    apply Nat.le_of_not_gt
    intro hv'
    have h' := Nat.mul_lt_mul_of_lt_of_lt hv' hv'
    rw [Nat.mul_mul_mul_comm] at h'
    rw [Nat.mul_assoc 16] at hv
    change 16 * (2^j * 2^j) < v*v at h'
    omega
  omega

theorem lowerOfBudget : ∀ (u : Nat → Nat), Greedy u → ∀ T J : Nat,
    Budget u T J → Green007.positiveLowerDensity := by
  intro u hu T J budget
  have globalBound (j : Nat) (hj : J ≤ j) (n : Nat) (hn : u (n+2) < 2^j) :
      8 * u (n+2) ≤ 16 + 8 * 2^J + 8 * (T*n) + 3 * 2^j := by
    induction hj generalizing n with
    | refl => omega
    | @step r lo ih =>
      have block (m : Nat) (hm : u (m+2) < 2^r.succ) :
          8 * u (m+2) ≤ 16 + 8 * 2^J + 8 * (T*m) + 3 * 2^r + 8 * charge u (2^r) T m := by
        induction m with
        | zero =>
          change 8 * u 2 ≤ _
          rw [hu.2.1]
          omega
        | succ m step =>
          change u (m+3) < 2^r.succ at hm
          change 8 * u (m+3) ≤ _
          by_cases h : u (m+3) < 2^r
          · exact Nat.le_trans (ih (m+1) h) (Nat.le_add_right _ _)
          · have lt := hu.2.2.1 (m+2) (m+3) (by omega) (by omega)
            have prev := step (Nat.lt_trans lt hm)
            rw [Nat.pow_succ] at hm
            have inside : 2^r ≤ u (m+3) ∧ u (m+3) < 2 * 2^r := by omega
            rw [charge, ite_eq_left inside,gap,Nat.mul_succ T]
            omega
      have cur := block n hn
      have cap := budget r lo n
      rw [Nat.pow_succ]
      omega
  have cover (x : Nat) : ∃ j : Nat, x < 2^j ∧ 2^j ≤ 2*x+1 := by
    induction x with
    | zero => exact ⟨0, by decide, by decide⟩
    | succ x ih =>
      obtain ⟨j,hj,b⟩ := ih
      by_cases h : x+1 < 2^j
      · exact ⟨j,h,by omega⟩
      · refine ⟨j+1, ?_⟩
        rw [Nat.pow_succ]
        omega
  refine ⟨10 + 4*2^J + 4*T, 2^J + 2, by omega, Nat.succ_pos _, ?_⟩
  intro N hN
  have cc := Proofs.countCorrespondence u hu N
  have a2 : 2 ≤ A N := (cc 2 (by decide)).mpr (by rw [hu.2.1]; exact Nat.le_trans (Nat.le_add_left _ _) hN)
  have nx : N < u (A N+1) := Nat.lt_of_not_ge fun h =>
    Nat.not_succ_le_self (A N) ((cc (A N+1) (by omega)).mpr h)
  obtain ⟨j,hj,b⟩ := cover (u (A N+1))
  have jj : J ≤ j := by
    apply Nat.le_of_not_gt
    intro h
    have le : 2^j ≤ (2:Nat)^J := Nat.pow_le_pow_right (by decide) (Nat.le_of_lt h)
    omega
  have idx : A N - 1 + 2 = A N + 1 := by omega
  have z := globalBound j jj (A N-1) (by rw [idx]; exact hj)
  rw [idx] at z
  have m := Nat.mul_le_mul_left T (Nat.sub_le (A N) 1)
  have h : 10 + 4 * 2^J ≤ (10 + 4 * 2^J) * A N :=
    Nat.le_mul_of_pos_right _ (by omega)
  rw [Nat.add_mul, Nat.mul_assoc 4 T]
  omega

theorem lowerOfDirect : ∀ (u : Nat → Nat), Greedy u → ∀ k J : Nat,
    Direct u k J → Green007.positiveLowerDensity := by
  intro u hu k J d
  exact lowerOfBudget u hu (2^k) J (budgetOfDirect u hu k J d)

end Green007.Gaps

#print axioms Green007.Gaps.gapHalf
#print axioms Green007.Gaps.layer
#print axioms Green007.Gaps.budgetOfDirect
#print axioms Green007.Gaps.lowerOfBudget
#print axioms Green007.Gaps.lowerOfDirect

