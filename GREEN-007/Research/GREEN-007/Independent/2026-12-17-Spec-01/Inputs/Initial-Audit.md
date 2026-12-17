# GREEN-007 | Initial independent AI audit

**Verdict, 17 December 2026.** The brief correctly identifies the classical sequence and separates positive natural density from a lower bound. The Fourier question remains open-ended. A fixed nonzero real frequency alone is an inadequate safeguard. No formal target is approved.

Peer Reviewer, internal AI. This is a preparatory scope review for revision 0.1. All mathematics remains exploratory and unverified. No human peer review is documented here.

## Review boundary

1. Read the shared standard and template, then [Green, p. 5, Problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5), [Steinerberger v6](https://arxiv.org/pdf/1507.00267v6) and [OEIS A002858](https://oeis.org/A002858). Saved [the independent translation](01-Independent-reading.md) and [comparison predicates](IndependentRule.lean) before consulting the brief. Source references and reading limits appear in the translation.
2. Captured [Research.md as read](02-Research-at-review.md) at 11:17:44 CET and compared lines 7–18. Then checked the [user's catalogue record](https://www.unsolvedmath.com/problems/GREEN-007) at 11:18:09 CET. Its original-source link points to Green. The quote in line 9 matches the two questions on the catalogue page. Green's own second question has slightly different wording. Both source displays omit an explicit strict lower bound on the next term. The brief identifies the added convention accurately.
3. No consultation with proof authors. No project proof or reference file, claim inventory, new literature claim, paper or release package reviewed. No work on a solution. Cross-checks below apply to these exact bytes only.

| Reviewed item | SHA-256 |
|---|---|
| Research.md revision 0.1 | `7a054939aaa952fc664372f6f6134a6cb32b224a74f78467dcfd01d0f6742519` |
| Independent reading | `ecf47058413a3980bb762f9356b61568ef101f5646a6af578118ca5a380578ae` |
| IndependentRule.lean | `57bfb8f170ec8442ba0dc9cadc72f4f480ffa7edacaa3764adb3b32703144d6f` |
| First inventory, including sources and standard | `49bf519c2464532d736ed4a6c0297040122774d0e743eab30575b17e98ac7109` |

## Decisions and objections

**R1. Recurrence, line 11. No objection to the prose.** Retain the strict increase convention and identify it as a clarification. The displayed initial terms, seed, distinct unordered pairs and minimum agree with the independent reading. In the future reference, compare the actual definition of “unique” and the minimum, including eligibility of the selected output. For one-based indexing over all naturals, an unconstrained value at index zero must neither enter the range nor invalidate a uniqueness assertion about functions. Use positive indices, canonicalize zero or restrict equality to the intended domain.

**R2. Nonvacuity, open proof obligation.** Check actual total existence, uniqueness or canonical identification, positivity and strict increase. A universal implication with an uninhabited recurrence predicate would pass vacuously. A uniqueness statement without existence is insufficient. Verify any prefix generator or executable decision procedure against that recurrence. Do not insert existence or a desired growth or phase bound as a free assumption of the main result.

**D. Green007.positiveNaturalDensity, line 15. Appropriate primary reading.** Require a single positive real limit along all positive integer cutoffs. The brief counts indices, while the independent comparison counts distinct values. Verify that strict increase ensures no repeats and that every eligible index is included in any finite implementation of the count. Check casts before division and what happens at cutoff zero. For a negative answer, negate the positive-limit proposition for the actual sequence. Do not substitute absence of a proposed rate or a failed estimate.

**L. Green007.positiveLowerDensity, line 16. Appropriate separate lower-bound target.** Compare against exactly

```text
∃ q N₀ : ℕ, 0 < q ∧ 0 < N₀ ∧ ∀ N : ℕ, N₀ ≤ N → N ≤ q * A u N
```

Check multiplication in unbounded naturals and that q is fixed before N. The brief uses a reciprocal-integer bound. If a manuscript identifies this with a real liminf or derives D from further assumptions, require separate checked statements and all hypotheses. A lower bound alone leaves the convergence requirement open.

**F1. Green007.fixedFrequencyBias, line 17. Objection open for target selection.** A nonzero real still permits a whole turn, e.g. 2π. Rational turns can test residue classes. For an infinite bias claim identify the phase modulo 2π, exclude a trivial character, and address periodic alternatives. For an aperiodic signal a candidate requirement is irrationality of α/(2π), to be proved for the selected witness. A targeted result should justify a predeclared neighborhood in radians. A claim at some unrelated frequency must remain separate. The earlier decimal and the later reported interval in S §2.3 differ. Neither can serve as an axiom or a certified localization.

**F2. Strength of the proposed explanation, open.** Assign distinct names to distinct assertions. Record whether the mean is signed, uses modulus, converges or reaches a bound only along a subsequence. For example, an eventual negative bound would ask for a fixed admissible α and some η > 0 such that every sufficiently long prefix has cosine mean ≤ −η. This is only a possible partial target. A limiting first moment and a limiting probability distribution require different checks. In particular, use the same α and probability measure for every continuous test, full-sequence convergence, nonuniformity and absolute continuity if claiming the law suggested by S. Test any claimed support gap, eventual sign restriction, shape, harmonic spectrum or mechanism separately. Record what follows specifically from the recursion. Neither Green nor the catalogue chooses a unique theorem defining “explain.” F1 and F2 do not block discussion of D or L.

**S1. Source fidelity, pending for documentation.** Preserve the archive's quoted questions separately from Green's text and the project’s clarified recurrence. If claiming a verbatim record of the complete original, include the missing original definition with its locator and attribution in the internal source register. The brief alone paraphrases that part. The catalogue's 17 August 2026 triage is dated background only. No present-day status, priority, corrections search or source-reuse rights assessment is certified by this review.

## Disposition for reconciliation

No objections were returned by an author or resolved through revisions in this review. No formal approval, no approved Challenge.lean hash, no decision on a proof and no permission to mark a project review box complete. The [Lean log](01-elaboration.txt) records successful elaboration of **definitions only** using Lean 4.37.0. It proves no existence or other assertion. The D, L and F checklists are specifications, not compiled theorems.

For the next review obtain the exact Challenge.lean, all definitions and imports, dependency pins, claim names and scope. Inspect unfolded types, implicit arguments, instances and any assumptions against R, D, L and the selected F target. Record individual objections, author responses and retests against dated hashes. Only then consider reference approval. Proof review still requires both clean runs, all six checkers, axiom and coverage checks, the final editable paper and rendered PDF, citations and reproducible evidence package under the shared standard. Reassess every affected item after changes.

**Signed, Peer Reviewer (AI), 17 December 2026.** Initial reconciliation only. See [process notes](Process.md) and [input hashes](01-inputs.sha256).
