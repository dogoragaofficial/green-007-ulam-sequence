# Review status | OPEN | 17 December 2026, Europe/Stockholm

Working note 01, project GREEN-007 revision 0.1. No release signoff. No human assessment. The full completion checklist is in the shared standard and remains open for all research contributions.

## Initial problem review

The independent team reviewer checked the catalogue, Green and Steinerberger against the original brief. See Independent/Initial-Audit.md, the prior independent reading, the preserved brief and the response at the end of Research.md. No approved target or solution for D, L or F. No proof of the correspondence between candidate implementations of the recurrence.

## Auxiliary review, P1 and P2 only

- [x] Dated independent reference and two exact targets. Lead/PhaseStatementReview.md. Reference SHA-256 992bd9c03e2718b14b4986921c2c719cfef5897eec41b9c6d6120a0d6a43efa5. Only the isolated comparator specification has unproved declarations. It cannot provide any proof dependency. Both modules import Init only.
- [x] Compared the proof and both reports. P1 maps to Green007.phaseSplit, Lead/Proof/Solution.lean lines 6 to 25, note p. 2 and its illustrative band. P2 maps to Green007.interiorPairs, lines 26 to 43, note pp. 2 and 4. P2 invokes P1. The proof files and comments on pp. 1 and 4 do not assert that the premise holds for the infinite sequence.
- [x] Independent reproduction from the first source snapshot. Run folders under Runs at archive root. The Lead confirmed both inventories against seven live files and both snapshots at 11:21 CET. Both accepted, sandboxed, matched statements and passed all six checkers. Each depends on propext, Classical.choice and Quot.sound. See Lead/PhaseReproduction.md for hashes, command and internal AI verdict.
- [x] Interim review of P1 and P2 in the manuscript source. Lead/InterimReview.md covers the version preserved under Snapshots/audit01. Lead/InterimRecheck.md covers the revised file and closes both wording suggestions. Current PDF SHA-256 2255532bd1fdf677c3423ba0738733bf728f4ca51fc512f7edae7a1a607412d4. Four pages visually checked by Lead after rendering with Poppler. No signoff on the full paper.

## Outstanding review

- [ ] Formal certificates for every numerical assertion on pp. 1 and 3, including the table, counts, endpoints, midpoint comparisons, controls, completeness and correctness of the generator. Ordinary software agreement alone cannot establish those claims.
- [ ] Full literature reconciliation, source licensing and originality assessment. No Lean confirmation of the issue raised about A25 on p. 4.
- [ ] All dependencies, claimed implications, definitions, main proofs and challenge resolutions checked independently. The conditional statements do not prove any unconditional assertion about Ulam numbers.
- [ ] Final editable manuscript, bibliography, rendered PDF, complete supporting material and independent archive audit. The current snapshot is an interim package only. Later revisions need renewed checks.
- [ ] Documented external assessment by an actual mathematician. No submission or outside contact has occurred.

**Lead decision.** Withhold completion. Continue work on the original sequence. No verified computational conclusion, novelty claim or human review.


2026-12-17 11:55 +01:00 | Lead. Study 01 limited to 15 targets. Lean-verified, awaiting human peer review. Sealed and inspected ZIP f53e38f14f7d29e4a9277b6177b8198b0c7d785bbef808dc98370bc19fb7d58d. See Correspondence01/Decision01.md with the independent archive assessment. Independent technical review and manuscript checks passed. The larger project stays open. No result for D, L or F, no human review.

2026-12-17 12:14 +01:00 | Lead. Study 02, Long gaps in the Ulam sequence. Lean-verified, awaiting human peer review for five precise statements only, including the conditional sufficient criteria. See Lead/Gap02/Decision.md for the decision, independent archive inspection and SHA-256 values. Lead/Gap02/Record.md maps the claims, sources, reviews, corrections and limits. Both infinite gap premises, L itself, D and F remain open. The supplementary experiment through 67,108,863 is exploratory and has no Lean certificate. No submission or human review. Archive ea6cd2844f201c14c557a4ded97643160448273c1ab4128109288e7f0f03caf4. Separate follow-up on alternative pairs in skipped intervals queued to Proof Architect, outside this release.

2026-12-17 12:56 +01:00 | Lead. Study 03, Pairs missing from the Ulam sequence. Lean-verified, awaiting human peer review for F0–F13 only. See Lead/Gap03/Record.md and Lead/Gap03/Decision.md. The paired construction and strict cutoffs give no density or phase result. Exactness concerns the abstract guarantee only. The exploratory survey's source attribution was corrected separately. The initial local ZIP lacked the first manuscript draft. Reconstructed the draft from saved text, rebuilt both PDFs and obtained a second independent archive decision. Final ZIP 03cb71f25cf17787d162f3b1ab36fdfe05d99d371a4e3a87d19996feb986f7dd, receipt 1528ec734175eda5c69d969f27dce754390676d3a1366e11eb456bd54bce769d. No human review, priority claim or external submission.

2026-12-17 13:33 +01:00 | Lead. Study 04, What long Ulam gaps force. Lean-verified, awaiting human peer review for S1–S14 only. See Lead/Gap04/Record.md and Lead/Gap04/Decision.md. Any requested finite count in sufficiently long gaps, no rate or existence of arbitrarily long gaps. Under failure of L, one increasing probe sequence with each finite prefix simultaneously good on a heavy family. No proof excluding persistence. Reuse studies remain exploratory. L, D and F remain open. No human review, priority claim or external submission. Archive d01cf7b34cda2784fbb96f6ff31c103246b183aab775486a1456f50b1cd47d52. Receipt def0b501d05a52745c8014d4fa70f628e6aa3bde65f33d6bf16877e4d2055f23.
