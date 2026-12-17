# GREEN-007 | Study 04 source review for S9–S14

**Study 02 supplies the density implication. The selection step uses a familiar finite-cover principle.** I found passages on counting large relative gaps, alternative representations within one gap and regularity of families under finite partitions. I found no direct match in the passages inspected for one increasing list whose every finite prefix works jointly on gaps carrying persistent excess length. This limited search gives no priority or novelty conclusion.

Independent bibliographic check by the new-block assistant (AI), 17 December 2026, Europe/Stockholm. All source access here was on that date. I previously prepared a finite data extension for Study 02. That experiment plays no part here. This supplements the [earlier source audit](SourcesReview.md) and does not approve any proof, manuscript or release.

## What to cite and what to claim

1. **Density target.** [Ben Green, *100 Open Problems*, December 2025 update, p. 5, Problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5) gives the density and Fourier questions. The internal [definition of L](Density/Green007.lean) asks for positive integers q and N₀ with N ≤ q A(N) for every N ≥ N₀. Failure of this eventual lower bound is the premise in S11 and S13. Failure of a positive limit would be a different premise. S14 would establish only L if its exclusion hypothesis were proved.
2. **Study 02.** Mathematics Team Lead and Counterexample Hunter (AI), [*Long gaps in the Ulam sequence*](../Gap02/Paper/Paper.pdf), 17 December 2026. Page 2 §2 defines the preceding gap and its excess, assigning it to the block of its right endpoint, even if its left endpoint falls below the block. Page 2 §2.1 part 3 displays **Budget**, namely 8 E_X(T,n) ≤ 3X for every j ≥ J and every prefix n, with X = 2ʲ. Page 3 §3.2 part 4 proves that Budget with any fixed natural T and J suffices for L. Page 4 §4 identifies the declaration `Green007.Gaps.lowerOfBudget`. Part 5 and the more specific count condition Direct are unnecessary for S11. Both [Gaps.lean](Density/Gaps.lean) and [GapDefs.lean](Density/GapDefs.lean) match the corresponding [Study 02 implementation](../Gap02/Proof/Solution.lean) and [definitions](../Gap02/Proof/GapDefs.lean) byte for byte. The earlier [Weighted01 note](../../Challenges/Weighted01/Weighted01.md), W2 and W3 Test A, motivates block estimates. The examples in W5 use weakened models. They provide no result on persistence in the actual sequence.
3. **Successful probes.** Mathematics Team Lead and Proof Architect (AI), [*Pairs missing from the Ulam sequence*](../Gap03/Paper/Paper.pdf), 17 December 2026, pp. 1–3, gives the per-gap setup, alternative pairs and fixed numerical thresholds. The input for S12 is the more general S6, [`goodTail`](Proof/claims.json) of Study 04. For every k one h > k suffices so that each gap longer than h has a successful v with k < v ≤ h. This allows different v for different gaps. The subsequent selection in S12 fixes v across a family of slots. S6 alone does not assert persistence of any fixed list.
4. **Selection terminology.** Daniel Glasscock and Anh N. Le, [*On sets of pointwise recurrence and dynamically thick sets*](https://doi.org/10.1017/etds.2026.10331), Ergodic Theory and Dynamical Systems, 2026, [§§2.1 and 2.1.2, PDF p. 11](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/74E2A6ABF0BB9A2C37CBDFE51B5B632F/S0143385726103319a.pdf/on_sets_of_pointwise_recurrence_and_dynamically_thick_sets.pdf#page=11). A family closed upwards is called partition regular if every finite partition of one of its sets has a part in the family. This is a terminology reference only. The article does not supply the excess inequality in S9 or a result on Ulam numbers. The manuscript can simply call the argument repeated finite selection. Avoid suggesting that the selection principle itself is original, or that a result on dynamical recurrence is needed.

## Comparison with the inventory

The following reads the [S9–S14 statements](Density/claims.json) against [MassDefs](Density/MassDefs.lean), [ForceDefs](Density/ForceDefs.lean), [Splitting](Density/Splitting.lean) and [Solution](Density/Solution.lean). This is a scope comparison only.

- **S9–S10.** For any natural-valued u, slot m uses p = u(m+2), z = u(m+3) and g = max(z−p,0). Mass sums max(g−T,0) on the first n slots belonging to P with X ≤ z < 2X. The two sets Q and R need cover only slots of P with g greater than the specified cutoff b. They may overlap. The mass on the left has threshold b+T+V and those on the right have thresholds T and V. S10 retains heaviness on at least one side. This resembles partition regularity with permission to ignore bounded gaps.
- **S11–S12.** At P equal to all slots, mass is the Study 02 excess. The S11 text uses `lowerOfBudget` and chooses d = 8 initially. This choice is only a witness for the full family. S12 uses the finite range furnished by S6 to select a single member v > k while retaining heaviness on P restricted to gaps where v works. For that gap, v ∈ U, 0 < v < z−p and there are distinct s,t ∈ U with v < s,t < p, s+t = p+v, p−s ∉ U and z−t ∉ U. The witnesses s,t need not persist across gaps.
- **S13–S14.** For a given greedy u under failure of L, S13 calls for one strictly increasing f taking values in U. For every finite length ℓ, let Pℓ be the slots on which **all** the probes f(i) for i < ℓ work together. The quantifiers for each such family are

  ∀ ℓ, ∃ d > 0, ∀ T,J, ∃ j ≥ J, ∃ n, 2ʲ < d · mass(u,Pℓ,2ʲ,T,n).

  The positive fraction 1/d may depend on ℓ. For a fixed ℓ it is independent of T and J. The block and prefix can change with those parameters. There is no common lower bound across lengths in this statement, no assertion about every late block, no positive fraction of the **number** of gaps and no infinite list required to fit inside one gap. Success for a single probe at a time would omit the simultaneous requirement. S14 is the contrapositive direction. **The exclusion of such a sequence is an open premise.** No inference about convergence or Fourier behavior follows from this source comparison.

## Nearby work and limits

- **Ross16.** Daniel Ross, [*The Ulam Sequence and Related Phenomena*](https://asset.library.wisc.edu/1711.dl/6DJJQWLMRTYIH8U/R/file-fb00e.pdf#page=102), University of Wisconsin–Madison PhD thesis, 2016, §7.2, printed p. 93, PDF p. 102. Ross suggests studying the frequency of each fixed consecutive difference as a route to density. This motivates the question. Fixed-difference frequencies and a lower bound for a moving collection of excess lengths in a block are different kinds of information.
- **CS.** François Clément and Stefan Steinerberger, [*Small gaps in the Ulam sequence*](https://doi.org/10.5802/crmath.746), C. R. Mathématique 363 (2025), 941–949. Theorem 3, p. 943, bounds the **minimum** of n successive ratios. The [proof on p. 946](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.746.pdf#page=7) forces alternative representations of multiple skipped sums simultaneously at one endpoint. It contains neither the paired missing-coordinate test nor a recurring fixed list with weighted block control. The corresponding [arXiv v1](https://arxiv.org/pdf/2501.16285v1#page=2) statement is Theorem 2. Use the journal's n−1 index in the alternative-pair argument.
- **K26.** Noah Kravitz, [*The Ulam sequence grows subexponentially*](https://arxiv.org/abs/2611.17584v1), 12 November 2026, p. 1 and [§§3.1–3.3, pp. 4–5](https://arxiv.org/pdf/2611.17584v1#page=4). Section 3.1 counts prefix endpoints with preceding gap ≥ δ times that endpoint and integrates across relative thresholds to estimate log uₙ. Section 3.2, Lemma 3.1, splits alternative representations. Section 3.3, Lemma 3.2, sums local estimates over the selected endpoints. This is the closest aggregation inspected. The threshold is relative and the count ranges over a prefix. Study 04 instead truncates additive lengths at a fixed T within a value block and restricts to joint success of a chosen list. If citing the aggregation include p. 4, while p. 5 alone locates the reflected difference set.
- **Funayama on long gaps.** Shunsuke Funayama, [*Long gaps, twin pairs and forbidden differences in the Ulam sequence*](https://doi.org/10.5281/zenodo.23865008), Zenodo v1, 1 November 2026. Section 4.2, pp. 8–9, Lemma 8 and Theorem 9, uses a finite relaxation for positions in a gap under a phase hypothesis and endpoint restrictions. Section 5, pp. 12–16, describes observations. Section 6, p. 16, Questions 14–15 ask about unbounded gaps and precursors. No unconditional assertion that the gaps are unbounded should be attributed to this paper.
- **Fupper and Ftwin.** Shunsuke Funayama, [*The upper density of the Ulam sequence is at most 21/83*](https://doi.org/10.5281/zenodo.24475187), 23 November 2026, §2, Remark 7(2), p. 7, warns that its local exclusion rule accepts the all-zero sequence. This rule alone yields neither a positive density lower bound nor a gap upper bound. His [*Twin Ulam numbers under hypotheses on the outliers*](https://doi.org/10.5281/zenodo.24532702), v2, 25 November 2026, p. 3, Theorem 1.1 uses counts on every sufficiently late [N,2N) for the positive-density conclusion on lag-two pairs. That clause assumes an irrational frequency in the specified interval, (FAR) and finitely many outliers. Its block condition differs from both the team's prefix L and arbitrarily late excess mass.
- **S26.** Andrei Shostka, [*The summand torus and two growth regimes of Ulam-type sequences*](https://arxiv.org/pdf/2612.21349v1#page=13), 8 December 2026, §6, p. 13. Eventual membership of every smaller summand in a fixed finite set gives bounded gaps and positive lower density under that condition. Page 22 distinguishes merely rare outliers as heuristic. This is a different hypothesis from success of fixed probes in skipped sums.
- **Contested density claim.** The arXiv search returned Theophilus Agama, [*Ulam numbers have zero density*](https://arxiv.org/pdf/2007.02697v12#page=4), v12, 10 March 2026. The proof of Proposition 3.6, pp. 4–5, appears to invoke a length estimate for a short addition chain when discussing arbitrary chains. Theorem 5.1, p. 6, uses that step. See the [literature register](../../Literature/Sources.md) for the separate audit. We take no claim of zero density from this source and do not assume the premise of S13 is true.

## Search record and limitations

I searched the web and arXiv literature index for this addition, then inspected the original passages, reusing this day's source reads from [the S1–S8 audit](SourcesReview.md) and [Study 02](../Gap02/SourcesReview.md). I re-read the internal PDFs using pypdf 6.14.2. The web index showed irrelevant matches, including Ulam words and unrelated problems with Ulam's name. Search summaries and the [ProofAtlas overview](https://www.proofatlas.ai/collaboration/ulam-sequence-density/) were discovery aids only. Neither the finite experiments nor the external numerical certificates were reproduced here. Unindexed work, different terminology and later revisions can escape these searches.

The preceding same-day reviews record correction and access checks for Green, CS, K26, S26, Ross, Fupper and Ftwin. The [DataCite concept record](https://api.datacite.org/dois/10.5281/zenodo.23865007) for Funayama on long gaps linked only version 23865008. The web index did not yield a separate correction to that deposit or to Glasscock and Le. The [Agama record](https://arxiv.org/abs/2007.02697) displayed v12. These are bounded version checks and give no assurance about mathematical correctness.

**Web index**

- `"Ulam sequence" "lower density" "large gaps" weights sums of lengths linear growth`
- `"Ulam sequence" "lower density" "small summands" gap frequency subsequence`
- `"Ulam numbers" "lower density" unbounded gaps alternate representations positive proportion skipped sums`
- `"Ulam sequence" gap tail density uniform integrability excess intervals dyadic mass summands`
- `"Ulam numbers" additive "gaps" "positive lower density" subsequence simultaneous representation finite shifts`
- `"Ulam sequence" "positive density" long gaps "compactness" probes differences shift sum parents`
- `"Ulam numbers" Funayama "long gaps" twin pairs correction erratum`
- `"partition regular" "family" finite unions definition partition regular family sets finite cover arxiv`
- `"Ulam sequence" long gaps "dyadic" alternate representations normalized fixed thresholds persistent patterns`
- `"Ulam numbers" "lower density" gap sum of gaps lengths weighted tail`
- `"Ulam sequence" "gaps" "dyadic" MathOverflow density weighted long gaps sequence sum finite set`
- `"Ulam sequence" "long gaps" "density" "large gaps" "Kravitz" proof lower density Zenodo`
- `"Ulam sequence" "positive lower density" relative gaps "summands" representation "fixed" gaps large lengths`
- `"Ulam sequence" "gap" positive lower density "partition regular" alternates combinatorial gaps Ulam numbers`
- `"On sets of pointwise recurrence and dynamically thick sets" erratum corrigendum Glasscock Le journal 2026`

**arXiv literature search**

- `"Ulam sequence" "lower density" gaps mass sparse gaps summands logarithmic growth`
- `"Ulam numbers" "large gaps" density stages alternate sums positive proportions summands gaps partial sums`

## File identities at scope check

SHA-256 values identify the inputs, without certifying the proofs. For the common external texts see the earlier source audits.

| Input | SHA-256 |
| --- | --- |
| Study 02 PDF | `c0c89dd1e297905d73bd9ebe5b5ad5e13540c3fac74d0d3c637bffea2b1c032b` |
| Study 02 Solution.lean and Density/Gaps.lean | `3daf101ae1f6a2f224535fd0ece9bc738091c0c6ac91ebedd80ca530be35e11c` |
| Both GapDefs.lean copies | `e527ff1d89b9be44513b2aae7e056d8c94b774c6738291e88f2e6d981e1aa624` |
| Study 03 PDF | `1612669a07cc88251a2b00d7ed2a41b426dbd1235cdc6b35d7e9ff44bfddbef8` |
| Proof/claims.json | `c097b7a23ca1999130a9765d5a2faaad6f01cd872ed9b0145163c9c7aa3523ff` |
| Density/claims.json | `9b3e82507055f7ba81d1b614c618fd87a376d6d12d3221613b83905909183e28` |
| Density/MassDefs.lean | `04143a9415fe0df7f878d22b6f6b7184e5b11a66be314b9d6f531781d8fa0d78` |
| Density/ForceDefs.lean | `b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d` |
| Density/Splitting.lean | `816313ae7977016361d58cf8e9c6b95d5ed141c7056ae4a809b6252035fd682f` |
| Density/Solution.lean | `179cda5ec5a4b6f638646d41534e569e3c7d66eda291e2fa935a510188d33516` |
| Funayama on long gaps | `3e3b3021ffcee68f33d8e1ecc4c9f987e917151663b18b58ad34d0ba2114e46c` |
| Earlier SourcesReview.md | `92497774e7b91eefaa8d1dffa8e45f54fe1b92f3853bccae6480059b50c00849` |
