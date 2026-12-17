# Counting the classical Ulam sequence | Study 01 | Independent manuscript review

**Pass for the exact four-page manuscript and 15 claims identified below.** Internal AI review, 17 December 2026, Europe/Stockholm. I did not write the manuscript, specifications, Lean proofs or earlier comparison reports. I read the revised text and the proof sources directly. I independently checked both sets of saved Lean evidence and rebuilt the PDF in a temporary directory. The clean proof reruns themselves were performed by the separate reviewers identified in the reproduction records. I make no claim of an additional proof run, historical priority, a density or Fourier result, human review, archive approval or a release decision. The Lead must complete the wider evidence and release checks under `STANDARD.md`.

Paths in this review start at `GREEN-007/` unless stated otherwise. The review concerns the live files in `Correspondence01/Paper01/`, after Draft04. Hashes are SHA-256 over exact bytes.

| Reviewed item | SHA-256 |
|---|---|
| Paper.typ | `4fb88b38f48a75015fd0da815b28b522cd51534538b26eeb1f8231f5249dfb79` |
| Paper.pdf | `7e11f5848e271082731b0c86a321ad87390947bd47d3eb1d44ab47e6a506d60c` |
| References.bib | `289723705e0e8b9c70e834bce3526fa0bc0546eba3d03d755b0077bed62cf1fc` |
| layout.typ | `f9b82f2a8379009a682e413fa709c93859b61d3d846819177807fd37de94ecca` |
| build.py | `5d424a003a9361abe15106d8a52e976a6a055ba820752e0486a711b9882871c4` |
| requirements.txt | `d10a773c029128fa7da5ca6ed6c33f1017be21d0470e1089d153224ae06213c4` |

## Corrections and retest, 17 December

- I first read the version now saved as Draft02. Its p. 2 argument for C2 referred to any positive pair, then used the existence of indices. Positivity alone does not give membership. I requested both membership and strict order. The Lead's revision now quantifies over members satisfying 0 < a < b, specifies positive indices and makes the converse about prefix pairs representing the same x. I checked this against the local `toIndices`, `toValues` and `transfer` proofs and the rendered page. Resolved.
- The initial table is now explicitly one false bit (V1). The inverse shift in R2b uses truncated subtraction at every index, without asserting a new theorem quantifying over the unused entry. The lower-bound question explicitly concerns a tail. Rechecked lines 27, 47 and 71. These clarify exposition without changing the registered mathematics or proof inputs.
- The original K26 bibliography note cited Theorem 1.1, a growth estimate. The strict definition appears in the opening paragraph instead. I checked the corrected note against that paragraph. The in-text locator was already p. 1. The IEEE style omits this note in the display, so the PDF digest stayed identical to Draft04. I checked the changed bibliography separately. No manuscript objection remains.

## Coverage by page and declaration

All names below have prefix `Green007.Proofs.`. Each row identifies the line(s) in Paper.typ, the first line of the group's `Compare01/Challenge.lean` declaration, and the proof range in its `Compare01/Solution.lean`. The groups in order are Construction01, Correspondence01/Enumeration, Correspondence01/Indexing and Correspondence01/Counting. I compared the corresponding `claims.json`, `comparator.json` and inventory entries in `Correspondence01/Inventory.json`. The inventory's initial phase labels are historical. The evidence comes from the actual proof files and reports.

**Page 1, lines 5–20.** The title and abstract refer to agreement between a successor rule and a membership test (V1–V4, C1, C2), existence (E1 supported by E2), positive-index uniqueness (R1), and the exact inclusive count (C3–C5). “Algorithm” describes these mathematical rules. The paper does not verify a separate executable. The stated zero-based comparison is R2p, R2a and R2b. All variables of the rules are natural numbers. The shared definitions are `Increasing`, `IndexPair`, `UniqueIndexSum`, `Greedy`, `Enumerates`, `bitAt`, `repCount`, `table`, `ulam`, `countUpTo`, `A`, `ValuePair` and `UniqueValueSum`. They impose seeds 1 and 2, strict advancement, one ordered representative per unordered pair, and an open exclusion interval for each n ≥ 2. They impose no condition on u(0). Value zero is false. The diagonal lookup uses its own stage, the append uses the preceding stage with false default, and the count tests offsets plus one. No empirical fact or theorem on Ulam numbers is assumed.

| Claim and declaration | Paper | Target | Proof | Reconciliation |
|---|---|---|---|---|
| V1 `tableSize` | 2, 27 | 8 | 7–11 | Induction starts at a singleton false array. Each push adds one entry, giving N+1 including index zero. |
| V2 `prefixStable` | 2, 29 | 10 | 14–24 | For x ≤ N, induction from equality keeps the old lookup. V1 puts each push strictly above x. Both endpoints are included. |
| V3 `oneRepresentation` | 2, 31 | 12 | 27–62 | Any Boolean function and natural x are allowed. The range gives a < x, so the complement sums correctly. Each positive ordered member pair forces that same complement. The filtered range has no duplicates. Membership plus uniqueness gives length one, and a singleton forces both coordinates. Empty x=0 range, a=0, equal summands and reversals are handled even if s(0) is true. |
| V4 `valueRule` | 2, 33 | 14 | 65–94 | At zero both sides fail. V1 identifies the new bit. For a positive candidate, a and x−a are earlier indices. V2 substitutes both stable lookups. A zero candidate fails the guard. V3 and the two seed cases give the equivalence with the explicit x>2 restriction on the pair branch. |
| E2 `unbounded` | 2, 24, 36 | 9 | 7–41 | Assuming a bound, the seeds allow two successive finite maxima b and a below b, respectively. For c<d representing a+b in the table, d≤b gives c<b and hence c≤a. Both inequalities must be equalities. V4 puts a+b above b, contradicting the bound by the largest member. No enumeration is assumed. |
| C2 `valuesToGreedy` | 2, 39 | 12 | 44–116 | Strict increase and the exact positive-index range give positivity, both seeds, order reflection and injectivity. A member pair at x≤u(n+1) lifts into the prefix since both summands are positive and smaller than x. Prefix pairs descend to members. The inverse correspondences preserve uniqueness. V4 applies above 2 at the next term and throughout the open gap. A member in the gap would require an intermediate index. |
| E1 `greedyExists` | 3, 44 | 15 | 119–162 | Strong induction gives a least witness. E2 makes it available above every current value. Iteration from zero gives strict growth and i≤u(i). V4 excludes zero for any member x. The least index reaching x is positive, its predecessor misses x from below, and minimality of the chosen value forces equality. Every positive index arises from such a step. Thus both C2 hypotheses hold for a constructed witness. |
| R2p `pairShift` | 3, 47 | 9 | 8–36 | For arbitrary u,n,x the successor map identifies 0≤a<b<n with 1≤i<j≤n. The values and sum agree under the shift. Both directions preserve pair equality, even for an empty prefix or repeated values of an arbitrary u. |
| R2a `greedyShift` | 3, 47 | 12 | 38–71 | At n=k+2 the strict next term and gap exclusion give a minimum via R2p. In reverse the seeds and eligibility give each positive successor inequality. Induction gives all required comparisons. The minimum excludes a smaller eligible value. |
| R2b `exactImage` | 3, 47 | 15 | 73–81 | The witness u(i)=v(i−1) shifts back exactly, also with natural subtraction at i=0. R2a proves the predicate and gives the reverse implication for every matching witness. No uniqueness at the unused index is claimed. |
| R1 `uniquePositive` | 3, 49 | 18 | 83–109 | Strong induction uses the two seeds. Agreement at earlier positive positions transfers every prefix pair and the previous cutoff. Either strict successor ordering contradicts the opposite open-gap condition. |
| C1 `greedyToValues` | 3, 52 | 9 | 6–60 | The proof reconstructs E1's increasing enumeration locally, retaining both directions of the exact range fact. It uses V4, E2, C2 and R1. The bare E1 conclusion alone would not give that range. The witness indices in either direction are positive. |
| C3 `countCorrespondence` | 3, 52–54 | 11 | 62–105 | For every greedy u, cutoff N and positive i, i≤A(N) iff u(i)≤N. At zero both tests fail. The append formula adds precisely the new bit. A miss excludes equality by C1. A hit at j gives j>A(N) and its predecessor lies at or below N when j>1. At j=1 the predecessor inequality is automatic. Thus j=A(N)+1 and strict order gives the new test. |
| C4 `indexCard` | 3, 56 | 13 | 107–119 | Successor maps the range of length A(N) injectively to the positive indices through A(N). C3 identifies exactly those with u(i)≤N. |
| C5 `valueCard` | 3, 56 | 17 | 121–140 | Filter the N offsets using U at their successors, then map successor. C1 identifies exactly the positive attained values at most N. The length is A(N) by definition. Filtering and injectivity preserve distinctness. Both lists are empty at N=0. |

**Page 4, lines 60–71.** The four rows give precisely the targets above, once each. The conclusion follows from C1 and C3–C5 with E1 ensuring nonvacuity. The two density goals and the observed frequency are questions only. No asymptotic result, experimental conclusion, separate canonicality theorem, or historical novelty is certified here. No separate experimental materials were reviewed.

## Independent checks on the proof record

I inspected `../verify.py` (SHA-256 `0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc`), the Lake configuration, the empty external package lists and the explicit toolchain and executable pins. The release commit in all eight version files is `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. Each proof library treats warnings as errors. Each comparison module is separate. Only its deliberately unproved specification bodies produced warnings. I checked the four Challenge hashes against the original `Reference/Assessment.md` records or, for Enumeration, `Independent/2026-12-17-Enumeration-01/Approval.md`.

- Construction imports Green007. Enumeration imports Construction. Indexing imports Green007 and IndependentRule. Counting imports Enumeration and Indexing. Both definition modules import only Init. No proof imports Challenge directly or indirectly. I found no unfinished steps, additional axioms, native trust or skipped verification in the solution chain.
- I verified identical proof bytes whenever an earlier Solution was renamed as an imported module. Green007.lean has SHA-256 `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464`. IndependentRule.lean matches the independent file at `57bfb8f170ec8442ba0dc9cadc72f4f480ffa7edacaa3764adb3b32703144d6f`. I checked the bodies of the shared definitions. The reports have `definition_names: null`, so their automated comparison is of the theorem statements. Definition identity here rests on shared modules and verified bytes.
- For each row below I recomputed SHA-256 over every staged input, matching both `../Runs/run-<id>/Sources/` trees to their `source-sha256.json` files and the group's Compare01 directory excluding local Lake products. The input file counts were 8, 9, 9 and 12 respectively. I parsed all eight `report.json` files, checked the exact targets and settings, sandboxed acceptance, successful resolution, both builds and exports, statement comparison, transitive axiom check and all six checker judgements. Each outer stderr file was empty. Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron all succeeded in every run.
- I checked actual printed dependencies in the solution logs including imported results. Only `tableSize` has `propext` alone. Each of the other fourteen has precisely `propext`, `Classical.choice` and `Quot.sound`. No solution warning occurred. I checked both runs' separate evidence and the reviewers' accounts in each group's `Reproduction01.md`. These document the clean-copy rerun commands on the same host and pinned toolchain.

| Group | First run | Reproduction | SHA-256 of both source inventory files |
|---|---|---|---|
| Construction | 24g633o0 | g4fxot4c | `69a486b4eb9699ef2d13aaddbdb617a0bf5b5bce82036f902bd2fd84bc627b28` |
| Enumeration | jwor1vpk | qx1pk45c | `b3be02ee456bbeddbabe06a73b5d51e3281273e55d259244d82ed5b0edb85fee` |
| Indexing | 6qg8grkk | yt6m80ga | `6445db284481b325e647e3f3b13351c2e4155a9d38de8ec069a7bbadbac57da0` |
| Counting | t_f6uqcn | hajp18wy | `0f499bf9bbacbfbaadd8cffb64c81d9ac4eea175d8a2ae88275b27b57f088ec9` |

## Source and rendering checks

I compared the five bibliography keys with their six uses in the final source and checked the original locators on 17 December 2026. I used the source registers `Sources.md` and `Literature/Sources.md` for context. No source substitutes for a mathematical proof. This is a citation audit of these five items only, without a new priority search or a claim that no later work exists.

1. **Green7.** Ben Green, [100 Open Problems](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5), p. 5, Problem 7 and first comment, with p. 2 footnote 1 dating the December 2025 update. I read the original local copy `Independent/Green-source.pdf`, SHA-256 `e06971245914947f152550dee59bbb29fe0e798f0c51b2bc2557f824c2f9a44a`. The two questions and seeds agree. Green's short definition omits the strict lower cutoff, attributed separately to K26 in the manuscript.
2. **UM7.** [Ulam's Sequence](https://www.unsolvedmath.com/problems/GREEN-007), Problem Statement and v1.5 literature triage dated 17 August 2026. The first web lookup failed. I read the public catalogue entry directly in the browser. It supplies the catalogue wording and historical status only.
3. **St15.** Stefan Steinerberger, [A Hidden Signal in the Ulam Sequence](https://arxiv.org/abs/1507.00267v6), v6 of 6 July 2016, pp. 1–5. I read `Independent/Steinerberger-v6.pdf`, SHA-256 `f94576340a24ed09a916d6f59ec3391197e479d00ee617136a73e920c084ec5d`, and checked the version record. The abstract and §§2.1–2.3 support the empirical motivation. The variants and further discussion supply no premise.
4. **K26.** Noah Kravitz, [The Ulam Sequence Grows Subexponentially](https://arxiv.org/pdf/2611.17584v1#page=1), v1 of 12 November 2026, p. 1, §1 opening paragraph. The least strictly larger integer and two distinct earlier elements are explicit. The one-step difference in index naming is harmless. No use of the growth theorem.
5. **Lean.** The [official release](https://github.com/leanprover/lean4/releases/tag/v4.37.0) gives v4.37.0 and commit prefix `8ace68f`. The [tagged Lake source](https://github.com/leanprover/lean4/blob/v4.37.0/src/lake/Lake/CLI/Main.lean#L80-L90) documents the bundled checker option. The actual dependency, checker and axiom information on pp. 1 and 4 comes from the source trees and saved runs.

I ran the following build and render operations in a clean temporary copy, with the PDF and extracted link checks performed using Python 3.12 and pypdf 6.14.2.

```powershell
rtk proxy uv run --offline --python 3.12 --with pypdf==6.14.2 --with typst==0.15.2 python build.py
rtk proxy pdftoppm -png -scale-to 1070 Paper.pdf page
```

The build produced no warning. The rebuilt 95,888-byte PDF matched exactly. All four fresh page images matched the saved PNGs byte for byte. I visually read all four at 757 by 1070 pixels. Headings, equations, the page 4 declaration table, citations, bibliography, date, revision, AI disclosure, review notice and page numbers are legible, with no clipping, missing symbols or overlapping content. There are no separate figures or captions. I checked the internal citation destinations and the five distinct external URI targets against the bibliography. The IEEE style prints access dates and links. The editable bibliography retains the additional source metadata.

**Signed electronically on 17 December 2026 by paper_audit, independent internal AI manuscript reviewer.** The exact manuscript identified above passes this review. A change to the text or citations requires renewed review of affected parts. Proof or scope changes also require fresh verification. The staged archive, final extraction receipt and project decision are separate checks. No external submission or human peer review is represented.
