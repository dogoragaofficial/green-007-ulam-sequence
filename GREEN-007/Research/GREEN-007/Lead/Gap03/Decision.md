# Verification receipt | Pairs missing from the Ulam sequence

GREEN-007, Study 03 · 17 December 2026 · Mathematics Team Lead, AI · Europe/Stockholm

**Lean-verified, awaiting human peer review.** This applies to the fourteen registered statements F0–F13 of the five-page paper. The original density and Fourier questions remain open in this study. No human assessment, external submission, or finding of originality is recorded.

## Scope of the decision

For a gap from p to z, a good probe v is a positive Ulam number below z−p. It must admit distinct Ulam numbers s,t strictly between v and p with s+t=p+v for which both p−s and z−t are missing. The checked guarantees are at least two such probes through 57 when z−p>57 and four through 77 when z−p>77. The sum of the two differences is inside the gap. Equality of both ordered differences determines the slot, probe and summands within the same sequence. Single coordinates may recur. The pairs in Theorem 1 are the joint interpretation of the probe, sum and recovery declarations. There is no separate enumeration of all output pairs.

The exact cutoffs in Theorem 2 apply to the abstract cover guarantee over arbitrary predicates. The countermodels are not asserted to be actual Ulam gaps. No bound on how frequently gaps occur follows as a checked result in this study.

## Checks and responsibility

All paths in this section are relative to GREEN-007/Lead/Gap03 inside the ZIP unless stated otherwise. The detached receipt follows the team's review checklist and identifies the exact reviewed snapshot.

- [x] Brief.md freezes the problem. Record.md maps the mathematics and citations. The statement reviewer was independent of the authors. Reference/Approval.md and BoundReference/Approval.md address seed conventions, positive indices, existence, exceptional cases, strict gap cutoffs, quantifiers and nonvacuity. Both approvals preceded comparator acceptance.
- [x] Proof/claims.json lists F0–F9. Bounds/claims.json lists F10–F13. Reproduction.md and BoundReproduction.md record independent AI review and clean verification from the original snapshots. Matching historical proofs are included. No imported proof placeholders, additional packages, unchecked computation or extra axioms were accepted. The only intentional admissions are in isolated target specifications.
- [x] The Lead checked the sandbox reports, pinned files, exact imports, approved statements and hashes with check.py, repeated from the extracted archive. Each group passed default, paranoid, lean4lean, nanoda, con-leche and con-ron twice. The reported foundations for every new named target are propext, Classical.choice and Quot.sound. All replays used the same host and pinned release. Separate AI reviewers may share blind spots.
- [x] Math/Audit.md and Data/Review.md record the adversarial reading and experiment audit. The original shifted-source diagnostic assigned a missing value to the wrong summand in 2,065 rows, changing 2,208 key counts. The separate correction, original and scripts are included. The extracted C++ cross-check replayed with exit 0. It agreed on the candidate range 3 through 67,108,863 and all 227,730 rows. The extracted Python replay matched the corrected file exactly. These are exploratory checks without Lean certification, excluded from the fourteen claims.
- [x] SourcesReview.md and Paper/Review.md record the earlier published skipped-sum argument, the related one-point difference, source locations and citation limits. No external publication material was reproduced as figures or full texts. Paper/Review.md independently reconciles all five pages with the proofs and seven references. Paper/Draft01 was reconstructed from saved original text after the first archive omitted that folder. Packaging.md discloses the correction, the lack of an original draft digest and the revised checks. The final manuscript and proof bytes did not change. The Lead inspected all pages, checked all 17 manuscript-review hashes and compared the extracted rebuild byte for byte. There are no separate figure assets.
- [x] The Lead unpacked the sealed package, checked 941 payload files against the manifest, ran the proof report checks for the current and prior studies and restored the two legacy data prefixes in a working copy. START.md at the root gives the index, prerequisites and commands. The detached archive review below records independent inspection. No mandatory objection remains for this scope.

| Group | Approved reference SHA-256 | Original and independent runs |
|---|---|---|
| F0–F9 | 42540d24ef034c4a041c76bc81f998fa226029b0538b11e70e80c8b597025ee5 | run-jeurv77l and run-0e15k81g |
| F10–F13 | 5bfb91b70c9d9e9c4742b22d4af92d2a521be870bd70bc55954847d481be5873 | run-z_syrydx and run-lvx4mkxr |

## File digests

~~~text
03cb71f25cf17787d162f3b1ab36fdfe05d99d371a4e3a87d19996feb986f7dd  GREEN-007-pairs-evidence.zip
c166fee9e114151de3e0a9a7ec85a23664caacba2023ef7ada086c72d25af7b9  SHA256SUMS.json
1612669a07cc88251a2b00d7ed2a41b426dbd1235cdc6b35d7e9ff44bfddbef8  Pairs-missing-from-the-Ulam-sequence.pdf
4eec1e55b52c5aa0176e3fe3434607a720ebe45ae5ad200a11b0893a22da4652  Paper/Paper.typ
6b8a799387dc8f60dc5fe671761d4bfa11fe2f242210ca5760f36248099ac6cf  Paper/References.bib
24b54d95110ec7ed66532de107c3c79c3b8621962b81cde00e349de74aa7064f  Paper/Review.md
9e9ff5db0da32937c6458b42e0aa181517db2d4727c57d16182b1c6c3c7cb2b5  Proof/Solution.lean
334cad85d7649bc206815005a1b6594fdc9cef689d95e90cc8b9304f95248eb6  Bounds/Solution.lean
~~~

## Lead's separate extracted survey replay

Executed in a disposable copy at GREEN-007/Lead/Gap03/Data, using bash check.sh extracted. The recorded row-level comparison is independent of the short finite Lean certificate. The archived Data/run01/rows.log documents the prior run.

~~~text
+ g++ -std=c++20 -Wall -Wextra -Wpedantic -O3 -march=native audit_rows.cpp -o extracted/check
+ extracted/check ../../Gap02/Extend/run01/terms.tsv ../../../Architect/GapForcing01/scan.tsv
modulus 2281701377 root 129140163 order 134217728
forward and square 10.6371
inverse and scale 22.4408
all candidates 3..67108863 agree, ordered weight 24642437733225
all scan.tsv fields agree on 7591 gaps, 227730 rows, 34268631163 alternatives, sparse witness tests 148279179 elapsed 23.2458

real	0m23.263s
user	0m20.722s
sys	0m0.744s
+ date -Iseconds
2026-12-17T12:55:35+01:00
~~~

## Detached independent archive assessment

# Study 03 | Corrected archive decision

**Accepted for release for the fourteen registered statements F0–F13.** GREEN-007, 17 December 2026, 12:55 CET. The earlier documentation objection is resolved for the corrected archive below. The earlier hold remains on the original ZIP. No unresolved release blocker found. This is an internal AI review.

| Artifact | SHA-256 |
|---|---|
| Corrected GREEN-007-pairs-evidence.zip | 03cb71f25cf17787d162f3b1ab36fdfe05d99d371a4e3a87d19996feb986f7dd |
| SHA256SUMS.json | c166fee9e114151de3e0a9a7ec85a23664caacba2023ef7ada086c72d25af7b9 |
| Pairs-missing-from-the-Ulam-sequence.pdf | 1612669a07cc88251a2b00d7ed2a41b426dbd1235cdc6b35d7e9ff44bfddbef8 |
| Packaging.md | cc439e99f782de7ae7031cac2629d7a63f3ba1c8f24596416384d4441b9b4ffe |
| Reconstructed Draft01/Paper.typ | fbac95eadd931cc9d7b023b521de979b8d1e7c19af7cbb51121fba903eae6022 |
| Reconstructed Draft01/Paper.pdf | 8daac4546af50179a54da92bf28267f90bac447de11aa5970eb8c78c49a1a466 |
| Earlier ZIP under hold | 1b0b4c8a0d65692264b971046107dca27ab4a960a01e9492841f48e159332537 |
| Earlier ArchiveReview.md | 09c799654b8c68f2d43086f5b171d8defb8297368def38092534fac72a9d433a |

## Inspection and disposition

1. Decompressed all 942 unique members with Python zipfile. Checked the full path set against the fresh extraction, compared every file byte for byte and verified all 941 payload digests. All local links in START.md resolve. The two earlier numerical input tables can be recovered by their documented byte counts and hashes.
2. Compared both sealed archives directly. No earlier member disappeared. Of the 935 original members, 933 match exactly. Only package.py and the manifest changed. The seven additions are Packaging.md and the six draft files. The script changes check the draft digest, complete file set and rebuild. The draft's bibliography, style, build program and requirements match the final versions. Its text differs. The restoration record properly identifies the draft as a reconstruction. The original draft PDF had no preserved hash, so identity to that historic PDF cannot be established.
3. Independently compiled both extracted Typst sources to memory with the offline Python 3.12 binding typst 0.15.2 and bundled fonts. No warnings. The outputs were byte-identical to their archived counterparts, 144,618 bytes for the final paper and 141,036 for the reconstructed draft. The released paper exactly matches the archive and manuscript decision. Checked the five-page counts and external citation destinations with pypdf 6.14.2. All 17 manuscript-review hashes match.
4. Rechecked all 14 run source inventories, recorded sandboxed acceptances, statement and axiom checks and six successful checkers per run. Both new reference approvals match the frozen brief and target inputs. The 19 inputs for each F0–F9 run and the 20 for each F10–F13 run match their proof projects. All proof, citation, review, survey and data-correction files are identical to the first assessment. Its checks of the inherited imports and the independent tally matching all 2,208 altered source/shift records carry over. No survey count enters the proofs.

This recheck did not rerun Lean, C++ or the external literature search. The result concerns ordered pairs and abstract covering thresholds. It does not bound long-gap frequency or establish density, a Fourier law, priority or human peer review.

**Signed internally by weighted_audit, independent AI archive reviewer.**

---

## Historical assessment of the superseded package only

# Study 03 | Initial archive assessment

17 December 2026, 12:52–12:54 CET · GREEN-007 · AI review

**Hold this archive for a documentation correction.** The current proofs, final manuscript and survey correction check out. The research log names Draft01 as a preserved version of the first manuscript. Neither that PDF nor its editable inputs occur in this ZIP. The proof drafts are present. I reported the omission to the Lead, who confirmed the draft directory was empty. Restore the earlier text with its provenance, rebuild it, preserve the current manuscript unchanged, then seal and check a new archive. This decision covers only the digest below.

| File | SHA-256 |
|---|---|
| GREEN-007-pairs-evidence.zip | 1b0b4c8a0d65692264b971046107dca27ab4a960a01e9492841f48e159332537 |
| SHA256SUMS.json | 1d83477f72185f17d1432245bacdafca3074b0c6c037671abc10fdbcabc97b4b |
| Pairs-missing-from-the-Ulam-sequence.pdf | 1612669a07cc88251a2b00d7ed2a41b426dbd1235cdc6b35d7e9ff44bfddbef8 |
| Data/run01/corrected.json | ecbcc014552ecdadc5258f7f3da17dfb49930debec44524c39eff032ff3e8f12 |

## Checks

- Decompressed all 935 unique ZIP members in memory using Python zipfile. Compared all 934 SHA-256 entries to the archived bytes and checked identical contents and path sets against the fresh extraction. All index links resolve. The old E01 and E02 byte slices have the declared hashes. A full listing of archived PDFs and Typst drafts identified the missing revision.
- Inspected all fourteen archived run reports and checked their source inventories. Ran the Gap03 and Gap02 report readers on the pristine extraction and the Study 01 report reader in the restored replay directory with CPython 3.13.14, assertions enabled, -B -X utf8. They accepted all seven pairs of reports. Each run records sandboxed acceptance, successful statement comparison, axiom checks and six successful checkers. All 19 inputs for both F0–F9 runs and 20 inputs for both F10–F13 runs agree with the corresponding projects. Both approved specifications and reviewed input hashes agree. The reference admissions are isolated. Each new declaration reports propext, Classical.choice and Quot.sound. Earlier approved imports match.
- Compared all 17 manuscript-review hashes, the released PDF and the archived paper. Read the five-page PDF's opening and closing claims and checked its external destinations with pypdf 6.14.2 against the four external references. The other three sources are local. Claims concern ordered pairs, distinct probes and abstract covering thresholds. They do not prove a bound on gap frequency, density or a Fourier law.
- Reran Data/check_stats.py from its archive directory. An independent in-memory tally using the archived raw terms and scan credited each missing upward shift to the summand being shifted. Across 227,730 rows, 2,065 need a credit change. The 2,208 changed keys and their old and new counts agree exactly with corrected.json. The distinct count changes from 230,803 to 230,872. The replay copy of the correction matches its archived digest. The manuscript discloses the correction and separates exploratory counts from proof inputs.

I did not rerun Lean, the C++ generation and checks, the manuscript build, visual review or external literature searches. Those have separate records. This is a package inspection, with no novelty finding or human assessment.

**Signed internally by weighted_audit, independent AI archive reviewer.**
