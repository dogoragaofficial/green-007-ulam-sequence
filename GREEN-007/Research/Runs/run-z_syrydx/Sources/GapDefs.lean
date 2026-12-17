import Green007

namespace Green007.Gaps

/-- Slot m denotes the gap between terms m+2 and m+3. -/
def gap (u : Nat → Nat) (m : Nat) : Nat := u (m+3) - u (m+2)

def events (u : Nat → Nat) (X t : Nat) : Nat → Nat
  | 0 => 0
  | m+1 => events u X t m +
    (if X ≤ u (m+3) ∧ u (m+3) < 2*X ∧ t < gap u m then 1 else 0)

def charge (u : Nat → Nat) (X T : Nat) : Nat → Nat
  | 0 => 0
  | m+1 => charge u X T m +
    (if X ≤ u (m+3) ∧ u (m+3) < 2*X then gap u m - T else 0)

/-- Direct bound for every prefix, with the square-root allowance expressed by an integer witness. -/
def Direct (u : Nat → Nat) (k J : Nat) : Prop :=
  ∀ j : Nat, J ≤ j → ∀ r : Nat, k ≤ r → r < j → ∀ n : Nat,
    ∃ w : Nat, w*w ≤ 2^j * 2^r ∧
      16 * 2^r * events u (2^j) (2^r) n ≤ 2^(j-r+k) + w

def Budget (u : Nat → Nat) (T J : Nat) : Prop :=
  ∀ j : Nat, J ≤ j → ∀ n : Nat, 8 * charge u (2^j) T n ≤ 3 * 2^j

end Green007.Gaps
