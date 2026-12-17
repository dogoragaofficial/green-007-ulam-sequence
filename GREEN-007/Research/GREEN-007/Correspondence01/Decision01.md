# GREEN-007 | Study 01 decision and extraction receipt

**Lean-verified, awaiting human peer review** for the 15 construction and counting statements in *Counting the classical Ulam sequence* only. The underlying density and Fourier questions are unresolved here. No claim of mathematical priority, no external submission and no human review. Mathematics Team Lead, internal AI, 17 December 2026, Europe/Stockholm.

## Scope of decision

The one-based least-successor rule on positive indices, the zero-based rule and the recursively computed membership predicate describe the same classical sequence. There exists a greedy sequence. Its positive-index values are unique, its member values are unbounded, and counting true bits through each nonnegative integer N agrees with counting the positive indices whose terms are at most N. Index zero is unused in the one-based rule. The existence, membership and counting claims are broken into individual named declarations.

The separate experiments, phase estimates, proposed growth bounds, weakened comparison sequences, literature objections and unpublished work are exploratory. The checks on the 15 proofs do not cover the correctness of a numerical file or the implementation of a large simulation. They do not predict a density or select a frequency. The five further targets in Correspondence01/Analysis are excluded.

## Decision record

The archived brief, independent readings and four reference approvals cover the original question, strict advancement, endpoint conventions, nonvacuity, quantifier order, positive indices, ordered distinct pairs and prior work. See GREEN-007/Correspondence01/Record.md for the map to each declaration and review. The references were frozen before the comparator runs. The reference bodies are isolated unproved targets. The proof dependency closures have no unfinished steps.

| Targets | First run | Independent clean reproduction | Inputs matched |
|---|---|---|---:|
| V1–V4 | run-24g633o0 | run-g4fxot4c | 8 |
| R2p, R2a, R2b, R1 | run-6qg8grkk | run-yt6m80ga | 9 |
| E2, C2, E1 | run-jwor1vpk | run-qx1pk45c | 9 |
| C1, C3, C4, C5 | run-t_f6uqcn | run-hajp18wy | 12 |

Each group passed all six checkers twice. V1 uses propext only. The remaining targets use propext, Classical.choice and Quot.sound. Independent AI reviewers worked from separate source copies on the same host and pinned toolchain. This provides internal reproduction, with the limitations of a shared environment. The proof and report records are under Runs and the four Reproduction01.md files. Signed review of all 15 statements in the revised paper, its five citations and its rendering is in Paper01/ManuscriptReview.md. Clarifications in the paper and the revised bibliography required no changes to the formal inputs. No proof evidence is imported by citation.

## Sealed deliverables

The Lead compared the archive after extraction with the complete SHA-256 inventory, audited both saved reports in all four groups, rebuilt the PDF byte for byte from the extracted source, and verified the inventory again. All 566 payload files matched. The ZIP also contains the inventory itself. The separate exploratory gap and angle script reproduced its saved JSON on the extracted data. No Lean certificate is claimed for that computation.

| Item | SHA-256 |
|---|---|
| GREEN-007-foundations-evidence.zip | f53e38f14f7d29e4a9277b6177b8198b0c7d785bbef808dc98370bc19fb7d58d |
| SHA256SUMS.json | 936228ab289d3abcec13d97c3b9d645aa64f816a2d4970641efb9f4e6b9ddb97 |
| Counting-the-classical-Ulam-sequence.pdf | 7e11f5848e271082731b0c86a321ad87390947bd47d3eb1d44ab47e6a506d60c |
| Paper.typ | 4fb88b38f48a75015fd0da815b28b522cd51534538b26eeb1f8231f5249dfb79 |
| References.bib | 289723705e0e8b9c70e834bce3526fa0bc0546eba3d03d755b0077bed62cf1fc |

The delivery PDF and archived Paper.pdf are identical. Begin with START.md for the editable files, citations, replay commands and the distinction between the study and the exploratory annex. No external assessment from a mathematician has been received.

---

# GREEN-007 | Study 01 | Independent archive review

**Pass for the sealed evidence package covering 15 construction, correspondence and counting claims.** Internal AI inspection on 17 December 2026, Europe/Stockholm.

- ZIP `GREEN-007-foundations-evidence.zip` SHA-256 `f53e38f14f7d29e4a9277b6177b8198b0c7d785bbef808dc98370bc19fb7d58d`.
- Embedded `SHA256SUMS.json` SHA-256 `936228ab289d3abcec13d97c3b9d645aa64f816a2d4970641efb9f4e6b9ddb97`.
- Python 3.12 read-only `zipfile` inspection passed CRC checks. All 567 paths are unique, including under case folding. Every one of the 566 payload files matched its recomputed SHA-256. Only the manifest itself is excluded.

I checked both copies of `START.md`, `GREEN-007/Correspondence01/Record.md` and the live `Paper01` files. The revised PDF, editable source, layout, bibliography and build inputs match the signed `ManuscriptReview.md` (SHA-256 `e420fd2657223541d458bc650a9a86dc2cd39cb0c25a4dcb85bfc1f2f14e8926`). The five citation keys and corrected K26 opening-paragraph locator agree with that review. The PDF SHA-256 is `7e11f5848e271082731b0c86a321ad87390947bd47d3eb1d44ab47e6a506d60c`.

The four comparison projects cover precisely V1–V4, E1–E2, R1, R2p, R2a, R2b and C1–C5. I matched their targets, source inventories, approved references and eight run snapshots. All eight report hashes occur in the independent reproduction records. I rechecked sandbox acceptance, build and export success, statement and axiom checks, six successful checkers and printed dependencies against the manuscript review.

The annex explicitly remains exploratory. G1–G3, D1–D2, asymptotics, Fourier behavior and experiments fall outside this pass. I did not rerun Lean, retest experiments or extract the ZIP in this inspection. The Lead's separate extraction check and release decision remain distinct. No human peer review is represented.

Signed electronically by **paper_audit**, independent internal AI reviewer, 17 December 2026.

