# Construction01 | Proposed proof text

**Exploratory author draft dated 17 December 2026.** The following arguments are proposed only for V1–V4 of [the registered inventory](claims.json). All notation refers to the [fixed module](Green007.lean). Neither the translation nor this draft has independent approval here. These are possible manuscript sections, with locators for the Lead. See [the source record](Sources.md).

## V1. Table size

For every natural number N, the table through N has N + 1 entries.

**Draft argument.** At stage zero the array consists of the single false bit at index zero. If the table at n has size n + 1, the recursion at n + 1 pushes exactly one bit. The size therefore becomes (n + 1) + 1 by the array push law [Lean, Array]. This gives the proposed formula by induction.

**Lean correspondence.** `Green007.Proofs.tableSize : Green007.Obligations.tableSize`. [Solution.lean](Solution.lean), lines 7–11. The definition of the target is at line 99 of Green007.lean.

## V2. Preservation of earlier entries

For natural x ≤ N, reading index x at stage N gives `ulam x`, the bit read at the same index at stage x.

**Draft argument.** Fix x and induct on the evidence that x ≤ N. At N = x the statement is the definition of `ulam`. In the induction step x ≤ n. By V1, x is strictly below the size n + 1 at which the new bit is appended. The optional lookup after a push changes only at the old size [Lean, Array]. Thus the lookup at x returns exactly its previous optional value. Taking the same default false on both sides preserves equality. Apply the induction hypothesis. This includes x = 0.

**Lean correspondence.** `Green007.Proofs.prefixStable : Green007.Obligations.prefixStable`. Solution.lean, lines 14–24. Target line 102. Uses V1.

## V3. Counting one representation

For every Boolean membership function s on the naturals and every natural x, the count is one if and only if there is exactly one pair of positive members a < b summing to x.

**Draft argument.** Let H be the filtered list from `repCount s x`. The unfiltered range is 0 through x−1. For a in H the tests give 0 < a < x−a and both membership bits. The range bound gives a + (x−a) = x for natural subtraction. Conversely, if (a,x−a) is a valid pair, positivity of x−a forces a < x, so a is in range and passes every test. For any valid pair (a,b), the equation a + b = x gives b = x−a. Thus each valid pair gives an entry a of H with a determined partner. The order excludes a repeated summand and does not count the reverse ordering.

If H has length one it is a singleton [Lean, List]. Its entry gives a valid pair. Every valid pair must start at that same entry, and the partner is determined, proving uniqueness. Conversely, given a unique valid pair (a,b), a occurs in H and every entry of H must equal a. The original range contains no duplicates and filtering gives a sublist, so H has no duplicates either. The count of a in H is therefore one. Since every entry equals a, that count equals the length of H [Lean, List].

**Lean correspondence.** `Green007.Proofs.oneRepresentation : Green007.Obligations.oneRepresentation`. Solution.lean, lines 27–62. Target line 105. The local arguments `asPair` and `fromPair` are inside V3. There is no assumption about s at zero or about s arising from the table.

## V4. The value rule

For every natural x, the membership bit is true exactly when x is 1, x is 2, or x > 2 and there is exactly one pair of distinct positive members ordered increasingly with sum x.

**Draft argument.** At zero the bit is false and all three alternatives fail. At x = n + 1 the size formula V1 places the new bit exactly at x. Read that bit with the push law [Lean, Array]. It is the disjunction of the two seed tests and the test for exactly one representation in the stage n table.

To compare counts, fix a in the range from 0 to x−1. Then a ≤ n. If a > 0, natural subtraction gives x−a < x and hence x−a ≤ n. Apply V2 to both lookups. If a = 0 the positivity test already fails, so a lookup at x cannot affect acceptance. The filter predicates agree throughout the range. Consequently the filtered lists and their lengths agree [Lean, List]. Apply V3 with s equal to the full membership function. For x = 1 or 2 the corresponding seed test holds. In the remaining successor cases x ≥ 3, so the guard x > 2 holds.

**Lean correspondence.** `Green007.Proofs.valueRule : Green007.Obligations.valueRule`. Solution.lean, lines 65–94. Target line 108. Uses V1, V2 and V3. The stage equation and equality of counts are local arguments.

## Scope

All uses of uniqueness in these four targets concern value pairs with strictly increasing positive summands. These drafts do not identify the table with the range of an independently constructed greedy sequence. They do not address existence, unboundedness, the counting correspondence, either density question, or Fourier behavior. No experimental result or search output is used as a premise.
