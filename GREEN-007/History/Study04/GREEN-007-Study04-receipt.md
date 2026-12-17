# GREEN-007 | Study 04 · Release decision

**Lean-verified, awaiting human peer review** for the fourteen statements S1–S14 in *What long Ulam gaps force*. Mathematics Team Lead, 17 December 2026, Europe/Stockholm. All review roles here are AI. No human peer review, claim of priority or external submission.

## What passed

S1–S8 establish a structural result about the classical Ulam sequence. Fix any requested finite number of witnesses and any initial cutoff. A common threshold exists after which every longer gap provides that many increasing offsets above the cutoff and that many ordered pairs of missing positive integers. The sums are distinct and in the gap. The theorem gives no guarantee that an individual coordinate is unique. This gives no explicit threshold and does not establish that arbitrarily long gaps occur.

S9–S14 give a necessary condition for failure of positive lower density. Under that hypothesis one increasing list of Ulam offsets works, every finite prefix simultaneously, on families of gaps with substantial excess length in arbitrarily late blocks after any fixed truncation. The positive fraction is relative to the block width. It can depend on the prefix. Ruling out such a list is a sufficient next target. We have no proof of that exclusion. A positive lower bound, a positive limiting density and the Fourier behavior asked about in GREEN-007 remain unresolved here.

## Checks and responsibility

All paths below start in GREEN-007/Lead/Gap04 unless specified. The evidence ZIP includes START.md at its root. The following checklist uses the team's PaperTemplate/Review.md. Signoffs apply only to the versions identified here.

- [x] Brief.md preserves the question, provenance and prior scope. Independent AI reviewer force_review approved the eight and six target comparisons separately at 13:13 and 13:19 CET, before acceptance. Reference/Approval.md and DensityReference/Approval.md cover definitions, quantifiers, exceptions, nonvacuity and hypotheses. Development was separate from the independent choice or check of reference. Authors were the Lead and force_math.
- [x] Record.md maps every claim and the walk diagram to the two inventories and proof files. Neither solution imports a comparator target. Intentional admissions in Challenge.lean specify the comparison statements only. No submitted proof uses one. Failed drafts and experiments are outside the solutions. The proof projects pin Lean 4.37.0 and have no external Lake packages.
- [x] Both verification groups passed default, paranoid, lean4lean, nanoda, con-leche and con-ron in the initial run and a separate clean reproduction by force_review. All fourteen target declarations report precisely propext, Classical.choice and Quot.sound. Both pairs had identical input inventories. Reproduction.md and DensityReproduction.md give the commands and independent findings. The Lead confirmed all 34 and 37 recorded file identities respectively from the extraction. The independent replays used the same host and pinned software. AI reviewers and the checking tools can share blind spots.
- [x] Adversarial checks covered the inactive shift, non-legal repeated summands, exceptional offset, nonsimple walk, bounded-gap case, empty prefix, overlapping covers and nonuniform coefficients. The S1 wording was narrowed to at most two active shifts. Paper/Review.md checks the final wording. Only the sum has to lie inside the gap.
- [x] The literature audit in SourcesReview.md and DensitySources.md identifies antecedents and search limits. Record.md gives the citation map. Green's original PDF and page image are external to the ZIP. The Lead checked both live identities against Reference/Approval.md. Source access is via the recorded links. See [Green’s original Problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5). There are no copied third-party figures in Study 04.
- [x] Independent manuscript reviewer gap_reference required the restriction on the short shift in the Funayama comparison to be explicit. The Lead revised §6.1 and the reviewer accepted the exact final version. Paper/Draft01 and Paper/Draft02 preserve the earlier versions. All six pages, citations, links and the native graph diagram were checked. The Lead confirmed all 20 recorded manuscript review identities. The final and both earlier PDFs rebuilt byte for byte from the extracted editable sources with Typst 0.15.2.
- [x] Sealed archive and independent inspection. The Lead verified 1,253 payload files plus the manifest in a clean extraction. Evidence checks for this and all earlier studies passed. There are 18 recorded verification directories in total. The independent archive assessment appears below. The present receipt is detached to avoid circular hashing.
- [x] Exploratory records are preserved separately in the archive under GREEN-007/Architect/Reuse01 and GREEN-007/Experiments/Reuse01. The Lead ran the four Python scripts in the former from a disposable extracted copy. All twelve manifest hashes matched after replay. The Bash, C++ and Python replay in the latter matched all fifteen TSV and JSON outputs and cases.log exactly. The runs used the commands in START.md. These comparisons concern file reproducibility only. No sample statistic, empirical extremum, packing proposal or general bound on reuse is certified here.

## Exact snapshots

| Scope | Reference SHA-256 | Initial run | Independent run | Identical inputs |
|---|---|---|---|---:|
| S1–S8 | ed3d136e8d6e69a1f32832ab07e03712f60b554b7f5c28d1e67a04c5e820b0fc | run-he7ii16a | run-qexmls6r | 24 |
| S9–S14 | 3747c0e2fc2b8e2d77eba469b087245ccd8b7394be62e0877b7b4ef91d979d0c | run-ng3nbc7c | run-6q65mvka | 27 |

SHA-256 identities, using the release PDF filename for the identical archived Paper/Paper.pdf.

~~~text
12570cc0984853e8f1c95bd14be3ffb3838cb69b7f2d4c0f35cdf297175c0511  What-long-Ulam-gaps-force.pdf
b60ee1f94788a00c0d1e007720b73b2a6b56a3e7d282a42acb5ef631f50ba6f1  Paper/Paper.typ
e461d3fa04808762297854b79230931d3cdaae01ec5ed26a8b20c2568bc0739a  Paper/References.bib
224971ef800c308000a1f6899af2b44cd1741036f9c6f3f0e4168ad5af4c81f6  Paper/Review.md
f0ffe71199f54efe619457e78b7a85adc32b778200cdc34b02b88a69054c24a4  SHA256SUMS.json
d01cf7b34cda2784fbb96f6ff31c103246b183aab775486a1456f50b1cd47d52  GREEN-007-offsets-evidence.zip
~~~

## Detached archive assessment

**Accepted for release within the scope of S1–S14.** GREEN-007, 17 December 2026, 13:30–13:32 CET. Internal AI review against the supplied STANDARD.md. No unresolved mandatory archive issue found. The recorded result is partial. There is no human verdict, novelty determination or resolution of density or Fourier behavior.

### Release identities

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

### What I checked

1. Decompressed all 1,254 ZIP members in memory and compared each byte with the fresh extraction. All 1,253 payload digests match. No unexpected path, absolute path, traversal, backslash, symlink, duplicate or case collision found. The supplied PDF matches the archive. All 942 members of the corrected Study 03 ZIP match exactly after the two documented root index and manifest renames.
2. Read START.md, the research record, claim map, two formal inventories, definitions, comparator targets, statement approvals, reproduction evidence and manuscript decision. Checked relative Markdown link targets in the index and Study 04 records. Checked all 20 reviewed file hashes. The clarification about at most two linked shifts and the revised offset range in the literature comparison are recorded. The proof drafts, mathematical development, failures, source audits and experimental records are separate from accepted proof inputs. The 12 mathematical-proposal and 39 experimental manifest items match, including the shared inputs. Their empirical conclusions remain exploratory.
3. Ran the archived Gap04/check.py in the extraction with CPython 3.13, assertions enabled, -B -X utf8. Independently traced the local imports from each Solution and Challenge. The 18 and 21 solution-side modules exclude the comparator specifications and show no proof omissions, custom axioms or native decisions. The reference targets contain the expected eight and six isolated admissions. The earlier Structure import and the ProbesTail copy of the first group's solution match the reviewed sources.
4. Checked the four raw reports, 24 and 27 inputs per pair, identical source hashes, independent approvals and signed reproduction records. Both run-he7ii16a and run-qexmls6r, and both run-ng3nbc7c and run-6q65mvka, report sandboxed acceptance. The builds, exports, dependency resolution, statement comparison, axiom checks and all six kernel outcomes succeeded. Every new declaration reports precisely propext, Classical.choice and Quot.sound.
5. Rebuilt all three manuscripts to memory with the offline Python 3.12 binding typst 0.15.2, ignoring system fonts. All three builds matched their six-page PDFs byte for byte with no warnings. Draft01 and Draft02 each retain the five editable inputs and PDF. Their PDF digests are d017ef744e3cfe550b874f67507f09f5954299e00e469fba11032917d9ac352f and aeddb271d93b74f695b342e283de3c61d298fa9e226140273d239e101ed12ecd. The final PDF has 156,008 bytes. With pypdf 6.14.2 I compared the six external destinations with the bibliography in every version and checked the 25 final internal destinations against real pages. I compared the main statements, threshold argument, excess selection and conclusion with the inventory and reviews.

### Limits

The threshold precedes each qualifying gap but depends on the finite demand. The paper does not assert that arbitrarily long gaps exist. The persistence statement assumes failure of positive lower density, and its excess fraction can vary with prefix length. Excluding persistence remains unresolved. The experiments supply no proof premise.

I examined existing Lean runs rather than generating a third set. I did not repeat the exploratory computations, external searches, or page-by-page visual inspection. Those checks have separate records. This decision covers only the specified archive and PDF.

**Signed internally by weighted_audit, independent AI archive reviewer.**

## Lead decision

The release criteria are met for S1–S14 at the hashes above. Signed internally by Mathematics Team Lead, 17 December 2026, 13:33 CET. The project remains open. Any later human assessment must identify the reviewed version, reviewer, findings, revisions and verdict.
