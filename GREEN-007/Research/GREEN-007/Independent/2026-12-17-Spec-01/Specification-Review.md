# GREEN-007 | Second independent specification review

**17 December 2026 · Peer Reviewer (AI) · Revision 1 of this review · Candidate 0.1**

**Request revisions to the claim inventory.** I found no mismatch in the proposed greedy rule, count interval, strict cut endpoints or lower-bound quantifiers. The inventory still lacks explicit positive-index uniqueness, the change of indexing and the link from the cut limit to the positive real limit in the brief. I give no formal approval. All mathematical identifications below are review criteria, exploratory and unproved.

The [candidate](Inputs/Formal/Spec/Green007.lean) matched the requested SHA-256 `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464`. Its clean build and default kernel replay succeeded. All 34 explicit declarations are definitions. The [map](Inputs/Formal/TargetMap.json) has two questions, each with a positive and a negative target, and twelve unproved obligations. All 14 line references, declaration names, proposed types and polarities checked out. No theorem was submitted. [Reproduction and hashes](Reproduction.md) identify the exact inputs, commands and scope.

## 1. Which sequence is specified?

I compared [Green, p. 5, Problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5) with the previously frozen [independent rule](Inputs/IndependentRule.lean), then inspected lines 11–54 and 90–124 of the candidate. I use u for the candidate and v for the independent sequence.

| Check | Finding |
|---|---|
| Origin | The intended relation is `v k = u (k + 1)`. The first two terms occur at 1 and 2 in u, at 0 and 1 in v. For a prefix of length n ≥ 2, the output is `u (n+1)` or `v n`. No step is demanded at lengths 0 or 1. |
| Unique sum | `IndexPair` uses 1 ≤ i < j ≤ n. Compare with indices i−1 < j−1 < n in v. `UniqueIndexSum` requires existence and equality of **both** coordinates of every competing pair. Reversal and the diagonal are excluded. |
| Minimum | `Increasing` supplies strict advancement. `Greedy` tests the selected next value and disallows every eligible integer in the open gap. The independent reading asks for an eligible minimum. This is the intended comparison. Green leaves advancement implicit in the displayed rule. The prefix and [OEIS A002858](https://oeis.org/A002858) support the clarification. |
| Zero | `u 0` is free. No seed, increase, pair, enumeration or C3 rank test uses it. In contrast, the membership table fixes **value** zero to false. These are different conventions. Avoid `Set.range u`, a sum starting with `u 0`, or full function uniqueness for an unconstrained u. |

**Revision R1.** Add a named uniqueness target alongside E1, such as

```lean
∀ u v : Nat → Nat, Greedy u → Greedy v → ∀ i : Nat, 1 ≤ i → u i = v i
```

Here both binders denote one-based representatives. Neither uniqueness of a pair nor existence of a function states this assertion. C1–C3 may support a derivation, but a checked conclusion is still needed. If full function uniqueness is preferred, first fix a value at index zero or use the shifted sequence. Do not write `∃! u, Greedy u` unchanged.

**Revision R2.** Record the indexing correspondence in both directions. Compare `Greedy u ↔ IsUlam (fun k => u (k+1))` and ensure every independent sequence has a representative. The target `∀ v, IsUlam v ↔ ∃ u, Greedy u ∧ tailSeq u = v` states the exact image. The [supplementary Lean signatures](ReviewSignatures.lean) give typed alternatives and diagnostics. They contain no proofs. A direct checked identification with the canonical reference can replace redundant intermediate statements. Keep review modules out of the solution dependency chain.

## 2. Value recursion, nonvacuity and counts

These are acceptable **proposed** interfaces. Every row still needs proof if retained. An intermediate result about the table must keep its own scope until the correspondence is established.

| Map | What must be checked |
|---|---|
| V1–V2, lines 99–103 | Size N+1 and stability including x = 0 and x = N. The lookup fallback is false. Justify valid indices for the queried output and for both summands actually counted in the preceding table. |
| V3, lines 105–106 | For every Boolean s and every x, exactly one smaller positive summand passing the filter corresponds to exactly one positive pair a < b summing to x. Check natural subtraction, both membership bits, exclusion of zero even when s 0 is true, equal summands and duplicate counting. This only tests count **equal to one**. A formula for every multiplicity needs its own statement. |
| V4, lines 108–109 | For all x including 0, 1, 2, identify the computed bit with the two seeds or the unique-value rule above 2. The use of final membership in this statement must be justified from the prefix computation. |
| E1–E2, lines 111–115 | Exhibit a total greedy sequence and establish unbounded true entries. These are distinct assertions. Existence of a recursive array alone does not discharge either. Check that the proof dependencies do not assume one another in a circle. |
| C1, lines 117–118 | Every greedy u must cover exactly the table members on **positive** indices. `Enumerates` has an internal iff for every x, so both inclusion directions are present. |
| C2, lines 120–121 | Every strictly increasing positive-index enumeration of all table members must be greedy. Keep the increase hypothesis. Mere range equality would allow rearrangement or repetition. C2 is conditional. To use it nonvacuously establish an increasing enumeration, for example through checked E1 and C1. |
| C3, lines 123–124 | For every greedy u, cutoff N and positive i, the rank test is `i ≤ A N ↔ u i ≤ N`. Both sides are inclusive. This is a useful exact characterization including N = 0. It is not an explicit cardinality equality. |

**Revision C.** Lines 30–33 form A by filtering offsets 0 through N−1 at values 1 through N. This matches the resolution in [Research.md, line 63](Inputs/Research.md). Line 15 still introduces A by counting indices. Reconcile the two descriptions in the brief and map. If retaining both formulas, register the checked cardinality consequence for every N, with positive-index coverage, finiteness and no duplication. The optional `indexCard` and `valueCard` interfaces avoid implicit finite-set conventions. A checked derivation from C3 and the range facts is sufficient. There is no need to change the count implementation. Replacing a count by an inverse-growth or subsequence limit would require a separate transfer.

## 3. Strict cuts, real limits and lower bounds

**D, lines 62–86.** The draft uses exact rational division after casting both naturals. `RealCut` requires a nonempty proper lower set without a greatest member. For the intended reading `d a` means a < δ. Membership of 0 expresses strict positivity. The auxiliary `Above d b` requires some rational r outside d with r < b. Preserve this guard. At a rational endpoint t, the intended upper test is t < b. Merely requiring b outside the cut would admit b = t and incorrectly demand an eventual strict upper bound at the limit itself. The rational-endpoint signature in the supplement is only a diagnostic.

The cut is selected once, before both endpoints. Each interval gets one positive threshold for **all** later N. Division at zero is irrelevant. `Converges` alone does not enforce a valid cut. D and the nonconvergence assertion G2 correctly pair it with `RealCut`. No requirement that the limit be rational appears in D.

**Revision D.** The [draft README, line 24](Inputs/Formal/README.md) acknowledges the missing real-number connection. The project already phrases D as positive real convergence, so register this transfer before making that claim. The following is the requested type in mathematical notation, not compiled code. Write R(C,N) for (C(N) cast to ℝ) / (N cast to ℝ).

```text
PositiveNatural C ↔ ∃ δ : ℝ, 0 < δ ∧ Tendsto (R C) atTop (𝓝 δ)
```

Specializing to C = A suffices for D alone. A reusable version may cover every count claimed in the paper. For witness-level claims, relate a valid d to a real δ by `∀ a : ℚ, d a ↔ (a : ℝ) < δ`, account for cuts from reals and reals from cuts, verify `Above d b ↔ δ < (b : ℝ)`, positivity, casts of ratios for N > 0, and equivalence of the interval and real convergence tests. A direct checked iff can subsume these steps. A bridge limited to positive limits cannot by itself transfer G2's **absence of any limit**. If reporting G2 over ℝ, cover that assertion too. Keep any added real-analysis dependencies pinned and reviewed. No real-number library was loaded in this audit.

**L, lines 59–60 and 83.** Keep as written for the brief's integer formulation. Positive q and N₀ are chosen before N, and every N ≥ N₀ must satisfy N ≤ q·A(N). This is an eventual uniform bound. No convergence is supplied. If reporting the real formulation, check its equivalence with `∃ c : ℝ, 0 < c ∧ ∃ N₀ ≥ 1, ∀ N ≥ N₀, c ≤ R(C,N)`. If using liminf, register the liminf equivalence and its boundedness conditions for the relevant count. Do not require these extra presentations merely to state the integer question.

**G1–G3, lines 126–142.** G1 is the proposed implication from D to L for Boolean sets. G2 asks for one such set with L and no cut limit, without identifying it with the Ulam set. G3 asks for D iff L and the stated Cauchy criterion. Its strict cross-product test has the intended orientation for a difference below 1/k. The universal **ordered** pair M,N includes the reverse test at the same positive threshold. None of these three statements is proved. They neither select an answer to D or L nor replace the real-limit transfer. A negative D answer negates the complete existential and need not identify a zero limit.

## 4. Fourier scope, ambiguity only

The revised interval and irrational-turn requirement in Research.md line 63 address the earlier trivial-frequency concern. The interval is a project choice made after finite observations. Green gives no exact tolerance. Before registering any target, resolve the following.

- Bind **one** real α in the open interval (2.57144, 2.57146) radians per integer, with α/(2π) irrational. Quantify existence for an unconditional claim. Use the same witness across conclusions claimed about the same signal. Independent existential claims may select different frequencies.
- For a uniform negative bias specify some fixed η > 0 and positive N₀ such that for every N ≥ N₀ the mean of cos(α u j) over **j = 1,…,N** is at most −η. Distinguish this from eventual negativity without a fixed margin, a negative limit, or averaging by value cutoff.
- For a distribution choose the circle, normalized uniform probability, multiplicities and full weak convergence to one probability for every continuous test. State nonuniformity separately. Decide whether absolute continuity, a support gap or particular moments are included when referring to [Steinerberger, pp. 1–5](https://arxiv.org/pdf/1507.00267v6). State independently what would count as an explanation from the recursion. No such target is present in the candidate.

## Decision record

The original objections on the advancement convention and distinction between D and L are addressed in wording. R1, R2, C and D above remain open at the level of checked correspondence. The Fourier criteria remain a proposed scope. No author response to this review or repair retest has occurred. No P1/P2 audit, solution development, six-checker proof comparison, paper review, priority assessment or human review was performed. Recheck revised sources, maps and exact references by hash before considering approval.

**Signed 17 December 2026, Peer Reviewer (internal AI).** Specification review completed. No mathematical claim certified.
