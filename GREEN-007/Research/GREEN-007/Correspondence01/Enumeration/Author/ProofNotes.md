# GREEN-007 | Enumeration | Proposed proof text

**17 December 2026. Exploratory draft by the Formal Methods Specialist (AI).** These arguments cover only the three [registered claims](claims.json). They await the independent reference, formal comparison and reproduction. The citations and scope below refer to [Sources.md](Sources.md).

## Definitions and dependence

Write U for the set of naturals x with `ulam x = true` in [the fixed specification](Green007.lean). A value representation of x is a pair a,b in U with 0 < a < b and a + b = x. The rule V4 says that x belongs to U exactly if x is 1 or 2, or x > 2 and there is exactly one such pair. The [construction module](Construction.lean) supplies the proof of V4 using V1–V3. It is included verbatim and is rebuilt in this package.

For a function u on the naturals, a representation by the first n indices is a pair 1 ≤ i < j ≤ n with u(i) + u(j) = x. The enumeration hypothesis requires the range of u on positive indices to be exactly U. The increase hypothesis concerns only positive indices. In particular, C2 has no premise about u(0).

## E2. Unbounded membership

**Target.** For every natural B there exists x > B in U.

**Draft argument.** A nonempty set of naturals bounded above by B has a greatest element. To see this in the form needed here, induct on B. In the zero case, any given member is greatest. For a successor bound k + 1, use k + 1 if it belongs to the set. Otherwise every member is at most k and induction applies.

Suppose that no member exceeds B. The seeds 1 and 2 belong to U by V4. Apply the preceding construction to find the greatest member b, so b ≥ 2. Apply it again to the members below b, a nonempty set containing 1, to find the greatest such member a. Thus 1 ≤ a < b.

Consider any representation c < d of a + b by positive members. Since d ≤ b, we have c < b and hence c ≤ a. Equality of the sums forces c = a and d = b. The pair a,b itself is valid, so the representation is unique. As a + b > 2, V4 puts a + b in U, contradicting maximality of b.

**Lean map.** `Green007.Proofs.unbounded : Green007.Obligations.unbounded`. [Solution.lean](Solution.lean) lines 7–41. Target in Green007.lean at line 114. Direct project dependency V4. The maximum argument is local to the proof.

## C2. From an increasing enumeration to the greedy rule

**Target.** Every function strictly increasing on positive indices and enumerating exactly U there satisfies `Greedy`.

**Draft argument.** Each term on a positive index belongs to U, so V4 makes it positive. Strict increase implies weak monotonicity and injectivity on positive indices. It also reflects strict comparisons of values back to their indices. Since 1 occurs, the first term is at most 1, hence is 1. The value 2 must occur after index 1. The second term is at most 2 and strictly greater than 1, hence is 2.

Fix n ≥ 2. For every x ≤ u(n + 1), we transfer uniqueness in both directions. Each representation by the first n indices yields a value representation by strict increase, positivity and membership. Conversely, for a value representation a < b of x, take positive indices i and j attaining a and b. The order gives i < j. Crucially, a > 0 gives b < x ≤ u(n + 1). Thus j < n + 1 and the pair lies inside the first n indices.

If there is a unique index pair, every value pair lifts to that pair and must have its two values. If there is a unique value pair, all representing index pairs have those same two values. Injectivity forces both indices to agree. The transfer uses the upper bound on x only where indicated.

Now u(n + 1) is a member greater than 2. V4 gives its unique value representation, so the transfer gives its unique representation by the first n indices. If some x strictly between u(n) and u(n + 1) had a unique representation by those indices, it too would be greater than 2. Transfer and V4 would put x in U. Its positive index would then lie strictly between n and n + 1, which is impossible. This proves the required least-next condition.

**Lean map.** `Green007.Proofs.valuesToGreedy : Green007.Obligations.valuesToGreedy`. Solution.lean lines 44–116. Target in Green007.lean at line 120. Direct project dependency V4. The pair transfer is local to C2. This argument assumes an increasing enumeration and does not rely on E1 or E2.

## E1. Existence of a greedy sequence

**Target.** There exists a function on naturals satisfying the one-based greedy predicate.

**Draft argument.** First, a predicate on naturals that has a witness has a least witness. Apply strong induction to a given witness. If there is a smaller witness then use the induction hypothesis there. Otherwise the given witness is least.

By E2, for every t there is a member of U strictly above t. Apply the least-witness argument and choose such a least member f(t) for each t. Define u(0) = 0 for this construction and u(i + 1) = f(u(i)). The value at zero is just a starting point for the recursion. All positive-index terms are members. Each step strictly increases, so induction gives both strict increase on positive indices and u(i) ≥ i.

To show that no member was omitted, fix x in U. There is an index i with x ≤ u(i), since i = x works. Take the least such i. V4 excludes x = 0, so i is positive. Write i = k + 1. Minimality gives u(k) < x. The defining least-member property at u(k) then gives u(k + 1) ≤ x, while the choice of i gives x ≤ u(k + 1). Hence u(i) = x. We now have exact enumeration, and C2 yields the greedy predicate.

**Lean map.** `Green007.Proofs.greedyExists : Green007.Obligations.greedyExists`. Solution.lean lines 119–162. Target in Green007.lean at line 111. Direct project dependencies E2, C2 and V4. The witness is constructed in a proof using Lean's permitted classical choice. No algorithmic efficiency or numerical computation is asserted.

## Limits

These arguments do not include the converse C1 for an arbitrary greedy function, uniqueness of greedy functions on positive indices, the other counting or indexing results, a density estimate, convergence or Fourier behavior. The proposed proofs do not use any of those results as assumptions. No inference about priority, publication or peer review is intended.
