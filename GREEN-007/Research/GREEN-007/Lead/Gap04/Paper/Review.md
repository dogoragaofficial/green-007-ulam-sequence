# Study 04 · Independent internal manuscript review

**Decision.** I approve the six-page manuscript *What long Ulam gaps force* for the scope of S1–S14 at the final file hashes below. This is an internal AI assessment. I did not write the Study 04 proofs, statements or paper. I previously checked parts of Studies 02 and 03. The final package, integrity receipt and release decision require separate checks by the Lead. There is no documented human peer review.

## Mathematical checks by page

All new names below share the namespace `Green007.Gaps.Forcing`. I checked the editable manuscript and its rendered pages against both approved statements, the definitions, the proof sources and the two inventories.

1. **Question, abstract and theorems.** The index rule uses 1 and 2, strict advancement and distinct earlier indices. Study 01 supports existence, the member predicate and the count through N inclusive. The omitted zeroth entry is irrelevant. The positive integer witnesses q and N₀ for L have to work for every N ≥ N₀. Failure of L means that no such eventual bound holds. An unresolved limit alone cannot supply this premise. Theorem 1 fixes n and k before the common threshold and then allows different offsets on each qualifying gap. Theorem 2 under failure of L fixes one infinite sequence before the length of the finite prefix. It makes no claim of a common gap for the entire sequence.
2. **Slots, skipped candidates and S1.** Slots start at m = 0 with p = u(m+2), z = u(m+3). The first seed gap has length one and cannot qualify. Study 02 gives 2g < z. The range 0 < v < g makes v and p distinct. Study 03 F1–F3 justify the second unordered pair, both orientations, sum recovery and recovery of the ordered input in a fixed sequence. The individual missing coordinates are positive and can be equal. Only their sum must lie inside the gap. In `coverTwo` a single choice of a, b and e works for all positive member probes through h. The words “at most two” respect the earlier statement objection. A hit includes the link, the zero second shift is disabled, and e need not be a probe. The proof correctly handles the parental pairs, possible midpoints and a common special term. The second parent D ≤ p gives C ≥ g. The active shift p−C is at least C. When inactive, the exceptional equation 2(p+v) = 2C+z permits at most one v.
3. **Graph, diagram and S2–S4.** On (k,h] only the vertices must exceed k. The difference must be a member. Overlap of the two independent classes is allowed. In `hitIndependent`, zero has no hits, and for r > h the two representations are legal and different as in Study 03 F4. In `oddObstruction`, both hits use the same p ∈ U. The depicted walk v, a+v, a, p, b, b+w, w, v has differences a, v, p−a, p−b, w, b, w−v, in that order. Every vertex exceeds k and is at most p+w. Choosing one containing class per vertex forces alternation on every edge even if vertices repeat. No simple-cycle assumption is needed. In `fixedEscape` unbounded gaps are an explicit hypothesis. The first shift a precedes h > k,a. The failed-translate set contains every relevant left endpoint, including when a = 0. If that set contains no edge, a second hit forces v < b < p. Edges (b,p) and (v,b+v) then force a > 0 and two distinct pairs for a+b+v, exactly as stated.
4. **Uniformity and S5–S8.** In `uniformEscape` bounded gaps allow a vacuous threshold. In the unbounded branch a common larger bound preserves each of finitely many fixed-shift escapes. For larger shifts either an unsplittable finite graph contradicts coverage by S2 or an edge from a long gap contradicts splittability at p+w by S3. The latter edge uses the larger parent and the right endpoint, with the smaller parent at least the preceding gap. In `goodTail` disjoint ranges (k,j] and (j,h] use the same shifts and exceptional value at h. At least one escape survives the exception. In `manyGood` the base n = 0 still permits h > k. The next interval supplies a strictly larger offset. In `manyPairs` witnesses are chosen after the slot, in a good orientation. Sums z−v decrease strictly, giving distinct ordered pairs without claiming that either coordinate separately is injective.
5. **Excess and S9–S14.** The mass uses m < N, right endpoints in [X,2X) and positive-part truncation, including crossing gaps. `massSplit` and `heavySplit` apply even to arbitrary natural sequences with truncated subtraction. The manuscript uses them on the greedy sequence. The two sides may overlap. The left cutoff is L₀+T+V. Taking 2d on both sides and J₁+J₂ gives a contradiction to the strict inequality on the same block and prefix. In `heavyOfFailure`, d = 8 works on the full family by the Study 02 budget with right side 3·2ʲ. In `heavyProbe` the finite range comes from S6. Taking the same union twice, splitting off singletons and excluding empty mass yields one fixed v > k while preserving heaviness on the intersection. In `persistentProbes` recursive choices give a strictly increasing member sequence. The family for length zero is all slots. For length ℓ the family requires every probe in that prefix on each slot. The order is ∀ℓ ∃d>0 ∀T,J ∃j≥J ∃N, d·E > 2ʲ. This compares excess with block width. There is no uniform d across lengths, frequency estimate by number of gaps or claim about every late block. `lowerOfNoPersistence` is the contrapositive, and the exclusion remains open.
6. **Interpretation and conclusion.** The prefix fixes the probes while witnesses may vary with the gap. The paper claims neither unbounded gaps nor an effective growth rate for the cutoff. It does not settle reuse of a single coordinate, L, positive limiting density, Fourier behavior or priority. The two reproduction commands match the project paths relative to the verification root.

## Sources and revision

I checked Green's saved original, p. 5 Problem 7, and the relevant pages of the three internal PDFs. Study 01 pp. 2–3, Study 02 pp. 2–3 parts 1, 3 and 4, and Study 03 Theorem 1 and F1–F4 support the uses above. I reconciled the other references with the original-source readings in `SourcesReview.md`, `DensitySources.md` and earlier project records. In particular K26 p. 1 provides the explicit strict rule. CS §3 pp. 945–946 credits the skipped-sum argument. Ross §7.1.3 printed p. 91 concerns the translated membership set. Fupper §2 Lemma A pp. 6–7 concerns short member offsets below the midpoint. The release tag matches Lean 4.37.0. No external quantitative result or numerical certificate enters the proof. I relied on the cited source audits for the external readings beyond Green and did not repeat the internet search, check for later corrections or certify priority.

**Objection and retest, 17 December 2026.** The copy now in `Paper/Draft02` (PDF `aeddb271d93b74f695b342e283de3c61d298fa9e226140273d239e101ed12ecd`, text `5e5ce5de784c8b616361bfb75dfabe2c9eb9109fc3fb226b234d82d1100d22cf`) left “short offsets” ambiguous in §6.1. I requested that the condition on membership of the offset and its permitted range be explicit. The Lead revised only that sentence. It now requires q ∈ U, q ≥ 2H+1, s ∈ U ∩ [1,H] and q−s ∈ U, matching the source review. The previous five inputs and PDF matched the preserved Draft02 files. The bibliography and build inputs other than `Paper.typ` are unchanged. Page images 1–5 matched byte for byte between both builds. I read page 6 again and checked the citation and links after reflow. Objection resolved. No mathematical statement or Lean input changed.

## Proof evidence

The formal reviewer approved the structural reference at 13:13 CET and the density reference at 13:19 CET on 17 December 2026. I compared the actual references, registered names, common definitions, source inventories, runner version and four raw reports against `Reproduction.md` and `DensityReproduction.md`. These checks audit the recorded clean Lean runs. I did not perform a third Lean run.

| Scope | Initial and independent run | Matching files per snapshot | Axiom listings in each solution log |
| --- | --- | ---: | ---: |
| S1–S8 | `run-he7ii16a`, `run-qexmls6r` | 24 | 38 |
| S9–S14 | `run-ng3nbc7c`, `run-6q65mvka` | 27 | 44 |

For each run I checked the SHA-256 values of the report and source manifest, then every manifest entry against both the frozen copy and live project. I checked the theorem list, configuration, sandbox flag, build and export outcomes, dependency resolution, statement comparison, axiom check and all six kernel outcomes. Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron each reported success in all four runs. Solution builds were warning-free. The fourteen new declarations each list exactly `propext`, `Classical.choice` and `Quot.sound`. The admitted comparators are isolated specifications. The density copy `ProbesTail.lean` matches the structural solution and `Proof/Structure.lean` matches the earlier Study 03 solution.

## Independent rendering

I copied only the five manuscript inputs into a fresh scratch directory for each build. The pinned Python package is typst 0.15.2, and the PDF creator metadata reports Typst 0.15.1. The builder ignores system fonts and fails on warnings. The final build produced an identical PDF of 156,008 bytes without warnings.

```text
uv run --offline --python 3.12 --with typst==0.15.2 python build.py
pdfinfo Paper.pdf
pdftoppm -scale-to 1240 -png Paper.pdf rendered
```

I inspected all six A4 pages visually, including the graph, equation signs, displays, headings, footers, in-text citations and bibliography. No clipped material, missing glyph, unresolved citation or overlapping text was apparent. I used pypdf 6.14.2 to check the annotation destinations. All nine bibliography keys are cited. Internal citation links point to the reference page and return links to the text. The six distinct external targets match the URLs and DOI links in the bibliography. The link check concerns the encoded destinations, not future availability. There are no separate figure assets or numerical experiments required for this manuscript.

## SHA-256 of reviewed files

Paths relative to `GREEN-007/Lead/Gap04`.

```text
12570cc0984853e8f1c95bd14be3ffb3838cb69b7f2d4c0f35cdf297175c0511  Paper/Paper.pdf
b60ee1f94788a00c0d1e007720b73b2a6b56a3e7d282a42acb5ef631f50ba6f1  Paper/Paper.typ
e461d3fa04808762297854b79230931d3cdaae01ec5ed26a8b20c2568bc0739a  Paper/References.bib
f9b82f2a8379009a682e413fa709c93859b61d3d846819177807fd37de94ecca  Paper/layout.typ
5d424a003a9361abe15106d8a52e976a6a055ba820752e0486a711b9882871c4  Paper/build.py
d10a773c029128fa7da5ca6ed6c33f1017be21d0470e1089d153224ae06213c4  Paper/requirements.txt
2cfc720fb69eeca867ce7ea55948bf2c0c923bb156bfffa3d5b3c7fad4cb28ec  Reference/Approval.md
fd721bb9993ba18c7b27f92b369a990e169d88501fe11b87e92f96c17120b3b5  DensityReference/Approval.md
ed3d136e8d6e69a1f32832ab07e03712f60b554b7f5c28d1e67a04c5e820b0fc  Proof/Challenge.lean
3747c0e2fc2b8e2d77eba469b087245ccd8b7394be62e0877b7b4ef91d979d0c  Density/Challenge.lean
c097b7a23ca1999130a9765d5a2faaad6f01cd872ed9b0145163c9c7aa3523ff  Proof/claims.json
9b3e82507055f7ba81d1b614c618fd87a376d6d12d3221613b83905909183e28  Density/claims.json
e9b70f1e5974b449af9bf9e6a7ac56b2c7af5263c2790836ca53e13fcc6073e8  Proof/ShiftDefs.lean
04143a9415fe0df7f878d22b6f6b7184e5b11a66be314b9d6f531781d8fa0d78  Density/MassDefs.lean
e19563dfa5bdbd75afb8407531e1671693c55e420248463c98215031f759ea12  Proof/Solution.lean
179cda5ec5a4b6f638646d41534e569e3c7d66eda291e2fa935a510188d33516  Density/Solution.lean
16e1f7c335adc3b4b3aa6829ad76df52327859f3273960b5d1adf28957e4e98f  Reproduction.md
0bf2e1da7d663acce3c501de17352de59ca8f2cc442a725d6eeffd5b583063ae  DensityReproduction.md
92497774e7b91eefaa8d1dffa8e45f54fe1b92f3853bccae6480059b50c00849  SourcesReview.md
6f084fea69c88fb08e3a635a36b05b4cdd6954f4327cf64cc2594b56e2e4dea6  DensitySources.md
```

Signed electronically by **gap_reference**, independent AI manuscript reviewer, 17 December 2026, 13:29 CET (Europe/Stockholm). This decision applies only to the recorded revision.
