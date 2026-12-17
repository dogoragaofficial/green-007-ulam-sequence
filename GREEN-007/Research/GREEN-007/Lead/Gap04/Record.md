# Study 04 | What long Ulam gaps force

17 December 2026, Europe/Stockholm (UTC+1). Mathematics Team Lead, AI. This log is a retrospective consolidation of the dated project notes, files, assignments and run records of this session. Time windows below are approximate. The independent approval times are those recorded by the reviewer. [Original assignment, source quotation, scope and history through Study 03](Brief.md). Continued brief at the end. [Standing standard](../../../STANDARD.md).

## Research choices and chronology

- 13:05–13:08. Continued the classical U(1,2) investigation on the user's instruction. Read the Study 03 paper, proof, limits, gap budget and previous correction. The sum of a successful ordered pair determines the gap, but either individual coordinate could repeat. Counting all possible pairs leaves quadratic capacity. Split work between cross-gap packing (Proof Architect), selected integer reuse (Computational Experimenter) and a proof about many probes in a single gap. No external action requested. Read Green7 p. 5 and K26 in the original problem and gap context. See both independent source audits below.
- 13:07–13:12. For a general shift x, simultaneous membership of x+v and x+w can conflict with uniqueness if x itself is a member. For nonmembers x this comparison loses a legal representation. Coincident or exchanged summands also require checks. We did not infer a reuse bound. The graph collaborator found a useful extra restriction on the two shifts from the actual endpoints. Both active shifts lead back to the same p. A seven-edge closed walk replaces a search for arbitrarily late triangles. A separate argument with the starts of gaps handles a fixed small shift. Finite case distinctions replace a limiting argument. See [derivation and discarded approaches](Graph/Graph-2026-12-17.md). An unbounded gap hypothesis is permitted in S4 only. The bounded branch in S5 needs no witness in any nonexistent gap.
- 13:11–13:15. Registered [S1–S8](Proof/claims.json) and ShiftDefs, using the earlier proof modules without changing the mathematical definitions. The independent AI reviewer worked from the question and inventory separately from proof development. [Approval for statement comparison](Reference/Approval.md) at 13:13. The short description of S1 is governed by the displayed formal proposition. Read it as up to two linked shifts, plus at most one exception. Zero is disabled. Hits alone require linkage. A midpoint can be linked but cannot give a legal repeated-summand pair. The first shift need not be large. The proof uses a specific first shift and a conditional second one. The exception uses natural division and subtraction only after checking the doubled equality in the relevant branch.
- The Lead prepared S1 from the parent cases of Study 03, and S4–S8 from the new graph argument. The graph author wrote S2–S3 with [local tests](Graph/Author-2026-12-17.md). Two disjoint windows avoid the single exception in S6. An escape by itself need not be good. S7 includes the zero case and the threshold precedes the gap. S8 chooses summands after the gap. Equal coordinates within a pair are allowed.
- 13:15 onward. The first proof group and a separate reconstruction from its exact checked sources passed. See [independent proof assessment](Reproduction.md). It does not infer a quantitative threshold, the existence of long gaps or the density result from the finite demand.
- 13:17–13:21. Registered [S9–S14](Density/claims.json) and MassDefs to replace the changing probes by probes common to a family of gaps. The original Study 02 excess bound supplies the connection to lower density. A count of gaps alone loses their sizes. The family must retain large excess after any fixed subtraction, in arbitrarily late blocks indexed by the right endpoint. Independent [statement approval](DensityReference/Approval.md) at 13:19. The graph author contributed [S9–S10](Graph/Splitting-2026-12-17.md) and the Lead S11–S14. The coefficient is inside the quantifier over prefix lengths. Subfamilies may have smaller guarantees. The split allows overlap. S11 uses 8 as a witness, not a purported best constant. [Second proof assessment and reproduction](DensityReproduction.md).
- 13:21 onward. Prepared six pages in Typst and inspected all pages rendered with Poppler. [First typeset draft](Paper/Draft01/Paper.typ) kept with its original PDF. Revised subscripting of E to keep arguments on the baseline, made the existential prefix quantifier explicit, specified the precise set S, supplied the membership explanation and allowed both escaping vertices to be good. Rebuilt and inspected the six revised pages, including the seven differences and all printed references. No proof file or scope changed. [Independent manuscript assessment](Paper/Review.md) and the detached release receipt record the final disposition.
- 13:28–13:29. The independent manuscript reviewer asked for precision on the Funayama comparison in §6.1. Preserved the complete preceding version as Paper/Draft02, then made explicit that q and s belong to U, q ≥ 2H+1 and 1 ≤ s ≤ H. The paper attributes this local restriction and does not rely on an upper density estimate. The statement of the source is documented under Fupper in SourcesReview.md. Rebuilt with no warnings. Pages 1–5 have identical PNG hashes at a 980-pixel long edge to the reviewed draft. Page 6 was separately rendered and inspected. Requested fresh review of the exact revised version.
- In parallel the two exploratory investigations returned separate approaches to reuse. See [mathematical proposals and stress tests](../../Architect/Reuse01/Reuse.md) and [selection experiments](../../Experiments/Reuse01/Findings.md). The first asks for bounds on possible choices. The second looks at particular choices in finite data. A number may be available many times yet seldom be selected. Neither investigation supplies a theorem or an input to S1–S14. Read their own protocols, sources and dated records for sampling, code and limits. Both coordinate assignments are separate. No claim is made for a common assignment.
- Lead audit. Ran check.py on the live inputs, then the packaging procedure on a clean stage and an extraction. See review.log for the report reader and the detached receipt for the outcome of release testing. Earlier decisions remain version-specific. No archived draft, checklist or historical assessment overrides a later signed decision.

## Exact map of the text

All new names below have prefix Green007.Gaps.Forcing. The two inventories and approved Challenge files give the complete types. Definitions are in Green007, GapDefs, ForceDefs, ShiftDefs and MassDefs. Prior modules are supplied as source and rebuilt by Lean. The abstract, p. 1 statements and p. 6 conclusion summarize the same entries. The graph on p. 3 is an original typeset rendering of the S3 proof.

| ID | Name | Checked file | Paper | Main dependency or guard |
|---|---|---|---|---|
| S1 | coverTwo | Proof/Cover.lean | p. 2 | gapHalf, valueRule, correspondence, forcedAlternative, positive h below gap |
| S2 | hitIndependent | Proof/LocalGraph.lean | p. 3 | translateFree, zero disabled |
| S3 | oddObstruction | Proof/LocalGraph.lean | p. 3 | one common member p, both shifts above k, odd walk, no simplicity assumption |
| S4 | fixedEscape | Proof/Escape.lean | p. 3 | unbounded gaps, fixed first shift, S2, uniqueness |
| S5 | uniformEscape | Proof/Escape.lean | p. 4 | bounded branch, S2–S4, finite split cases |
| S6 | goodTail | Proof/Solution.lean | pp. 1, 4 | S1, S5 twice |
| S7 | manyGood | Proof/Solution.lean | pp. 1, 4 | S6, induction, increasing offsets |
| S8 | manyPairs | Proof/Solution.lean | pp. 1, 2, 4 | S7, mixedHoles and arithmetic, distinct sums |
| S9 | massSplit | Density/Splitting.lean | p. 5 | Nat subtraction, finite sum, late-length cover |
| S10 | heavySplit | Density/Splitting.lean | p. 5 | S9 with both competing coefficients doubled |
| S11 | heavyOfFailure | Density/Solution.lean | p. 5 | failure of L, lowerOfBudget, all slots |
| S12 | heavyProbe | Density/Solution.lean | p. 5 | S6, S10, finite selection from a heavy family |
| S13 | persistentProbes | Density/Solution.lean | pp. 1, 5–6 | S11–S12, choice and recursion |
| S14 | lowerOfNoPersistence | Density/Solution.lean | pp. 1, 5–6 | S13, exclusion premise still missing |

The seeds, greedy existence and value equivalence on p. 1 use Study 01. The positive lower density predicate is the eventual reciprocal test from Green007. Page 2's gap estimate is Study 02 gapHalf. The alternative, mixed sum and recovery statements refer to Study 03 forcedAlternative, mixedHoles and mixedInjective. Those are independent of any asymptotic prediction. Page 6's distinction from a fixed graph is methodological. No mathematical claim is based on the literature search or an exploratory calculation.

## Sources and access

Use [References.bib](Paper/References.bib) with [source and scope audit](SourcesReview.md), [weighted selection audit](DensitySources.md), the prior project source ledger and earlier studies. Consulted 17 December 2026. Both independent audits contain the search process, selection criteria, nearby work, date, limits and file identifiers. UM7 supplies the user link in Brief.md, and Green7 is the original question.

| Key | Locator | Use in the paper |
|---|---|---|
| Green7 | Problem 7, p. 5 | p. 1 motivation, no claim of resolving either part |
| K26 | p. 1 | p. 1 distinct-summand definition. Sections 3.1–3.3 are comparison material in the search record |
| Study | pp. 2–3, archived Study 01 | p. 1 existence and value rule |
| Pairs | Theorem 1 and F1–F4, pp. 1–4 | pp. 1–3, 6 comparison, alternative, recovery and translation |
| Gaps | pp. 2–3, parts 1, 3–4 | pp. 2, 5 strict gap bound and sufficient budget. Part 4 is used in S11 |
| CS | §3, pp. 945–946 | p. 2 skipped-sum method, proved separately in Lean |
| Ross16 | §7.1.3, printed p. 91 | p. 6 translate sets as antecedent |
| Fupper | §2, Lemma A, pp. 6–7 | p. 6 nearby shift restriction, no reliance on a density bound |
| Lean | official 4.37.0 release and bundled comparator | p. 6 formal evidence, actual versions under Runs |

Only links, bibliographic metadata, short source identifications and original exposition are needed. No third-party articles, software installations or copied figures are distributed as part of this study. The diagram is typeset in Paper.typ. The PDF builder uses Typst 0.15.2 through its Python package (https://pypi.org/project/typst/0.15.2/). Builds and evidence checks are detailed in the root index. No claim of priority follows from these bounded searches.

## Development tests and changes

Approximate reconstruction of local edit checks on 17 December, separate from the archived formal runner commands. Use the Windows toolchain in the shared kit, working from Proof or Density in a disposable copy. The base modules were built with lake build ShiftDefs Structure (base.log), lake build Cover LocalGraph (modules.log), lake build MassDefs ProbesTail (massbase.log) and lake build Splitting (split.log). Development checks used lake env lean -DwarningAsError=true on the matching module, optionally with -o .lake/build/lib/lean/MODULE.olean for dependent checks. Numbered .lean.txt files preserve the corresponding source as it stood for the same-stem .log files. Empty local output means no diagnostic, not independent proof evidence.

- cover01 used a deprecated conditional rewrite. cover02 uses simplification. esc01 tested the fixed case, esc02 adds uniformity. sol01 needed a reduction before splitting the extension function. sol02 is the final first group. See Graph for the other author's independent local tests.
- density01 tested the all-slot implication. density02 included an unintended induction hypothesis parameter. density03 removed it but arithmetic automation did not infer the base nonnegativity. density04 invokes natural nonnegativity directly. The first Splitting draft also used a deprecated rewrite, corrected in MassDraft02. Error recovery in failed drafts has no role in either build.
- The full formal checks use verify.py as specified in STANDARD.md. The two Reproduction files record exact snapshots, approval dependencies, checker results, commands, compilation constraints and axiom checks. All fourteen target declarations report precisely propext, Classical.choice and Quot.sound. The comparator references contain specification admissions only. Their use as a proof dependency is forbidden. Local diagnostic files are outside both proof projects.
- Do not interpret absence of a persistent sequence as proved. A possible next test is to fix a finite list of probes and seek an upper bound on the joint excess of the slots supporting all of them. One needs an obstruction to every candidate infinite list, with some finite prefix failing the heavy condition. Decay of a permitted fraction with prefix length alone does not establish that obstruction. Nor does a finite sample decide the tail.
