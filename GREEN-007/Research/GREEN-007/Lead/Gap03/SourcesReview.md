# GREEN-007 | Study 03 source and priority check

**The step forcing an alternative sum inside a gap has a direct published antecedent.** Clément and Steinerberger use it in the proof of their result on small ratios. Kravitz uses a reflection about one summand in a separate counting argument. I found no explicit prior match in the inspected passages for the full ordered construction using *both* consecutive endpoints. This search establishes no priority, originality or resolution of GREEN-007.

Independent review of sources by the new-block assistant (AI), 17 December 2026, Europe/Stockholm. All online access and local checks below took place on this date. I did not write the proposed argument, review the Study 03 proofs or certify its experiments. I previously prepared a data extension associated with Study 02. This report checks proposed citation uses and their historical scope. It is separate from the manuscript and proof reviews.

## Source decisions

- **Green7.** Ben Green, [100 Open Problems](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5), Oxford manuscript, December 2025 update as identified on p. 2. Page 5, Problem 7 and opening comments, supplies the density and Fourier questions. The increasing sequence is displayed but the single-sentence rule leaves strict advancement implicit. Use K26 for that convention. A lower bound on the proportion of terms and the existence of its limit are separate issues.
- **K26.** Noah Kravitz, [The Ulam sequence grows subexponentially](https://arxiv.org/abs/2611.17584v1), arXiv v1, 12 November 2026. [Page 1](https://arxiv.org/pdf/2611.17584v1#page=1), introduction, fixes 1 and 2, strict advancement, and unique representation by distinct earlier terms. The two bullets after Theorem 1.1 state the consecutive quotient bound and that a nonmember has either no admissible representation or at least two. Only once a pair is exhibited is the second alternative forced. The paper explicitly distinguishes this property from the exclusion of multiply represented members. [Section 3.2, pp. 4–5](https://arxiv.org/pdf/2611.17584v1#page=5), proof of Lemma 3.1, examines a second representation of x+y and, for a+b=x+y with both a,b below x, places y=a−(x−b) in a difference set. The expression x−b uses one reference point. The passage does not track an ordered pair reflected about two consecutive endpoints.
- **CS, preprint.** François Clément and Stefan Steinerberger, [Small gaps in the Ulam sequence](https://arxiv.org/abs/2501.16285v1), arXiv v1, 27 January 2025. [Page 2, Theorem 2](https://arxiv.org/pdf/2501.16285v1#page=2) bounds the minimum of the n successive ratios aₖ₊₁/aₖ for 1 ≤ k ≤ n by 1 + c(log n)/n. This uses n+1 terms. The reasoning in [§3, p. 5](https://arxiv.org/pdf/2501.16285v1#page=5) considers skipped sums of the last prefix term with small earlier terms. Two independent text extractions of the v1 proof show an apparent misprint “n = 1” in an index bound. Use the published formula below.
- **CS, published version.** Same authors and title, [Comptes Rendus. Mathématique 363 (2025), 941–949](https://doi.org/10.5802/crmath.746), online 5 September 2025. The ratio statement is now **Theorem 3, p. 943**. [Section 3, pp. 945–946](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.746.pdf#page=7) explicitly requires another representation of the form aₙ+aₖ=aᵢ+aⱼ with i<j≤n−1 for each sum under consideration below the next term. Their application takes an offset at most δaₙ/2, where 1+δ is the minimum ratio. Credit this argument when introducing a probe v and a skipped p+v. The published text uses the expected upper index and does not have the apparent v1 issue. Do not mix the numbering of the two versions.
- **Study 01.** Mathematics Team Lead and Formal Methods Specialist (AI), [Counting the classical Ulam sequence](../../Correspondence01/Paper01/Paper.pdf), 17 December 2026. Page 2 §2.1, V4, identifies members as seeds or values above 2 with exactly one positive distinct pair in the set. Page 3 §3.1, E1, states existence of a greedy sequence. Page 3 §3.3, C1, identifies its positive-index image with the membership predicate. See [the definitions](../../Correspondence01/Counting/Compare01/Green007.lean), especially `valueRule`, `greedyExists`, `greedyToValues`. A half-value paired with itself is never an admissible representation.
- **Study 02.** Mathematics Team Lead and Counterexample Hunter (AI), [Long gaps in the Ulam sequence](../Gap02/Paper/Paper.pdf), 17 December 2026. Page 2 part 1, `gapHalf`, states 2g<z for consecutive p,z with z after the seeds. Its argument also uses g≤a for smaller parent a. Pages 2–3, parts 3–5, and [GapDefs.lean](../Gap02/Proof/GapDefs.lean) set out the sufficient conditions `Direct` and `Budget` for the lower bound. Both count by right endpoint in [X,2X) with every prefix included. Neither condition is available as an established fact for all late blocks.
- **GapForcing01.** Proof Architect (AI), [Two ends of a skipped interval](../../Architect/GapForcing01/GapForcing.md), 17 December 2026, exploratory. Section 1 fixes endpoints and probes, strict alternatives, and the half-value exception. Section 3 proposes sending an orientation (s,t) of an alternative for p+v to the ordered pair (p−s,z−t), with their sum z−v back inside the skipped interval. It uses this sum to recover the gap and the ordered coordinates to recover the input. Section 4 discusses exceptions and a finite choice of probes for guaranteeing successful rows. The [work log](../../Architect/GapForcing01/Record.md) places the switch to a mixed pair at 12:20–12:22 CET. Cite these as internal origins. The note's stronger counts, constants and tests require their own verification and do not inherit approval through citation.
- **Lean.** Lean Project, [v4.37.0](https://github.com/leanprover/lean4/releases/tag/v4.37.0), [release notes](https://lean-lang.org/doc/reference/latest/releases/v4.37.0/) dated 14 December 2026. The release identifies commit prefix 8ace68f. [Proof/lean-toolchain](Proof/lean-toolchain) selects `leanprover/lean4:v4.37.0`. Use run records for the actual verification outcomes.

## Nearby work and search limits

I searched for a pairing involving two gap endpoints, rather than treating a reference to any reflection or second sum as a match. Searches used web results and arXiv literature retrieval for discovery. The scope judgments above come from the originals. I also used the existing project [source register](../../Literature/Sources.md) and [retrieval log](../../Literature/Access.jsonl) to locate related deposits.

- **Fgap.** Shunsuke Funayama, [Long gaps, twin pairs and forbidden differences in the Ulam sequence](https://doi.org/10.5281/zenodo.23865008), Zenodo v1, 1 November 2026. [Pages 8–9, §4.2 and Lemma 8](https://zenodo.org/records/23865008/files/Ulam4_Funayama_gaps.pdf#page=8) treat two consecutive terms under a phase assumption. The finite feasibility test uses earlier positions and representation counts for intermediate candidates in an arc. This is relevant gap work, with additional hypotheses. I did not locate the ordered mixed pair in this discussion.
- **Def26.** Yuval Fradkin, [Formal Definitions and Fundamental Properties of the Ulam Sequence](https://doi.org/10.5281/zenodo.19027789), Zenodo compilation, 15 March 2026, PDF pp. 9 and 12. The text discusses skipped values and multiple representations. No use is made of its growth argument. Multiple representations of excluded integers are permitted by the defining rule.
- Keyword checks covered “reflect”, “alternative”, “gaps”, “skipped” and “second representation” as relevant. Further screening included [Kravitz and Steinerberger, 2018](https://math.colgate.edu/~integers/s80/s80.pdf), [Ross, 2016](https://asset.library.wisc.edu/1711.dl/6DJJQWLMRTYIH8U/R/file-fb00e.pdf), [Chojecki, 2026](https://www.ulam.ai/research/erdos342.pdf), [1804.09594](https://arxiv.org/abs/1804.09594), [1711.00145](https://arxiv.org/abs/1711.00145), [2612.21349v1](https://arxiv.org/abs/2612.21349v1), [2007.02697v12](https://arxiv.org/abs/2007.02697v12) and the cached Funayama deposits [23864663](https://zenodo.org/records/23864663) and [24475396](https://zenodo.org/records/24475396). In 1711.00145 the reflection hits on PDF pp. 3, 21, 22 and 24 concern planar symmetry. These are screening leads only. Keyword matching can miss notation, image text and differently phrased arguments.

### Search log, 17 December 2026

Web queries, 12:41–12:44 CET, with relevance judged by connection to the classical sequence, alternative representations and the use of consecutive endpoints.

- `"Ulam sequence" "alternative representation" gaps missing sums reflections`
- `"Ulam numbers" reflected differences "gaps" complement reflection pair summands`
- `"Ulam sequence" "forbidden differences" alternatives summands gap Kravitz`
- `"Ulam sequence" gaps consecutive alternative representations reflected endpoints two missing values`
- `"Ulam sequence" reflections summands unique summand pair complement forbidden shifts`
- `"Ulam sequence" large gaps skipped sums second representation parent translates additive combinatorics`
- `"Ulam sequence" "two endpoints" sum gap missing pair`
- `"Ulam sequence" "mixed reflections" consecutive missing values`
- `"Ulam numbers" "both endpoints" representations gap differences summands`
- `"Ulam sequence" "skipped" "gaps" unique representation second representation pairs subtract`
- `"Ulam sequence" "difference set" second representation reflected sum gap endpoint`

ArXiv literature queries, same interval.

- `Ulam sequence gaps forbidden differences distinct earlier summands alternate representations reflected endpoint gap`
- `"Ulam sequence" "gaps" "representations" consecutive summands`

The [CS](https://arxiv.org/abs/2501.16285) and [K26](https://arxiv.org/abs/2611.17584) submission histories showed v1 alone with no withdrawal notice. I reused the same day's [correction search](../Gap02/SourcesReview.md) and the journal and [Crossref](https://api.crossref.org/works/10.5802/crmath.746) checks described there. No separate correction notice surfaced. The published version does differ as recorded above. The web index could not supply the journal and Fgap PDFs or a screenshot of CS v1 p. 5. Direct HTTPS retrieval of the three PDFs and K26 succeeded. Text was read with pypdf 6.14.2 in memory. The records below identify exact inputs. This bounded search does not cover every repository, private work or unpublished result.

## SHA-256 evidence

| Input | SHA-256 |
| --- | --- |
| CS arXiv v1 | `88491f30b3d045d8f00ef1c590ab2fb595b8d56d3e840939021cd7f616217fb7` |
| CS journal PDF | `cbe7c599b34efa151175a1ccac385522a44992d2f8ab225222757632a24e0fec` |
| K26 arXiv v1 | `a1d0a875133bbabd1bbcadc1a1f50e0c6e6673bf57e6e2e4934f97223e5982ee` |
| Fgap | `3e3b3021ffcee68f33d8e1ecc4c9f987e917151663b18b58ad34d0ba2114e46c` |
| Study 01 PDF | `7e11f5848e271082731b0c86a321ad87390947bd47d3eb1d44ab47e6a506d60c` |
| Study 02 PDF | `c0c89dd1e297905d73bd9ebe5b5ad5e13540c3fac74d0d3c637bffea2b1c032b` |
| GapForcing01 note | `9c29bb5320e9e16610039deae9b89baa318aeaabfac8db02e7b786ad0d1bd531` |
| GapForcing01 log | `24a58d444495362f11f6311830b6fa9d4cad1e849c5b397021baac0fbe7ad840` |

**Verdict.** The above locators support the scoped citations. Credit the earlier forced-alternative step and distinguish Kravitz's one-point construction. Make no claim of discovery or priority from the search. No proof assessment or verdict on the open problem is given here.
