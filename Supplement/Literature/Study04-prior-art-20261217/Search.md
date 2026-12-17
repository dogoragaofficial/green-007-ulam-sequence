# Dated search record · 17 December 2026 · Europe/Stockholm

**Scope**. Literature Scout (AI), independent reading for the specific claims S1–8 and S13–14 only. The cutoff is the search time on 17 December. An item posted later that day can be absent. No public deposit, private outreach or code from a research deposit was used. No new proof or priority claim. Historical working drafts are in Draft01 and Draft02. Use only the top-level review.

## Selection

Use the greedy classical rule with strict successor and distinct positive summands. Prefer a theorem, a lemma within a proof, or a stronger assertion giving the exact conclusion with no extra conditions. Check whether a purported stronger result merely makes a premise empty. Separate the authors' previous internal work from public prior work. Search in English for alternate terminology, follow cited predecessors, inspect the statement and adjacent definitions of promising matches. Reject a result for another seed, an algorithm on a finite sample, a different summation rule or an unestablished phase or regularity assumption as an unconditional match. Citations are bibliographic comparisons. None discharges any formal obligation.

## Queries and decisions

Queries.jsonl preserves the dated, numbered search groups and source lookups. Groups 2 and 19 use arXiv literature retrieval. Groups 12, 17, 23 and 24 inspect pages. The rest search the web. Results are ranked and dynamic. Search summaries served only as pointers.

| Groups | Focus and outcome |
|---|---|
| 1–3 | Classical growth, recent gaps and additive graph work. Retained K26 and S26. Rig classifies logical complexity. Struct has a different rule. |
| 4–6 | Missing sums, Schur triples, graph obstructions, recurring weighted gaps. Retained Ross, HK19 and CS. Agaps emerged on the gap criterion. |
| 7–9 | Older 1-additive vocabulary, competing density claims, public discussions and Lean activity. Finch and Finch2 distinguish conditional periodicity and other seeds. Erdős Problems forum content unavailable under access rules. No bypass attempted. |
| 10–11 | S3 parity and selection for S13. Purple supplies the ordinary graph fact. HS12 gives the actual ultrafilter theorem, beyond the vocabulary of Glass. |
| 12–17 | ArXiv version histories, upper bounds that might render the conclusions vacuous, shifts, weighted and translated sets, corrections. K26 and S26 showed v1. A26 showed v12. Relevant leads and exclusions below. |
| 18–21 | Checked Gibbs p. 7 through Fgap ref. 9. Repeated alternate wording, preprint and correction checks. |
| 22–25 | Mixed sum pairs and the circle of partition, including the changing ResearchGate item below. Retained V21 as a nonmatch. |

Indexes.jsonl contains exact HTTP requests, totals, dates and screened candidates from DataCite, Crossref and OpenAlex. DC0–4 are five title searches. The OA searches use title matching. The two much broader Crossref results are each limited to the first 40. DCauthor0–1 check Funayama and Shostka, DCauthor2–4 check recent titles and abstracts from 12 November through 17 December. Some metadata lacks publication dates. The more recent records below were checked by version and primary text. These are bounded searches, with no assurance of completeness or of coverage of all corrections.

### Discovery pages and metadata screens

* **PA**, [ProofAtlas, Ulam-sequence density](https://www.proofatlas.ai/collaboration/ulam-sequence-density/), “Exact mathematical statement”, groups 12 and 17. Route map, not evidence. **WA**, [wustep, public notes](https://github.com/wustep/maths/blob/main/problems/ulam-sequence/ATTACK.md), 17 August entry and gap search. Finite tests, no matching theorem located. **SC**, [Solved conjectures, research history](https://itsdavis.com/solved-conjectures/history/), Ulam search, false positive on reconstruction.
* **RG**, [Agama record](https://www.researchgate.net/publication/352711921_ON_THE_DENSITY_OF_ULAM_SEQUENCES), June 2021 record with a different uploaded title and a May 2026 upload label. A search snippet mentioned non-Ulam summands. The rendered text and summary differed. Used the dated PDF V21 Theorem 3.4 for comparison. No inference from the snippet.
* **DC4a**, [10.5281/zenodo.24798750](https://doi.org/10.5281/zenodo.24798750), and **DC4b**, [10.5281/zenodo.24763794](https://doi.org/10.5281/zenodo.24763794), both 3 December 2026, metadata abstracts only. Both concern U(4,v). Excluded at screening. Reg, 2 December, checked in full at Theorem 2 and Table 1 for the seed scope.
* **Versions**. DataCite relations in Versions.jsonl for Fupper, Fgap, Ffinite, Ftwin, Shidden, S26/Zenodo, Reg and Def26. The S26 arXiv v1 and the Zenodo growth manuscript both call themselves the fifth version, dated 8 December. Checked the Zenodo supplement separately. For Def26, 19027707 and 19027789 are siblings under concept 15721560. Used 19027789. No later linked record reversing the comparisons appeared in these checks. No independent proof audit of the papers or general erratum clearance.
* **Local**. STANDARD.md and PaperTemplate/README.md govern the parent project. The parent Research.md, Study 04 Decision.md, SourcesReview.md and DensitySources.md provide scope and earlier work. The initial local bibliography helped locate deposits. Internal.sha256 identifies local evidence relative to this folder in the parent project. The release owns proof certification. No fresh Lean run here.

## What might look stronger

A proof that the actual gaps are bounded would make the long-gap guarantee empty for large enough cutoffs. A proof of positive lower density would make the premise of S13 false. Those logical comparisons would not themselves exhibit the two-difference construction. Neither kind of unconditional result was established by this search. Conversely, a claimed proof of natural density zero does not itself construct the list. For these reasons the uncertain claims in A26 and Def26 matter, but neither counts here as a verified solution. Terms absent from U need not be unrepresentable. CS forces a representation of a skipped sum, whereas S8 asks for two absences derived from an alternative. The prescribed number is arbitrary, the probes themselves are not prescribed.

## Limits

The 35 acquired PDFs include screens and background, not 35 exhaustive readings. Sources.md states the passages used. The result is provisional. No exhaustive citation graph, subscription database search, all-language coverage, complete forum check, verification of external proof claims, independent Lean reproduction or human review of this comparison. Nothing here determines priority, significance or the truth of the unproved premises.
