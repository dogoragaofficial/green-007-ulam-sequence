# GREEN-007 | Study 04 source and scope review

**Both the translate set and a closely related local uniqueness rule appear in earlier work.** Ross studies the same set of complements for small summands and gives the general difference count. Funayama bounds the number of short offsets that can lead back from a member to another member. Study 03 already proves the large member-shift restriction. These antecedents deserve explicit credit.

Independent source review by the new-block assistant (AI), 17 December 2026, Europe/Stockholm. All online and local access here took place on that date. I previously prepared a finite data extension for Study 02. This report does not check the new proofs, certify a numerical experiment, assess human review or claim a discovery.

## Distinguishing the two questions

The original literature request concerns any positive shift x, including x outside U. Write Sₓ = {v ∈ U : x+v ∈ U}. Join vertices v<w when w−v ∈ U. The observations about possible overlap below identify what prior sources cover. They are exploratory comparisons, not additional verified results.

The more specific [current inventory](Proof/claims.json) and [definitions](Proof/ShiftDefs.lean) concern probes in (k,h], shifts linked to a left endpoint p, and covers by two independent sets. A link requires 0<r<p with both r and p−r in U. A hit also requires r+v in U. A shift of zero disables the hit. Thus an unrestricted assertion about Sₓ for nonmembers x would be a different claim. S3 asks about two linked shifts, and S6–S8 ask for arbitrarily many successful probes and ordered outputs with the cutoff allowed to depend on the requested number. Neither the scope of a proof about unrestricted shifts nor the frequency of long gaps follows from a bibliographic comparison.

## Direct antecedents

1. **Ross16.** Daniel Ross, [The Ulam Sequence and Related Phenomena](https://asset.library.wisc.edu/1711.dl/6DJJQWLMRTYIH8U/R/file-fb00e.pdf), PhD dissertation, University of Wisconsin–Madison, 2016. [§6.1, Definition 6.1, printed pp. 68–69, PDF pp. 77–78](https://asset.library.wisc.edu/1711.dl/6DJJQWLMRTYIH8U/R/file-fb00e.pdf#page=77), defines the difference count and gives the expression ∑ₙ 1_A(n)1_A(n+x). This correlation applies for general x. [§7.1.3, printed p. 91, PDF p. 100](https://asset.library.wisc.edu/1711.dl/6DJJQWLMRTYIH8U/R/file-fb00e.pdf#page=100), explicitly introduces Cₐ = {b ∈ A : a+b ∈ A} while studying small summands. This is the translate-set formula. Ross's Sₐ in §7.1.2 and Table 19, printed p. 88, refers to a different summand class. A raw correlation can include b=a when 2a belongs. An equal pair cannot serve as two distinct Ulam parents. A finite truncation of both factors at N also differs from restricting only b≤N. The Fourier approximation on printed pp. 71–72 is labeled Conjecture 6.2.
2. **Fupper.** Shunsuke Funayama, [The upper density of the Ulam sequence is at most 21/83](https://doi.org/10.5281/zenodo.24475187), Zenodo, 23 November 2026. [§2, Definition 6, Lemma A and Remark 7, pp. 6–7](https://zenodo.org/records/24475187/files/Ulam11_Funayama_upper_density.pdf#page=6), give a direct local antecedent. For q ∈ U with q ≥ 2L+1, at most one s ∈ U∩[1,L] has q−s ∈ U. To compare, a smaller neighbour v of w in Sₓ gives q=x+w and s=w−v with q−s=x+v. For w≥2 and x≥w, setting L=w−1 is already within that lemma. More generally the lemma covers only offsets with 2s<q when L is chosen as large as permitted. It does not by itself control every smaller neighbour at arbitrary x. Its proof specifically uses the separation of smaller and larger summands to exclude equal pairs and reversals. The graph in §3, pp. 7–9, uses binary words as states. [§5, p. 13](https://zenodo.org/records/24475187/files/Ulam11_Funayama_upper_density.pdf#page=13), treats counts of pairs at distances 1 and 2, and windows satisfying the local rule. The certificate and numerical density bounds have not been independently checked here.
3. **Study 03.** Mathematics Team Lead and Proof Architect (AI), [Pairs missing from the Ulam sequence](../Gap03/Paper/Paper.pdf), 17 December 2026. Page 2 §2.1 defines the same graph on U∩[1,h]. F4 uses a member shift a>h, with Tₐ = {v ∈ ℕ : a+v ∈ U} tested only on graph vertices. It states there are no adjacent translated hits in that range. F5 on pp. 2–3 analyzes a cover of failed probes. The argument for fixed small cutoffs already uses odd cycles. The internal precursor is the [Proof Architect's note](../../Architect/GapForcing01/GapForcing.md), §4, “Translation restriction”, an exploratory proposal. Study 03 is the appropriate citation for its checked scope.
4. **Fdiff and Fchain.** Shunsuke Funayama, [Diffraction of the Ulam sequence: covariances and outliers](https://doi.org/10.5281/zenodo.23864874), Zenodo v1, 1 November 2026. [§2 (A1), p. 3](https://zenodo.org/records/23864874/files/Ulam2_Funayama_diffraction.pdf#page=3), takes the limit of the finite pair proportion at each fixed lag as an assumption. Section 3, Proposition 5, pp. 5–6, concerns covariance at outlier lags under further hypotheses. In [A criterion for sign alternation along parent chains in Ulam sequences](https://doi.org/10.5281/zenodo.23864663), Zenodo v1, 1 November 2026, §2, Definition 1, p. 4, the larger summand p(n) alone is called the parent. It determines the smaller summand a(n) on that chain. The graph counting proposed here would need its own treatment of both summands and of reversals. The parent-chain paper gives no automatic right to count a repeated summand once.
5. **HK19 and S26.** Joshua Hinman, Borys Kuca, Alexander Schlesinger and Arseniy Sheydvasser, [Rigidity of Ulam sets and sequences](https://doi.org/10.2140/involve.2019.12.521), Involve 12 (2019), [Lemma 2.4, printed pp. 525–526](https://msp.org/involve/2019/12-3/involve-v12-n3-p11-s.pdf#page=6), use translated sums from an initial interval to rule out another term. Andrei Shostka, [The summand torus and two growth regimes of Ulam-type sequences](https://arxiv.org/abs/2612.21349v1), 8 December 2026, [§10, p. 19](https://arxiv.org/pdf/2612.21349v1#page=19), flags a missing small-endpoint restriction in the earlier statement and proposes reading it with a>2n. Proposition 10.1 then controls three consecutive terms assuming an initial run. Its two competing representations illustrate why distinctness matters. Do not invoke the printed HK19 statement without checking its hypotheses. This is a later author's caution, not an official erratum.

## Context and citation corrections

- **Green7.** Ben Green, [100 Open Problems](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5), Oxford manuscript, December 2025 update. Page 5 Problem 7 and opening comments concern positive density and the Fourier phenomenon. The display is increasing. For an explicit strict successor use K26.
- **K26.** Noah Kravitz, [The Ulam sequence grows subexponentially](https://arxiv.org/abs/2611.17584v1), 12 November 2026. Page 1 gives the strict rule, distinct summands and the zero-or-at-least-two alternative for omitted integers. [Section 2.1, p. 2](https://arxiv.org/pdf/2611.17584v1#page=2), uses a forest on separate copies of finite sets A and B after selecting a dissociated family of differences, meaning all subset sums of selected labels are distinct. That argument relies on dissociativity. It does not supply acyclicity for Ulam difference labels in general. Section 3.2, proof of Lemma 3.1, p. 5, also uses a one-point reflection in a difference set.
- **CS.** François Clément and Stefan Steinerberger, [Small gaps in the Ulam sequence](https://doi.org/10.5802/crmath.746), C. R. Mathématique 363 (2025), 941–949. The ratio statement is Theorem 3, p. 943. [Section 3, pp. 945–946](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.746.pdf#page=7), forces alternative representations of skipped sums from the last prefix member. [arXiv v1](https://arxiv.org/pdf/2501.16285v1#page=2), 27 January 2025, gives the ratio as Theorem 2 on p. 2. The journal corrects an apparent index misprint in text extracted from preprint p. 5. Cite the published n−1 bound. Neither the minimum ratio nor this step asserts a two-shift cover.
- **Ftwin.** Shunsuke Funayama, [Twin Ulam numbers under hypotheses on the outliers](https://doi.org/10.5281/zenodo.24532702), Zenodo v2, 25 November 2026. Theorem 1.1, p. 3, is conditional on restrictions on outliers at an irrational frequency. It concerns a fixed lag of two. It cannot supply an unconditional estimate uniform in shifts.
- **Tooling.** [Lean 4.37.0](https://github.com/leanprover/lean4/releases/tag/v4.37.0), [release notes](https://lean-lang.org/doc/reference/latest/releases/v4.37.0/), 14 December 2026. Cite the pinned software separately from any actual checker logs.

**Boundary caution for any later statement.** The candidate summands x+v and w−v coincide when x+2v=w. Two distinct neighbours v,v′ can exchange their roles in the same unordered representation if x+v+v′=w. In the unshifted representation of w, the parallel cases are 2v=w and v+v′=w. These are tests to audit, not a proof of a classification. The unrestricted graph question, the linked cover, and a count of the frequency of large gaps are distinct targets.

## Search log and limitations

Between 13:07 and 13:13 CET I used the web index, arXiv literature retrieval and DataCite title search, then checked original texts. I used the project [literature register](../../Literature/Sources.md) and [source access records](../../Literature/Access.jsonl) to locate deposits. I reused this day's direct CS and Kravitz source reads, with the [Study 03 source review](../Gap03/SourcesReview.md) and [Study 02 correction search](../Gap02/SourcesReview.md). I rechecked the live submission histories of [CS](https://arxiv.org/abs/2501.16285), [K26](https://arxiv.org/abs/2611.17584) and [S26](https://arxiv.org/abs/2612.21349), which showed v1 without withdrawal notices. For Fupper, Fdiff, Fchain and Ftwin the DataCite records and corresponding concept identifiers 24475186, 23864873, 23864662 and 24475445 showed the versions cited above with no later linked correction. No separate correction surfaced for Ross. This limited check cannot rule out competing versions.

The web index did not serve several Zenodo targets. Direct HTTPS and in-memory PDF extraction with pypdf 6.14.2 succeeded for Fupper, Fdiff, Ftwin and HK19. The first Fupper request with a download flag timed out. The plain file URL worked. Fchain was read from the matching local source cache. The Wisconsin institutional PDF supplied the Ross text. I also screened [Steinerberger v6, §2.1](https://arxiv.org/pdf/1507.00267v6#page=2), [Kravitz and Steinerberger, 2018](https://math.colgate.edu/~integers/s80/s80.pdf), [Funayama on long gaps](https://zenodo.org/records/23865008) and the cached deposits [19027789](https://zenodo.org/records/19027789) and [24475396](https://zenodo.org/records/24475396). Some searches were keyword screens only. Terms included graph, shift, parent, translate, pair, autocorrelation, forest, colour, odd cycle, independent set and variants. A keyword search may miss an equivalent result expressed differently.

**Web queries**

- `"Ulam sequence" "difference graph" Ulam numbers graph differences summands`
- `"Ulam numbers" graph "difference" consecutive differences parent pairs unique representations`
- `"Ulam sequence" "pair correlations" autocorrelations parent chain translates`
- `"Ulam sequence" "forest" graph parents summands tree directed edges`
- `"Ulam sequence" "translates" difference set common summand`
- `"Ulam numbers" forbidden differences pair correlation graph predecessors Ulam representation "pairs"`
- `"Ulam sequence" Cayley graph sum-free difference labels triangles graph summand multiplicity parents`
- `"The Ulam Sequence and Related Phenomena" Daniel Ross correction errata graph complements`
- `"The upper density of the Ulam sequence is at most 21/83" corrections Funayama dependency`
- `"Ulam sequence" "difference representation" sum labels "Ross" lag multiplicities shift`
- `"Ulam sequence" "complements" "Ross" graphs pairs multiplicity parent`
- `"Rigidity of Ulam sets and sequences" "Lemma 2.4" erratum Shostka`
- `"The summand torus" correction erratum summands Shostka`
- `"Ulam sequence" "odd cycle" sum-free difference graph bipartite graph`
- `"Ulam numbers" 2-colouring difference graph shifts independent subsets gaps`
- `"Ulam sequence" "two-coloring" translates summands forbidden pairs gap`
- `"Ulam sequences" "odd cycles" bounded gaps parent summand chains complements`

**Literature and metadata queries**

- arXiv literature search, `"Ulam sequence" autocorrelation shifts translates lag consecutive representation parent pair differences` and `"Ulam numbers" difference graph summands forest parent graph edge counting additive translates`.
- DataCite, `titles.title:"Ulam sequence"` and `titles.title:"Ulam numbers"`, up to 100 records per query, sorted by publication. Metadata and search snippets were used only for discovery and version checks.

## Input identifiers

| Item | SHA-256 |
| --- | --- |
| Ross | Institutional link and printed and PDF page numbers above. Web text inspected, no local file hashed. |
| Fupper | `22ef68afe1f8e19dcc242547748860bd19e792a820a6e16650184c04b038ebda` |
| Fdiff | `5d5a323346265a13a4f4a6e8a2d337bf6666f4f33fa86448256e960f97beadc3` |
| Fchain | `c7af50baaf1d932d2aa685fa730904363d969b54d351efa5838d45daf711cc07` |
| Ftwin | `330ca682a794ed29cb2f1520634e49191b3c827ea3aec07e18a484270fc21e07` |
| HK19 | `3fb69705fb498eb2b106c8f92a881af7700af5296c541000e63a7f7f0347303a` |
| S26 | `b20f3395f70b8c8e0adbd4779ec67c010c9491c202b7205908ff37eab61c86b0` |
| Study 03 PDF | `1612669a07cc88251a2b00d7ed2a41b426dbd1235cdc6b35d7e9ff44bfddbef8` |
| ShiftDefs.lean at scope check | `e9b70f1e5974b449af9bf9e6a7ac56b2c7af5263c2790836ca53e13fcc6073e8` |
| claims.json at scope check | `c097b7a23ca1999130a9765d5a2faaad6f01cd872ed9b0145163c9c7aa3523ff` |

**Decision.** The prior work above is sufficient to rule out treating the complement set, the underlying correlation, the local short-offset exclusion or the basic translated-sum argument as new. I found no direct match in the inspected passages for the exact linked odd obstruction and uniform escape formulation. This is a bounded search result only. It licenses no novelty or priority claim, no assumption of a general forest theorem, and no conclusion about density or Fourier behavior.
