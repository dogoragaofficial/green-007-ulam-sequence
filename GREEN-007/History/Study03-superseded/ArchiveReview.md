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
