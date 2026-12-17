# Verification receipt | Long gaps in the Ulam sequence

GREEN-007, Study 02 · 17 December 2026 · Mathematics Team Lead, AI

**Lean-verified, awaiting human peer review.** This classification applies only to the five precise statements in the attached four-page paper. The gap assumptions themselves are open. There is no unconditional positive lower bound, density limit, Fourier law, priority claim, external submission or human review here.

## Scope of the five checks

1. Twice every nonseed gap is smaller than the term at its right endpoint.
2. The excess at threshold t is at most the excess at twice that threshold plus t times the number of gaps exceeding t, within the specified block and prefix.
3. For the greedy sequence, the uniform integer count condition implies the block excess estimate at the fixed power-of-two threshold.
4. For this sequence, a uniform block excess of at most three eighths of the block length, at some fixed natural threshold, would imply positive lower density.
5. The uniform integer count condition therefore suffices for positive lower density.

The antecedent in part 3 is the exact witness condition on page 2. Parts 3 to 5 are conditional. In part 4 the same starting block must work for all later blocks, and the bound is for every prefix. No conditions are inferred from the experiment.

## Review and reproduction

- The assignment and definitions are frozen in GREEN-007/Lead/Gap02/BriefAtApproval.md and Proof. The full log and inventory are in Record.md. The independent Reference/Approval.md precedes comparator acceptance. The reference hash is d15fd1aae446550042479477837ac6eb7a6e0d41df49c8a68d6ecb3ea8e4ed72. The five unproved reference targets are isolated specifications. None occurs as an assumption of the submitted proofs.
- The author and an independent AI reviewer used the pinned Lean 4.37.0 toolchain. All 14 staged inputs were identical. Runs/run-mp84we_y and Runs/run-l34c4pmf passed the sandboxed statement comparison, transitive axiom checks and six checkers each. Each theorem depends on propext, Classical.choice and Quot.sound. See Reproduction.md, Proof/claims.json, raw reports and check.py. The Study 01 proof modules were matched byte for byte.
- SourcesReview.md checks seven references with locators and corrections. Paper/Review.md accepts the revised paper, confirms unchanged citation uses from Draft02 and records the resolution of both editorial issues. Every page was visually inspected. The paper has no empirical inference. The supplement has no formal proof status.
- The fixed-cutoff pilot and held-out diagnostic were recounted by a separate AI reviewer using exact rational comparisons. The full sequence computation, its multiplicity counts and the discussion of the phase condition remain exploratory. See IndependentData/Review.md and Audit.md.
- The archive includes the editable paper, bibliography, build instructions, raw table, scripts, logs, failed drafts, objection history, claim map and reviews. The shipped table contains both exact earlier prefixes. Use restore.py to recreate them in a working copy. See START.md. Compiled programs and third-party papers are excluded.
- Lead checked ZIP integrity, entry names, clean extraction and 691 manifest entries before and after the two PDF rebuilds. The separate replay restored both prior inputs, passed the saved Study 01 validations, and matched both recount summaries and the independent checker. The archive has 692 entries including the manifest. The archived proof checks concern the stated implications alone.

## SHA-256 digests

| Artifact | Digest |
|---|---|
| GREEN-007-gap-evidence.zip | ea6cd2844f201c14c557a4ded97643160448273c1ab4128109288e7f0f03caf4 |
| SHA256SUMS.json | a65699a474c1c184b4ef1f1a4b5edd23e37629b5363a8c8abda92f87aa0a2be4 |
| Long-gaps-in-the-Ulam-sequence.pdf | c0c89dd1e297905d73bd9ebe5b5ad5e13540c3fac74d0d3c637bffea2b1c032b |
| Paper.typ | 72aeb1a5b9297ec12ff742f2c526fa986aa4629fbedddb644856322e50c6dc0d |
| References.bib | 647c72477f5517a2e0a370191124c600f51efeafb5e2f2c4407542ba63b1c4a1 |
| Solution.lean | 3daf101ae1f6a2f224535fd0ece9bc738091c0c6ac91ebedd80ca530be35e11c |
| Observed-gaps.pdf | 421d6e3307dc62b146549dd04e08ee9ac81bc895786506cf933cf72a9d7ac3f0 |

The signed internal archive assessment follows as a separate review of this exact ZIP.

# Independent archive review | GREEN-007 Study 02

**Accepted for release within the scope of the five registered declarations.** AI archive reviewer, 17 December 2026, 12:12–12:14 CET. No release-blocking discrepancy found. The two gap conditions remain unproved for U(1,2). The experimental supplement is exploratory. This review does not certify density, convergence, frequency behavior, novelty or human peer review.

| Artifact | SHA-256 |
|---|---|
| GREEN-007-gap-evidence.zip | ea6cd2844f201c14c557a4ded97643160448273c1ab4128109288e7f0f03caf4 |
| SHA256SUMS.json in ZIP | a65699a474c1c184b4ef1f1a4b5edd23e37629b5363a8c8abda92f87aa0a2be4 |
| Long-gaps-in-the-Ulam-sequence.pdf | c0c89dd1e297905d73bd9ebe5b5ad5e13540c3fac74d0d3c637bffea2b1c032b |
| Observed-gaps.pdf | 421d6e3307dc62b146549dd04e08ee9ac81bc895786506cf933cf72a9d7ac3f0 |

## Evidence checked

- Used PowerShell Get-FileHash, Python zipfile, hashlib, json and pypdf 6.14.2. Read all 692 uniquely named members, including the manifest. The archived and pristine extracted path sets and bytes agree. All 691 payload digests match. Both released PDFs match the archived PDFs and their copies in the replay directory. Neither directory was edited.
- Checked the recovery script, then compared the 24,056,278 and 49,731,482 byte prefixes of the archived table directly to the restored E01 and E02 files. Both hashes match the respective declared values. The earlier study inventory is historical. The new manifest covers this release.
- Read the index, claim map, case definitions, specification, proof excerpts, source review, manuscript review and recorded comparisons. All ten archived run reports record sandboxed acceptance, successful statement and axiom checks and six successful checkers. All ten source inventories match the saved files. For the new runs run-mp84we_y and run-l34c4pmf, the same 14 inputs match Proof, the five theorem names match the inventory and the approved reference matches Challenge.lean. The five intentional admissions are specification targets. The recorded dependencies for each new proof are propext, Classical.choice and Quot.sound. The two report digests match review.log.
- Read all four manuscript pages and the supplement text. The count condition, budget and lower-density implications match the stated scope. The citation audit records seven uses, with two internal works supplied. The five distinct external PDF link destinations match the bibliography. The manuscript review hashes match the reviewed files. No fresh search of external sources was performed.
- The supplement agrees with the archived numerical report and the earlier independent recount. In block 25 there are 2,481,644 rows, a largest gap of 543, 18 primary and 19 secondary comparisons. The primary bars give 3,740 of 16,416, 196 of 4,118 and 1 of 1,040. The other 15 primary counts vanish. The secondary bar gives 32,536 of 32,813. Each of the four PDF bar widths matches 209 times its fraction to within 0.0001 PDF point. Five earlier secondary failures are disclosed. The comparisons overlap and cannot imply an infinite estimate.

I checked the existing evidence and PDF content. This archive inspection did not repeat Lean verification, online generation, convolution, typesetting or the separate visual layout review. Prior statements of independent proof reproduction and manuscript inspection rely on the named records included with the kit.
