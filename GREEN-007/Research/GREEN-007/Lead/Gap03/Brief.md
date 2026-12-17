# GREEN-007 | Ulam's sequence

**Open investigation, revision 0.1.** 17 December 2026, Europe/Stockholm (UTC+1). Mathematics Team Lead, coordinating seven AI roles. No human review. No accepted proof or priority claim.

## Project brief

Assignment at 11:09 CET, user link https://www.unsolvedmath.com/problems/GREEN-007 and “This is our first target”. Pursue both questions through discovery, complete Lean 4 proofs, independent checks and a documented paper under ../STANDARD.md. The original source is Ben Green, *100 Open Problems*, p. 5, Problem 7 and comments [Green7]. The linked archive [UM7] asks verbatim

> Does this sequence have positive density? Can one explain its curious Fourier properties?

The defining data on the page are $1,2,3,4,6,8,11,13,16,18,26,28,36,\ldots$, $u_1=1$, $u_2=2$. For $n\ge2$ take the least integer **strictly greater than** $u_n$ with exactly one representation $u_i+u_j$ for $1\le i<j\le n$. Increasing order is implicit in the question, explicitly enforced here: it prevents reselecting an earlier unique sum. Check the reading independently. No diagonal, no double counting swapped summands. No changes of seed, exclusions of anomalous terms, stochastic replacements or periodicity assumptions in the main problem.

## Claim register and unresolved questions

- D, proposed name **Green007.positiveNaturalDensity**. For the actual sequence, with $A(N)=\#\{n\ge1:u_n\le N\}$, does there exist a real $d>0$ such that $A(N)/N\to d$ as the positive integer $N$ tends to infinity? A rigorous negative answer must also be considered. Conservative reading of “positive density”.
- L, **Green007.positiveLowerDensity**. Do positive integers $q,N_0$ exist such that $q A(N)\ge N$ for all $N\ge N_0$? A distinct, weaker milestone. Does not settle convergence.
- F, explanation sought, no canonical formal statement supplied. Green points to a particular angular frequency near 2.5714474995 radians per integer [Green7]. Examine the phases of the original sequence at a single nonzero frequency independent of sample size. Seek a mechanism selecting it from the recursion, a precise asymptotic law and grounds for nonuniformity. No decimal treated as an exact infinite-scale frequency. Finite peaks, moving frequencies, conditional theorems and mere existence of some bias must be labelled separately. Proposed **Green007.fixedFrequencyBias** reserved for a precisely specified subquestion, not a translation of the full open-ended request.
- All entries are targets only. No manuscript result, Lean approval, axiom report, accepted computation, independent reproduction or final review yet. Use a separate claims.json for each concrete proof inventory. No evidence can transfer between scopes.

## Activity on 17 December 2026 (CET)

| Time and role | Method and evidence | Outcome and next check |
|---|---|---|
| 11:09 Lead | Checked team instructions, template README and standard. Copied PaperTemplate to GREEN-007. Read UM7 in browser after search fetch failed, checked Green7 p. 5. | Archive triage is dated 17 Aug 2026. Extend the search. |
| 11:10 Lead | Compared the questions, checked recent preprint abstracts K26 and S26. | Separate D, L and F. Check conditional hypotheses before crediting any solution. |
| 11:11 Lead | Created role directories. | Keep incoming evidence separate until reconciled. |

## Work register and evidence index

The following are assignments, not findings. Preserve all earlier revisions. Dated reports and evidence go in the indicated directories.

| Contributor | Directory | Investigation |
|---|---|---|
| Lead | Lead | Scope, evidence, methods and integration |
| Literature Scout | Literature | Status, priority, source verification and corrections |
| Proof Architect | Architect | Direct attack on growth via gaps |
| Computational Experimenter | Experiments | Exact prefixes, long gaps, parents and phase diagnostics |
| Counterexample Hunter | Challenges | Attack weak implications and test boundary cases |
| Formal Methods Specialist | Formal | Lean definitions and prospective target types |
| Peer Reviewer | Independent | Independent statement and scope audit before any proof, later reproduce checks |

Sources.md and References.bib record prior work. Review.md is the open decision checklist. Snapshots preserves earlier records. Paper.typ, layout.typ, requirements.txt, README.md and build.py initially come from the template. Do not treat template material as a manuscript. No research release yet.
## 17 December 2026 | lead update, 11:18 CET 

- 11:11 to 11:13. Assigned six distinct research tasks to the six specialist roles listed above. Reports pending reconciliation. Supplementary AI source checks used for leads only. A supplementary growth search ended after an error and delivered no full search log. I checked the relevant sections of K26 and S26 separately. For exploratory depth test source see Lead/depth.js.
- 11:13 to 11:15. Checked S26 on bounded smaller parents and heuristic extensions, St15, A25 and parent discrepancy discussion PA26. Read the general harmonic estimate in A25 Theorem 3.2 before using it. Hold pending audit (Lead/Sources supplement). Chose the large-summand test in Lead/Protocol.md (written approximately 11:15, before first run).
- 11:15 to 11:16. Ran Lead/probe.py, raw outputs there. Six settings. One nonempty intersection. No fitted decimal passed to code. Requested separate implementation check in Lead/Crosscheck. Its author had seen the original results in context. No claim of blindness.
- 11:16 to 11:17. Planned a longer post-selection test in Lead/Extension.md. Corrected a draft assertion comparing the last member with the cutoff before running it. Ran Lead/extend.py with Experiments/run01/terms.tsv. The frozen midpoint failed later. Matched-control localization suggests that interpreting frequency recovery as a specific mechanism for the signal would be premature. All outputs exploratory. No Lean certificate.
- 11:17 to 11:18. Checked initial Independent reading and Formal definitions. Value-recursion correspondence and existence still need proofs. Copied Example to Lead/Proof, replaced demo fields and source contents. Opened two auxiliary claims in Lead/Proof/claims.json. Requested independent target translation and hash. Neither is a result on its own about the infinite Ulam sequence.
- P1, Green007.phaseSplit. Exact rational-rotation residue split for any sum whose three residues belong to the specified closed band. See inventory for all quantifiers and bounds. Exploratory, no assumptions about the full sequence.
- P2, Green007.interiorPairs. Under a finite band hypothesis on a predicate U, interior candidates have exactly the same ordered distinct positive pairs after imposing the smaller-summand cutoff. Proposed corollary of P1 independent of membership of the candidate. Does not license dropping any check on the band itself. No proof of D, L or F.
- Test 01 and Test 02 are diagnostic output only. Before promoting any numerical result, separately formalize the computation, membership, interval completeness, counts, controls and claimed endpoints. Preserve this distinction in all writing.
## 17 December 2026 | lead update, 11:25 CET

- 11:18 to 11:19. First strict local elaboration of Solution failed on unused binder names. Marked the two domain parameters explicitly unused in P1, retaining every assumption and warnings as errors. The next local check passed. Split the two strict hypotheses into separate binders to match the independent reference, checked again and retained both earlier sources and all three elaboration logs. Independent reference checked at 11:19, before comparator acceptance. See Lead/PhaseStatementReview.md.
- 11:19 to 11:21. Inspected config, target translations, imports and dependency pins. Ran the standard sandbox in Ubuntu. Initial run run-8xq1lfay, independent run run-4h6aegax. Verified seven input hashes in each against live proof files, compared reports, inspected actual axioms. See Review.md and Lead/PhaseReproduction.md. Checks have narrow scope.
- 11:20. Additional diagnostic after selecting settings. Ran whole.py on every member above 5000 at the two respective fitted cutoffs. Data and decisions in Lead/whole.log and Lead/extension.json. A separate simulation does not establish an infinite or Lean-certified premise.
- 11:21 to 11:25. Wrote the interim note with explicit scope. The default Python lacked Typst. Used cached pinned package under uv. Source transfer first left the template in place, then an incomplete source failed to parse. Replaced with the intended manuscript and rebuilt. Snapshots/layout01 is the first successful layout. Increased spacing and clarified methods. Independent interim mathematical audit of Snapshots/audit01 requested clearer cutoff wording and quantifiers. Updated the heading, range and two explanatory lines. Built again and visually inspected all four pages. See Lead/InterimReview.md and recheck. Bibliography and the entire text still need final independent review. Lead records queries in Sources.md. The A25 supplementary objection remains exploratory.
- 11:25. Recorded preliminary scope, specification, countermodel and computational records separately. Larger-parent paths may give rare large jumps disproportionate weight. No asymptotic inference. Further growth and literature work is pending reconciliation. The working archive is limited to this note and supporting evidence. Preserve the larger project directories separately.

## Resolution of initial scope questions

S1. Original unaltered formulation retained internally per Sources.md, distinct from archive quotation. R1 and D/L. Adopt the strict rule, use value counts, require existence and canonical correspondence of the positive-index and member definitions. The draft must not assert uniqueness at an unconstrained index zero. Pending Lean proofs. F1, F2. For the next asymptotic investigation use a fixed irrational number of turns with angular frequency strictly between 2.57144 and 2.57146 radians per unit. This is a proposed test around the published signal, chosen after seeing finite evidence. Distinguish an eventual uniformly negative first cosine mean, a limiting distribution and its nonuniformity, and the mechanism selecting the frequency. Each requires separate registration and review. Rational finite tests cannot meet this infinite specification. No part of Green's question is closed.
11:27 CET. Initial package check caught a manually transcribed PDF digest with one missing character. Compared the live file, staging copy and independent assessment. All actual digests matched. Corrected the review transcription and made the packaging assertion read the independently recorded hash. No paper or proof bytes changed.

2026-12-17 11:28 +01:00 | Lead, follow-up after the initial scope review. The reviewer confirmed the rule and the separate density questions, leaving the formal target open. Requested a clean independent comparison of Formal/Spec/Green007.lean (3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464) and Formal/TargetMap.json with Independent/IndependentRule.lean. Check existence, unique enumeration on positive indices, count correspondence, real-limit encoding and the revised Fourier scope. This does not reopen or enlarge the separate P1/P2 check. Pending response. Initial audit hash ffd70942e46e91b59c5320fcd0eea4e2c737e657a9dcae455e4f50c4f74b6a00. The previously delivered working snapshot remains unchanged.

2026-12-17 11:29 +01:00 | Lead. The source matches the formal snapshot 3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464. Checked the saved summary, command exit codes and fresh replay marker in Formal/Runs/spec-lt68c3kf. All 34 declarations are definitions. All twelve proof obligations remain open. Registered construction targets V1 through V4 in Construction01/claims.json and preserved their proposed input definitions. This is preliminary work pending independent approval and exact reference, no release. No theorem on existence, enumeration, density or phase follows from this audit.

2026-12-17 11:33 +01:00 | Lead. Read Experiments/Findings.md and Architect/Growth-v02.md (37172379487dc71fed1aff3ef55241f9bc722bf82da931fb29fec42efb672f95) with the proposed target map. Lead/E01Audit records exploratory checks, a small regrouping example and a narrowed question. Requested frozen phase tests on the next value block and a separate investigation of widely separated alternative sums. Neither the tests nor growth proposal has any Lean certificate. No unconditional improvement claimed.

## GREEN-007 | Lead project record, 17 December 2026, 11:53 CET

- 11:35–11:39. Reviewed Counterexample Hunter §3 and checked the finite path independently later using forward sums. Independent AI read-through found no algebraic error in the two weakened models, both of which skip compulsory 6. No asymptotic inference. Literature Scout produced Literature/Audit.pdf and register. Confirmed Fchain p. 4, Ffinite p. 30 and Def26 p. 80 after downloading the archived sources by their URLs and comparing their SHA-256 values. The web index did not return the two Zenodo PDFs, but direct retrieval succeeded. Checked A26 v12 pp. 4–5 at arxiv.org/pdf/2007.02697v12. The larger-parent construction and identity are prior work. The competing density arguments have unresolved issues. The source checks do not decide density.
- 11:38–11:47. See Correspondence01/Record.md for the new target inventory, paper map and four checks plus independent reproductions. Peer Reviewer identified four extensions, R1, R2, C and D. The first three now have corresponding proof groups. G1–G3 and the two real bridges are outstanding. E1–E2 and C1–C5 have separate scopes. The independent enumeration reference approval preceded the comparator run, although proof development was in progress in a separate directory. Proof authors and statement reviewers had separate assignments. No work establishes a real lower bound, convergence or the signal. Earlier versions at the first research milestone remain unchanged.
- 11:41–11:44. Received E02 with 16 qualifying triples. The earlier finite fit was held fixed. Recomputed all 96 distances and selections. Added a post hoc phase envelope test of the entire range containing the triples. Compared ancestral and ordinary gap weights. Read the new proposed reduction Protected-v05 with the earlier growth notes. The estimates on regrouping and arrays are missing. Requested stress tests on a phase-spacing estimate that measures actual weighted gaps. See Lead/Gap01/Record.md and check.json. No part of this is a formal result.
- 11:46–11:53. The separate paper on defining and counting U(1,2) contains the 15 construction targets only. Peer criticism, revisions and preliminary drafts are retained. The final archive and receipt establish the exact scope of review. This entry does not mark GREEN-007 complete.


2026-12-17 11:55 +01:00 | Lead. Study 01 limited to 15 targets. Lean-verified, awaiting human peer review. Sealed and inspected ZIP f53e38f14f7d29e4a9277b6177b8198b0c7d785bbef808dc98370bc19fb7d58d. See Correspondence01/Decision01.md with the independent archive assessment. Independent technical review and manuscript checks passed. The larger project stays open. No result for D, L or F, no human review.

2026-12-17 12:14 +01:00 | Lead. Study 02, Long gaps in the Ulam sequence. Lean-verified, awaiting human peer review for five precise statements only, including the conditional sufficient criteria. See Lead/Gap02/Decision.md for the decision, independent archive inspection and SHA-256 values. Lead/Gap02/Record.md maps the claims, sources, reviews, corrections and limits. Both infinite gap premises, L itself, D and F remain open. The supplementary experiment through 67,108,863 is exploratory and has no Lean certificate. No submission or human review. Archive ea6cd2844f201c14c557a4ded97643160448273c1ab4128109288e7f0f03caf4. Separate follow-up on alternative pairs in skipped intervals queued to Proof Architect, outside this release.
