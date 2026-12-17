# GREEN-007 | Independent reading 1

17 December 2026, Europe/Stockholm. Peer Reviewer, internal AI. Exploratory specification only. No human assessment, formal reference approval or mathematical result. Prepared from the sources below before opening the project brief, catalogue record or any project Lean file. The matching Lean file is a comparison aid, never a proof dependency.

## Reading the question

[Green, p. 5, Problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5) asks two things about the **same classical Ulam sequence**. Does its set of values have positive density? What accounts for the observed structure of the phases of its terms? The comments identify a frequency close to 2.5714474995 in radians and cite [Steinerberger, pp. 1–5](https://arxiv.org/pdf/1507.00267v6). They prescribe no error interval, limiting law or definition of explanation. Treat the later remarks on Dickson and Queneau as separate questions about other rules. Use no other seed, nonrepresentation rule or gap-periodicity target for these two questions.

### R | What to compare in Lean

Use a total function `u : Nat → Nat`. Position `i` represents Green's one-based term number `i+1`. Seed `u 0 = 1` and `u 1 = 2`. For **every** prefix length `n ≥ 2`, the next value `u n` must itself qualify and be the least qualifying natural number. Qualification of `x` requires both conditions.

1. `u (n−1) < x`. Green’s printed recurrence leaves this implicit. At the prefix 1, 2, 3, a literal unrestricted search would still admit 3 via 1 + 2, whereas Green lists 4 next. This is a diagnostic for the wording, not a certified computation. [OEIS A002858, name field](https://oeis.org/A002858) specifies the strict bound.
2. There exists exactly one **pair** `(i,j)` with `i < j < n` and `u i + u j = x`. Uniqueness compares the entire pair with every competing pair. Order the indices to exclude reversal. Do not count doubles, include the output as input, restrict to pairs using the last term, or count distinct sums after erasing multiplicities.

[IndependentRule.lean](IndependentRule.lean) uses `n = k + 2` so there is no predecessor underflow. Check that the formalization enforces positive values and strict increase throughout. Diagnostic cases from Green’s prefix include the first step, exclusion of a repeated old value, and rejection of 5 after 1, 2, 3, 4. A finite match cannot certify the recursion.

**Nonvacuity.** Require checked existence of a total sequence satisfying R and identification of a unique sequence (or checked construction, correctness and canonical identification). For a predicate, compare both `Canonical` and `∀ u, IsUlam u → P u`. The latter alone can be vacuous. For a negative answer use the property `fun u => ¬ P u` inside the same scope. Negating the entire scope could instead reject existence. Check all additional hypotheses separately. Demand a checked bridge for changed indexing, an alternative algorithm, a set definition, or different normalizations. An arbitrary fallback for a missing next term requires a proof that it is never used. Never require candidates for empty or singleton prefixes.

### D | Density checklist

Use the set of values `Set.range u`. For each positive natural cutoff `X`, count **integers** in `Finset.Icc 1 X` belonging to that range, once each. Call the cardinality `A u X`. Let `d u X = (A u X : ℝ) / (X : ℝ)`. Explicitly use real division, actual membership and all cutoffs. The value at zero is irrelevant to a limit at infinity. A search among the first X terms, inverse-growth statement, count of indices, or limit along sequence values needs an exact connection to this count.

| Reading | Lean-style obligation for the canonical u | What must be visible |
|---|---|---|
| D1. Positive natural density, preferred | `∃ δ : ℝ, 0 < δ ∧ Tendsto (d u) atTop (𝓝 δ)` | A single positive limiting value. In epsilon form, every positive tolerance has a cutoff after which **every** X is within that tolerance of δ. |
| D2. Positive lower density | `∃ c : ℝ, 0 < c ∧ ∃ X₀ : ℕ, ∀ X ≥ X₀, c ≤ d u X` | Uniform eventual lower bound. If stated via liminf, check the exact bridge and hypotheses. No convergence is requested here. |
| D3. Weaker evidence | Fixed positive bound at arbitrarily large cutoffs, or values for finitely many X | Distinguish upper density, finite observations and any bound that shrinks with X. None certifies D1 or D2 by itself. |

Green does not specify which density. Steinerberger §1 connects Ulam’s question with asymptotic density, supporting D1 as the conservative primary reading. Preserve D2 separately. A negative D1 claim should negate the existence of a positive limit. Distinguish a proved zero limit from failure of the limit to exist. Do not replace the question by a disjunction with its negation or by positivity conditional on an unproved limit hypothesis.

### F | Fourier checklist

Use the circle `T = ℝ / (2πℤ)` with its Borel sets and normalized uniform probability `m`. For fixed real `α`, take `θ j = [α * (u j : ℝ)]` in T, in radians. A model in turns must use `α/(2π)`. Average over indices `j < N`, counting repetitions, with weight `1/N` for `N ≥ 1`. Averages up to a value cutoff with a different denominator need separate justification.

**Proposed distribution specification F-law.** Choose **one** real α and **one** Borel probability μ on T, both independent of N, the test function and tolerance. Require `μ ≪ m` (absolute continuity, zero mass on uniform null sets), `μ ≠ m`, and for **every** continuous real-valued test function g on T,

```text
Tendsto (fun N => (∑ j ∈ Finset.range N, g (θ j)) / (N : ℝ))
        atTop (𝓝 (∫ t, g t ∂μ))
```

These lines are a specification, not compiled Mathlib code. Use the full limit, not a selected subsequence. A CDF formulation needs consistent endpoints, wrapping and a checked connection. Specify the frequency separately. For identification of the observed signal, predeclare a meaningful interval in radians near the observation, with units and source, and keep it fixed. For an unrestricted version distinguish existence somewhere from localization. To guard against simple periodic artifacts for a weaker target, require `Irrational (α / (2 * Real.pi))` or justify an adequate alternative. Irrationality of α alone tests the wrong ratio. If asserted for the observed signal it is a proof obligation, not a premise to grant. Avoid zero frequency, multiples of 2π and a freely fitted α depending on N.

| Candidate observation | Exact distinction for later review |
|---|---|
| Finite cosine signs | Steinerberger p. 1 reports a test at the printed decimal on the first 10⁷ terms with exceptions by **value** 2, 3, 47, 69. This is a reported finite experiment, not an infinite assertion or a verified prefix. |
| First cosine coefficient | For the same fixed α, set C(N) to the mean of cos(α u j) for j < N. A full limit `C(N) → c < 0` addresses a negative signal. A bound on a subsequence, a large absolute value or an unspecified nonzero harmonic is a different target. A coefficient alone need not supply a law. |
| Distribution | Failure of uniformity does not specify convergence to a single measure. Require the probability law, full convergence, nonuniformity and absolute continuity separately for F-law. Record separately any assertion about the sign or size of the first moment. |
| Concentration and support | If claiming a gap, require e.g. a nonempty open arc of zero μ-mass. If claiming a semicircle, specify the exact arc or `μ {t | cos t > 0} = 0`. “Supported on a subset” alone is vacuous. A limiting mass statement gives no finite list of exceptions. Eventual strict negativity, an exact exception set, the plotted shape and higher harmonics are distinct requests. |
| Explanation | State which features are explained, how the recurrence enters and which features remain unexplained. A conditional consequence of the postulated law leaves that law open. A frequency-localized law is a proposed interpretation, not a uniquely specified theorem in Green. |

Steinerberger §2.1–2.3 and Table 1 distinguish the approximate frequency from the approximate normalized first coefficient (about −0.794). Page 4’s nearby notation for c₁ appears inconsistent with that table. Page 3 gives a later empirical interval `2.57144749846 < α < 2.57144749850` attributed to McCranie, differing from the earlier decimal. Do not assume either estimate, treat the printed digits as an exact infinite frequency, or infer a certified tolerance. Section 2.5's question on other natural sequences is outside scope.

## Evidence and limits

- **G**. Ben Green, *100 Open Problems*, author's Oxford PDF, p. 5 and bibliography pp. 60–61 [288], [299]. PDF creation metadata 30 January 2026, not an inferred publication date. [Original](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf). Source of both questions and initial terms.
- **S**. Stefan Steinerberger, *A Hidden Signal in the Ulam Sequence*, [arXiv:1507.00267v6](https://arxiv.org/abs/1507.00267v6), 6 July 2016, pp. 1–5, abstract, §1, §§2.1–2.3, Fig. 3, Table 1, §2.5 and references p. 9. [Journal record](https://doi.org/10.1080/10586458.2016.1204638), *Experimental Mathematics* 26(4), 460–467 (2017), online 13 September 2016. [Crossref](https://api.crossref.org/works/10.1080/10586458.2016.1204638) confirms metadata. Textual and equation checks use v6. Journal text not compared in full.
- **O**. N. J. A. Sloane, *Ulam numbers*, [OEIS A002858](https://oeis.org/A002858/internal), revision 314, 21 August 2026. Name and offset used for the conventional next-term rule only.
- **U**, indirect. S. M. Ulam, *Problems in Modern Mathematics* (New York, 1964), G [299], S §1 and [28]. The attribution to the preface is from S. The book was not independently examined.

Accessed 17 December 2026. Public sources used to set review criteria only. No solutions, novelty search, experimental reproduction, new proofs, project imports or independent proof checks. Each proposed mathematical statement and any claimed equivalence remains unverified. No approval or signature on a project target. Source bytes and review aids are identified in `01-inputs.sha256`. Retain access records instead of redistributing source copies without clearance.
