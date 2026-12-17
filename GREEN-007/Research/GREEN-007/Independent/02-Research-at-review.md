# GREEN-007 | Ulam's sequence

**Open investigation, revision 0.1.** 17 December 2026, Europe/Stockholm (UTC+1). Mathematics Team Lead, coordinating seven AI roles. No human review. No accepted proof or priority claim.

## Project brief

Assignment at 11:09 CET, user link https://www.unsolvedmath.com/problems/GREEN-007 and “This is our first target”. Pursue both questions through discovery, complete Lean 4 proofs, independent checks and a documented paper under ../STANDARD.md. The original source is Ben Green, *100 Open Problems*, p. 5, Problem 7 and comments [Green7]. The linked archive [UM7] asks verbatim

> Does this sequence have positive density? Can one explain its curious Fourier properties?

The defining data on the page are $1,2,3,4,6,8,11,13,16,18,26,28,36,\ldots$, $u_1=1$, $u_2=2$. For $n\ge2$ take the least integer **strictly greater than** $u_n$ with exactly one representation $u_i+u_j$ for $1\le i<j\le n$. Increasing order is implicit in the question, explicitly enforced here: it prevents reselecting an earlier unique sum. Check the reading independently. No diagonal, no double counting swapped summands. No changes of seed, exclusions of anomalous terms, stochastic replacements or periodicity assumptions in the main problem.

## Claim register and unresolved questions

- D, proposed name **Green007.positiveNaturalDensity**. For the actual sequence, with $A(N)=\#\{n\ge1:u_n\le N\}$, does there exist a real $d>0$ such that $A(N)/N\to d$ as the positive integer $N$ tends to infinity? A rigorous negative answer must also be considered. Conservative reading of “positive density”.
- L, **Green007.positiveLowerDensity**. Do positive integers $q,N_0$ exist such that $q A(N)\ge N$ for all $N\ge N_0$? A distinct, weaker milestone. Does not settle convergence.
- F, explanation sought, no canonical formal statement supplied. Green points to a particular angular frequency near 2.5714474995 radians per integer [Green7]. Examine the phases of the original sequence at a single nonzero frequency independent of sample size. Seek a mechanism selecting it from the recursion, a precise asymptotic law and grounds for nonuniformity. No decimal treated as an exact infinite-scale frequency. Finite peaks, moving frequencies, conditional theorems and mere existence of some bias must be labelled separately. Proposed **Green007.fixedFrequencyBias** reserved for a precisely specified subquestion, not a translation of the full open-ended request.
- All entries are targets only. No manuscript result, Lean approval, axiom report, accepted computation, independent reproduction or final review yet. Use a separate claims.json for each concrete proof inventory. No evidence can transfer between scopes.

## Activity on 17 December 2026 (CET)

| Time and role | Method and evidence | Outcome and next check |
|---|---|---|
| 11:09 Lead | Checked team instructions, template README and standard. Copied PaperTemplate to GREEN-007. Read UM7 in browser after search fetch failed, checked Green7 p. 5. | Archive triage is dated 17 Aug 2026. Extend the search. |
| 11:10 Lead | Compared the questions, checked recent preprint abstracts K26 and S26. | Separate D, L and F. Check conditional hypotheses before crediting any solution. |
| 11:11 Lead | Created role directories. | Keep incoming evidence separate until reconciled. |

## Work register and evidence index

The following are assignments, not findings. Preserve all earlier revisions. Dated reports and evidence go in the indicated directories.

| Contributor | Directory | Investigation |
|---|---|---|
| Lead | Lead | Scope, evidence, methods and integration |
| Literature Scout | Literature | Status, priority, source verification and corrections |
| Proof Architect | Architect | Direct attack on growth via gaps |
| Computational Experimenter | Experiments | Exact prefixes, long gaps, parents and phase diagnostics |
| Counterexample Hunter | Challenges | Attack weak implications and test boundary cases |
| Formal Methods Specialist | Formal | Lean definitions and prospective target types |
| Peer Reviewer | Independent | Independent statement and scope audit before any proof, later reproduce checks |

Sources.md and References.bib record prior work. Review.md is the open decision checklist. Snapshots preserves earlier records. Paper.typ, layout.typ, requirements.txt, README.md and build.py initially come from the template. Do not treat template material as a manuscript. No research release yet.
