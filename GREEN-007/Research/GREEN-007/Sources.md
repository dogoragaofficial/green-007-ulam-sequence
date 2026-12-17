# Evidence and reading limits | GREEN-007 | Working note 01

17 December 2026, Europe/Stockholm. The Lead read the sources listed as direct below. Bibliographic keys point to References.bib. No exhaustive novelty or corrections search, citation signoff or proof by citation. Earlier work supplies context only. The six exploratory searches on page 3 are numerical settings, separate from literature searches. Use the articles via their source links. Copies of external papers are not bundled.

## Source cards and citation map

1. **UM7**, UnsolvedMath, [Ulam's Sequence](https://www.unsolvedmath.com/problems/GREEN-007). Direct browser read of Problem Statement, mathematical annotations, original source link and literature triage dated 17 Aug 2026. Used in Research.md and p. 1 of the note for scope only. The two questions are quoted in Research.md. The mathematical notation on that page lists 1, 2, 3, 4, 6, 8, 11, 13, 16, 18, 26, 28, 36, …, u₁ = 1, u₂ = 2, uₙ₊₁, uᵢ + uⱼ, i < j ≤ n. The strict lower cutoff is a stated clarification.
2. **Green7**, Ben Green, [100 Open Problems](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5), p. 5 problem 7 and first comment, p. 2 update footnote (December 2025). Direct. Primary source in Research.md and note p. 1. The complete original wording, including definition, is preserved internally in Independent/Green-source.pdf p. 5 and Independent/Green-page5.png. PDF SHA-256 e06971245914947f152550dee59bbb29fe0e798f0c51b2bc2557f824c2f9a44a. The catalogue's wording differs slightly. The adjacent variants and eventual-periodicity questions are excluded. No redistribution of the original in this snapshot.
3. **St15**, Stefan Steinerberger, [A Hidden Signal in the Ulam Sequence](https://arxiv.org/abs/1507.00267v6), arXiv v6, 6 July 2016, pp. 1–5. Direct, especially abstract and p. 3. Signal motivation on pp. 1 and 3. Later estimates differ from the early approximation. No decimal is assumed exact. Independent/01-Independent-reading.md has journal metadata and limitations. The journal and preprint were not collated.
4. **K26**, Noah Kravitz, [The Ulam Sequence Grows Subexponentially](https://arxiv.org/pdf/2611.17584#page=1), 12 Nov 2026 v1, introduction, Theorem 1.1 and following paragraph. Direct. Source for the strict rule and growth comparison on p. 1. Upper bound on growth, no linear conclusion supplied. No formal dependency.
5. **S26**, Andrei Shostka, [The Summand Torus and Two Growth Regimes of Ulam-Type Sequences](https://arxiv.org/pdf/2612.21349#page=13), 8 Dec 2026 v1, abstract, sections 1, 6 and 7.1, references to the arc construction of section 2. Direct. Conditions and heuristics on pp. 1–3 of the note. An earlier bounded-summand idea motivated testing two large summands. Its hypotheses are not assumed as facts. No assertion that P1 or P2 are new.
6. **A25**, Theophilus Agama, [Ulam Numbers Have Zero Logarithmic Density](https://www.rxiv.org/pdf/2501.0060v1.pdf), 10 Jan 2025, pp. 2 and 4–6, Definition 2.1, Theorems 3.2 and 4.2. Direct. Competing claim on p. 4, excluded as evidence. The proof appears to need a geometric-series bound uniform in n. In a consecutive chain the reciprocal sum through n grows by at least 1/2 for each complete doubling block on the usual interpretation, while a chain length divided by n stays bounded. Check indexing and uniformity before treating this as an objection. No Lean certificate for this point and no conclusion about Ulam density from it.
7. **Lean**, Lean project, [release 4.37.0](https://github.com/leanprover/lean4/releases/tag/v4.37.0). Direct release page, installed versions, toolchain commit and kernel reports. Used on p. 4, P1 and P2 only. The exact build, imports, options and checks appear in the run snapshots and PhaseReproduction.md. All proof imports are Init.
8. **PA26**, [ProofAtlas density discussion](https://www.proofatlas.ai/collaboration/ulam-sequence-density/), checked 7 Sep 2026 per page. Direct background only, no claim in paper. The parent-discrepancy premise is expressly open. No proof evidence taken from this page.
9. **Test inputs**, Lead/probe.py, Crosscheck/sweep.py and Experiments/generate.cpp. Original deterministic computations with seed terms 1, 2. No imported term list, random input or fitted decimal used by the interval search. Python standard library, compiled generator and exact rerun metadata in README.md, Lead/probe.json and Experiments/run01/generation.log. The diagram is an original illustration of P1. Typst bindings 0.15.2 and supplied template layout, pinned in requirements.txt, are presentation dependencies only.

## Query log

Lead, 17 Dec 2026, web and arXiv index. Direct archive fetch in the web index failed. OpenBot browser returned the archive and Green's original link. Queries included the following strings.

- `"GREEN-007" site:unsolvedmath.com Green` (archive listing)
- `Ulam sequence positive density proof Fourier 2026 new U(1,2) preprint` and `site:arxiv.org Ulam sequence 2026 density Fourier Steinerberger Ulam numbers latest` (K26, S26, PA26)
- `site:arxiv.org Funayama Ulam sequence irrational outliers conjecture lower density` and `site:arxiv.org Fourier Ulam sequence rigidity convergence Ross Steinerberger gaps Ulam numbers Kravitz` (St15, nearby topics)
- `"Funayama" Ulam sequence density finitely many outliers theorem 2026` and `"Ulam" "outliers" lower density Funayama U(1,2) pdf gap largest` (S26 and indirect leads)
- `Ulam "outliers" "middle third" finite memory interior Funayama phase discrepancy parent sequence pdf` and `"A toral packet" Ulam Chojecki Ulam parent discrepancy inner core outliers` (prior context, no priority conclusion)

Indexed snippets on related sequences, mirrors, speculative solution pages and reposts are discovery leads only. An attempted direct open of https://www.rxiv.org/pdf/1508.0045v1.pdf failed through the index. The internal scout's ongoing search and larger primary-source log will be reconciled separately. Crosscheck leads below concern source discovery only.
## Supplementary AI source triage, 17 Dec 2026

Queries reported to the lead. Index leads only, original sources used in the paper checked separately. Did not rely on suggestions from hosted research pages. A separate growth-search session ended early, with precise query history unavailable. Lead rechecked K26 and S26 from the arXiv PDFs.

- "Ulam" "positive density" "U(1,2)" Funayama 2026 conjecture
- Ulam sequence proof "density" Fourier signal frequency 2.5714 2026 arxiv proof positive density
- site:arxiv.org "Ulam" "Funayama" "Ulam" threshold 2026 distribution frequency
- "The Ulam sequence" 2026 density proof solved "frequency" "Funayama"
- "Ulam" "logarithmic density" Agama retraction 2025 2026 forum
- site:arxiv.org "ulam numbers" "density" "Agama" 2026
- site:arxiv.org "Ulam" "Kravitz" conjecture density upper bound Ulam sequence after:2026-11-12 before:2026-12-18
- "Ulam sequence" "positive lower density" proof 2026 classics "Ulam" before:2026-12-18 -summand -Agama
- "Ulam sequence" "positive natural density" proof 2026 convergence arxiv "U(1,2)" -summand
- "Ulam" "frequency" "Funayama" -summand arxiv "Ulam sequence" 2026 Zenodo
- "Ulam sequences of positive upper density have a hidden frequency"
- site:arxiv.org "A Hidden Signal in the Ulam Sequence" 2.5714
- site:erdosproblems.com "342" Ulam sequence gaps
- site:arxiv.org "Ulam" "logarithmic density" 2026 classical density conjecture
- "Ulam sequence" "sum-free" "circle factor" "density" "Ross" 2026 positive 342
- "Ulam" "frequency" "limiting" 2026 "sum-free cores" proof

Excluded leads requiring separate assessment include Chojecki, https://www.ulam.ai/research/erdos342.pdf sections 7 and 8 (conditional), the question https://www.erdosproblems.com/342 (different quantifiers), and secondary references in S26 to Funayama DOI 10.5281/zenodo.24475396, 10.5281/zenodo.24523301 and Shostka DOI 10.5281/zenodo.24785295. The initial search did not retrieve these three original Zenodo records. No endorsement or priority decision.
