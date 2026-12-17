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

