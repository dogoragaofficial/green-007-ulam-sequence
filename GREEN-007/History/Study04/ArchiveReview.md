# Study 04 | Independent archive decision

**Accepted for release within the scope of S1–S14.** GREEN-007, 17 December 2026, 13:30–13:32 CET. Internal AI review against the supplied STANDARD.md. No unresolved mandatory archive issue found. The recorded result is partial. There is no human verdict, novelty determination or resolution of density or Fourier behavior.

## Release identities

| Artifact | SHA-256 |
|---|---|
| GREEN-007-offsets-evidence.zip | d01cf7b34cda2784fbb96f6ff31c103246b183aab775486a1456f50b1cd47d52 |
| SHA256SUMS.json | f0ffe71199f54efe619457e78b7a85adc32b778200cdc34b02b88a69054c24a4 |
| What-long-Ulam-gaps-force.pdf | 12570cc0984853e8f1c95bd14be3ffb3838cb69b7f2d4c0f35cdf297175c0511 |
| Paper/Paper.typ | b60ee1f94788a00c0d1e007720b73b2a6b56a3e7d282a42acb5ef631f50ba6f1 |
| Paper/References.bib | e461d3fa04808762297854b79230931d3cdaae01ec5ed26a8b20c2568bc0739a |
| Paper/Review.md | 224971ef800c308000a1f6899af2b44cd1741036f9c6f3f0e4168ad5af4c81f6 |
| Proof/Solution.lean | e19563dfa5bdbd75afb8407531e1671693c55e420248463c98215031f759ea12 |
| Density/Solution.lean | 179cda5ec5a4b6f638646d41534e569e3c7d66eda291e2fa935a510188d33516 |
| S1–S8 source inventory, both runs | c35a9dac5ffa6f2025a34f83983f9611f367bea8b110de3c4a358e4a457b3b38 |
| S9–S14 source inventory, both runs | 2f92f6564f16dd82ff5565420dcfcbbb7cc41b2d4b8855776b9027fdc78c09f1 |

Study-specific paths above are relative to GREEN-007/Lead/Gap04.

## What I checked

1. Decompressed all 1,254 ZIP members in memory and compared each byte with the fresh extraction. All 1,253 payload digests match. No unexpected path, absolute path, traversal, backslash, symlink, duplicate or case collision found. The supplied PDF matches the archive. All 942 members of the corrected Study 03 ZIP match exactly after the two documented root index and manifest renames.
2. Read START.md, the research record, claim map, two formal inventories, definitions, comparator targets, statement approvals, reproduction evidence and manuscript decision. Checked relative Markdown link targets in the index and Study 04 records. Checked all 20 reviewed file hashes. The clarification about at most two linked shifts and the revised offset range in the literature comparison are recorded. The proof drafts, mathematical development, failures, source audits and experimental records are separate from accepted proof inputs. The 12 mathematical-proposal and 39 experimental manifest items match, including the shared inputs. Their empirical conclusions remain exploratory.
3. Ran the archived Gap04/check.py in the extraction with CPython 3.13, assertions enabled, -B -X utf8. Independently traced the local imports from each Solution and Challenge. The 18 and 21 solution-side modules exclude the comparator specifications and show no proof omissions, custom axioms or native decisions. The reference targets contain the expected eight and six isolated admissions. The earlier Structure import and the ProbesTail copy of the first group's solution match the reviewed sources.
4. Checked the four raw reports, 24 and 27 inputs per pair, identical source hashes, independent approvals and signed reproduction records. Both run-he7ii16a and run-qexmls6r, and both run-ng3nbc7c and run-6q65mvka, report sandboxed acceptance. The builds, exports, dependency resolution, statement comparison, axiom checks and all six kernel outcomes succeeded. Every new declaration reports precisely propext, Classical.choice and Quot.sound.
5. Rebuilt all three manuscripts to memory with the offline Python 3.12 binding typst 0.15.2, ignoring system fonts. All three builds matched their six-page PDFs byte for byte with no warnings. Draft01 and Draft02 each retain the five editable inputs and PDF. Their PDF digests are d017ef744e3cfe550b874f67507f09f5954299e00e469fba11032917d9ac352f and aeddb271d93b74f695b342e283de3c61d298fa9e226140273d239e101ed12ecd. The final PDF has 156,008 bytes. With pypdf 6.14.2 I compared the six external destinations with the bibliography in every version and checked the 25 final internal destinations against real pages. I compared the main statements, threshold argument, excess selection and conclusion with the inventory and reviews.

## Limits

The threshold precedes each qualifying gap but depends on the finite demand. The paper does not assert that arbitrarily long gaps exist. The persistence statement assumes failure of positive lower density, and its excess fraction can vary with prefix length. Excluding persistence remains unresolved. The experiments supply no proof premise.

I examined existing Lean runs rather than generating a third set. I did not repeat the exploratory computations, external searches, or page-by-page visual inspection. Those checks have separate records. This decision covers only the specified archive and PDF.

**Signed internally by weighted_audit, independent AI archive reviewer.**
