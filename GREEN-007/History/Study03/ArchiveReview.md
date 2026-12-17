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
