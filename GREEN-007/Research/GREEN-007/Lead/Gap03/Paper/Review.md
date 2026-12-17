# Study 03 | Independent manuscript decision

**Accepted for the fourteen registered statements F0–F13 and their presentation in this manuscript.** Internal AI reviewer gap_reference, 17 December 2026, 12:48–12:50 CET, Europe/Stockholm. I was independent of the Study 03 proof and manuscript authors. I had reviewed the earlier Study 02. This decision covers the manuscript, its relation to the reported proofs and the accuracy of the cited scope. The final archive and release decision are separate. No human peer review or priority assessment is implied.

## Approved files

| Relative path | SHA-256 |
| --- | --- |
| Paper.pdf | `1612669a07cc88251a2b00d7ed2a41b426dbd1235cdc6b35d7e9ff44bfddbef8` |
| Paper.typ | `4eec1e55b52c5aa0176e3fe3434607a720ebe45ae5ad200a11b0893a22da4652` |
| References.bib | `6b8a799387dc8f60dc5fe671761d4bfa11fe2f242210ca5760f36248099ac6cf` |
| layout.typ | `f9b82f2a8379009a682e413fa709c93859b61d3d846819177807fd37de94ecca` |
| build.py | `5d424a003a9361abe15106d8a52e976a6a055ba820752e0486a711b9882871c4` |
| requirements.txt | `d10a773c029128fa7da5ca6ed6c33f1017be21d0470e1089d153224ae06213c4` |
| ../Reference/Approval.md | `9f7b2b8fc1a9e4c3608eb3bb18d142950a4b5d2dded3424824b1a1a82165bbbc` |
| ../BoundReference/Approval.md | `509923bdf338b92c6556ebea7ca65a5845a7542303be38f9ea7a679edc6334de` |
| ../Proof/claims.json | `d1795d65eaee82096ad74197c6dcc0e34923139282dc1ce0c38f7d18660fc83c` |
| ../Bounds/claims.json | `2e80b67d080251dfb3c38a5cc3a8ea4ff42b69e39da4f8bdacbc80975e248616` |
| ../Proof/ForceDefs.lean | `b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d` |
| ../Proof/Solution.lean | `9e9ff5db0da32937c6458b42e0aa181517db2d4727c57d16182b1c6c3c7cb2b5` |
| ../Bounds/Solution.lean | `334cad85d7649bc206815005a1b6594fdc9cef689d95e90cc8b9304f95248eb6` |
| ../Reproduction.md | `956f9f31aae57c9aca09333febdabdf9f06aa0764bd1d53000a3eda804bf34c1` |
| ../BoundReproduction.md | `fbfbcc930bfd18177ec191b4019640ccd781474806cd7ae4879c1e7b8154d197` |
| ../SourcesReview.md | `a8802a7ff39402a7a54c8a625e59658c5e9f5544298ef7e2f4c5bc1cdef71bd7` |
| ../Data/Review.md | `01aa7ca0372b17b91afaa60dcf856ce886513df24c6e88c49aba35c46801a9fb` |

## Statement and proof correspondence

I compared the statements in both reference files with the printed hypotheses and conclusions, the shared definitions, the formal source and the independent proof reports. All target names below belong to Green007.Gaps.Forcing.

- **Page 1.** The problem, seeds, strictly increasing least-successor rule, positive indices and exclusion of equal summands match the Study 01 construction. A probe is a positive term strictly below the gap. Good requires both absences in the same orientation. The abstract and Theorem 1 combine F8 twoRows and F9 fourRows with F2 mixedHoles and F3 mixedInjective. Each of the distinct good offsets supplies a witness. Equality of ordered outputs for two such witnesses forces equality of offsets by F3. This is the displayed joint reading of those declarations, with no additional stand-alone cardinality declaration. The thresholds are strict on the gap and inclusive on the offsets. Neither an individual coordinate nor an unordered output is claimed to recover the input. Equal coordinates are allowed by the definition.
- **Page 2.** F1 forcedAlternative uses the Study 02 strict gap inequality, the empty open gap and the membership implication for a unique distinct pair. The original pair is legal. The alternative has its members in the required strict interval. In the recovery paragraph, the interior-sum calculation and open-gap separation justify the broader injectivity argument in F3. The two coordinate absences are explicit hypotheses of F2 and come from Good. No claim says that all orientations give absent coordinates. The definition of Free is relative to the graph on member vertices. Covered allows overlap and only one fixed small shift in the nonfree branch. F4 translateFree uses two legal, distinct pairs since the shift is strictly above h. F5 coverGap has the required 1≤h<g. The larger parent of z is at most p, so its smaller parent is at least g. This justifies the large shift in the blue branch. Both exceptional singleton equations and the choice of a shift for the whole graph agree with the source.
- **Page 3.** The two possible failures of each orientation give either two special values at one endpoint or one at both. F5 retains the midpoint exceptions. The left double case requires the half and the larger left parent. The right double case requires the smaller right parent and the half. The common-special cases give b or c with the requisite shift membership. The 34 printed values agree exactly with prefixList and the bit certificate in F0 prefix over values 0 through 154 inclusive. Its kernel-tested recurrence and strong-induction bridge agree with Prefix.lean. Both triangles and both translated edge rows in F6 twoProbes match Two.lean. The four-clique and the two odd cycles in F7 fourProbes match Probes.lean, including the closing edges. Overlap between the free sets cannot avoid the odd-cycle argument because adjacent vertices cannot share either set.
- **Page 4.** I matched the eight named edges and the four disjoint groups ABCD, EFGB, FHGC and HGBD to the short-shift branch of F7. Each tested endpoint plus its shift is at most 154. F5 with F6 or F7 gives F8 and F9 at the stated strict thresholds. The distinction between witnesses for arbitrary P and member probes for Good is explicit. F10 restrictCover retains both auxiliary sets, using F4 if the shift exceeds the smaller cutoff. F11 twoThreshold and F12 fourThreshold quantify over every covered predicate. The 56 and 76 counterexamples, shared red set, shift 2, both predicates and both blue sets agree with the checked input. These establish exact cutoffs only for that abstract guarantee.
- **Page 5.** The four named predicate values and the two complete auxiliary lists in F13 fourOnly agree with Bounds/Solution.lean. This is a coverage assertion through cutoff 128. It does not assert realization as a genuine Ulam gap, exactly four good probes in a gap or four witnesses below every smaller cutoff. The joint conclusion keeps the unresolved multiplicity of single coordinates, gap frequency, density and Fourier behavior separate from the checked statements.

I also ran a transcription check in Python with assertions enabled. I read the displayed prefix and compared all its values with ForceDefs, the bit constant and a fresh unordered distinct-sum enumeration through 154. I checked the triangle and clique differences, both closed cycles, the edge labels and all allowed shifts for the two and four edge tests. I checked the 56, 76 and 128 lists for coverage, the shift-2 inclusions and the required difference exclusions. All checks agreed. This administrative comparison supplies no proof dependency or additional research claim. The actual finite certificates are the reviewed Lean sources.

## Verification, citations and limits

I checked report hashes and source manifest hashes against [the F0–F9 review](../Reproduction.md) and [the F10–F13 review](../BoundReproduction.md). I recomputed all 19 inputs in each of run-jeurv77l and run-0e15k81g and all 20 in each of run-z_syrydx and run-lvx4mkxr against their manifests and live inputs. Both Challenges match their approved references. The copied Structure module matches the first group's Solution. I checked the four sandboxed acceptances, the pinned Lean commit, both builds and exports, resolution, statement comparison, axiom checks and the six successful kernel reports per run. Each new declaration uses exactly propext, Classical.choice and Quot.sound. The implementation uses the built-in checks and previously reviewed local modules. No survey data enter the proofs. This audit used the original and independent rerun reports. I did not perform a third Lean run.

The [source review](../SourcesReview.md) covers the original external locators. I checked the seven entries against that record, the earlier studies, the origin note and the [data correction](../Data/Review.md). Green7 identifies the two questions. K26 supplies the rule and one-point difference comparison. CS uses the journal version, Theorem 3 and §3, with pp. 945–946 referring to the proof. Study and Gaps identify the checked table rule and earlier gap argument. Origin credits the two-endpoint construction. Its §6 first-witness label discrepancy and correction are accurately identified as exploratory. Lean is consistent with the installed version. The manuscript makes no priority claim. My review checks alignment with the independent original-source review, without repeating its external literature search.

## Rebuild and layout

I copied only Paper.typ, References.bib, layout.typ, build.py and requirements.txt into an empty working directory and ran

~~~powershell
rtk proxy uv run --offline --python 3.12 --with typst==0.15.2 python build.py
rtk proxy pdfinfo Paper.pdf
rtk proxy pdftoppm -scale-to 1240 -png Paper.pdf rendered
~~~

The rebuild emitted no warning and matched the submitted PDF byte for byte, 144618 bytes on five A4 pages. The Typst Python package is 0.15.2 and PDF creator metadata identifies its compiler as Typst 0.15.1. I viewed all five rendered pages. Display equations, the special-value halves, translated sets, edge labels, tables, bibliography and page numbers are legible, with no clipping, missing glyphs or overlapping text observed. I checked the seven keys, all citation destinations and the bibliography backlinks using pypdf 6.14.2. The four external PDF targets match the URLs or DOI in the bibliography. The printed commands agree with the verification procedure. Inclusion of all named files in the release remains a separate packaging check.

**Signed internally by gap_reference, AI manuscript reviewer.** No outstanding mandatory manuscript change for the hashes above. Recheck any changed artifact or claim.
