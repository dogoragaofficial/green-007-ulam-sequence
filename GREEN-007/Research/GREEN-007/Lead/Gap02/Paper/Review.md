# Study 02 | Independent manuscript decision

**Accepted for the five registered declarations and their stated scope.** Internal AI reviewer gap_reference, 17 December 2026, 12:07–12:10 CET. I reviewed the exact statements, reproduced the proofs independently and then checked the manuscript written by the authors. I did not edit the manuscript or write a solution. No human review, novelty assessment, proof of either infinite hypothesis, or certification of the exploratory data is implied. Final archive inspection and release remain separate.

## Final files checked

| File relative to this review | SHA-256 |
| --- | --- |
| Paper.typ | `72aeb1a5b9297ec12ff742f2c526fa986aa4629fbedddb644856322e50c6dc0d` |
| Paper.pdf | `c0c89dd1e297905d73bd9ebe5b5ad5e13540c3fac74d0d3c637bffea2b1c032b` |
| References.bib | `647c72477f5517a2e0a370191124c600f51efeafb5e2f2c4407542ba63b1c4a1` |
| layout.typ | `f9b82f2a8379009a682e413fa709c93859b61d3d846819177807fd37de94ecca` |
| build.py | `5d424a003a9361abe15106d8a52e976a6a055ba820752e0486a711b9882871c4` |
| requirements.txt | `d10a773c029128fa7da5ca6ed6c33f1017be21d0470e1089d153224ae06213c4` |
| ../Reference/Approval.md | `363e77e32749b9ef8e6f11986f12d888570287a1eceb29efda075efb1f79b8e9` |
| ../Reproduction.md | `b96458ca3988707dff0b6699a63703bcffb03b9dc5744db4f75528f0efd43689` |
| ../SourcesReview.md | `c042ab4db13344649432f7899701e1eaaf0363927a8c35dc9620ffc594371929` |
| ../Proof/Solution.lean | `3daf101ae1f6a2f224535fd0ece9bc738091c0c6ac91ebedd80ca530be35e11c` |
| ../Proof/GapDefs.lean | `e527ff1d89b9be44513b2aae7e056d8c94b774c6738291e88f2e6d981e1aa624` |
| ../Proof/claims.json | `903800d28d551f88b1a103d1407c15bc7e2ccf42a667b4cdab26159e749a8f87` |

## Revision check

At 12:08 CET I requested that §2 expressly restrict the discussion of disjoint consecutive blocks to X=2^j. The half-open intervals for arbitrary X could overlap. I also suggested clarifying in the abstract that the budget measures excess lengths. The authors adopted both changes. Comparing the complete Typst files showed only those two lines changed from Draft02 (source `38e927f2b5e138de9750676534e7375de1a87dd10d68988deb98a490b2aa6832`, PDF `3be626069fd21db880902b16ae130cc3d0a764506f325918810e614498d424c2`). The earlier wording was a prose ambiguity. The submitted statements and proofs already had the required restrictions. No change to them was needed. No unresolved manuscript objection.

## Coverage by page

- **Page 1.** The abstract describes the implications in parts 3–5. It explicitly leaves satisfaction of the hypotheses unresolved. The project brief and Green7 motivate the distinction between an eventual reciprocal lower bound and convergence. The stated seeds, advance and ordered distinct indices agree with Greedy. The count is inclusive. Study 01 page 3 supplies E1, R1, C1 and C3. The displayed index equivalence has the necessary positive-index restriction. The reference to absence of a finite table concerns empirical input. The recursive membership definition of A remains in use.
- **Page 2.** Slots, prefix length, half-open block and threshold strictness agree with gap, events and charge. Zero slots and a predecessor below the cutoff are handled. Part 1 matches gapHalf including the use of distinct parents. Part 2 matches layer for arbitrary natural sequences with truncated subtraction and includes equality at t in the noncontributing case. Direct fixes k,J before j,r,n and permits a fresh integer w only after these indices are fixed. The printed formula matches the formal definition. No real square-root equivalence is asserted. Part 3 states precisely budgetOfDirect at the same J and threshold 2^k. For j≤k the terminal charge vanishes by part 1.
- **Page 3.** I checked both inequalities of the invariant, its start and update, both cross-product cases, the final charge at t=X and the factor 3/8. They agree with the internal step and tail arguments of budgetOfDirect. Part 4 allows general natural T. Its two inductions, seed, crossing into a block, inclusion of the last excess, and budget step match globalBound in lowerOfBudget. The dyadic cover used on the next term has the same strict and weak bounds as cover. The substitution uses C3 with the correct next index. The displayed constants 19, 10, 4 and the cutoff agree with the checked derivation and chosen existential witnesses. These witnesses are internal to the checked proof. Part 5 is lowerOfDirect by composition.
- **Page 4.** All five names, scopes and namespace match. The version, standard foundations and six checker names match the two accepted sandboxed reports in [the reproduction record](../Reproduction.md). The reference specification is isolated. The conclusion correctly identifies the missing uniform estimate, the scope of the summand bound, the exploratory status of the computations and the separate convergence and Fourier questions. No finite data are used as evidence for the infinite hypotheses within a proof.

## Sources and layout

I checked [the source review](../SourcesReview.md), the local literature register, Study 01 page 3, Weighted01 W2–W3, both proof runs and the bibliography. The independent source reviewer read the original external locators. I verified that the citation uses, keys and locators in the final manuscript are unchanged from the version reviewed there. The introductory comparisons to Clément and Steinerberger, Kravitz and Shostka concern respectively a minimum ratio, a growth estimate and a conditional bounded-summand conclusion. No external comparison serves as a proof dependency. Green7 identifies the problem, K26 also supplies the explicit rule, Study provides the count correspondence, W motivates the integer test and Lean identifies the software. All seven keys occur in both source and bibliography. The five distinct PDF URI targets match their BibTeX URLs exactly. The printed bibliography omits BibTeX notes under its style, but the article gives the relevant locators inline.

I separately copied the five editable/build inputs into fresh directories for Draft02 and for the revised manuscript. Each rebuild matched its PDF byte for byte with no emitted warning. The final document contains 114649 bytes and four A4 pages. The Python package is typst 0.15.2 and the embedded PDF creator identifies its compiler as Typst 0.15.1. Commands in each copy were

```powershell
rtk proxy uv run --offline --python 3.12 --with typst==0.15.2 python build.py
rtk proxy pdfinfo Paper.pdf
rtk proxy pdftoppm -scale-to 1190 -png Paper.pdf rendered
```

I inspected each rendered page, including both revised pages and the identical page 3 and 4 renderings. Headings, indicators, powers, inequalities, table, links, citations, margins and page counters were legible. No clipping, missing glyph, unresolved citation or collision was observed. I used pypdf 6.14.2 to read every page and annotation. My first internal-link check incorrectly expected only forward links. Inspection showed that the bibliography also links back to the first citation. I verified those destinations as well, including the Lean citation on page 4. These checks cover PDF link targets. Live web access and correction searches are documented in the source review.

Any change to the checked mathematical content, bibliography or rendering requires a fresh check of the affected scope.
