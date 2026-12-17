# Interim claim audit | Working note 01

17 December 2026, 11:24 CET (Europe/Stockholm). Independent AI statement reviewer and reproducer. **No blocking mismatch between the statements or proofs of P1 and P2 in the source and the two reproduced Lean declarations.** This is a limited working review. Release remains open.

| Snapshot | SHA-256 |
|---|---|
| `../Paper.typ` | `a8a46c148d14f2854a0c9d5d1c364baf7f9ab6c74359dfc97d5cb01ed0663869` |
| `../Paper.pdf` | `a0ded4b580eff367c463a3e323897ae8ee059002de7f2461ef99155ae746b44f` |

I read the source and hashed both files with Python's SHA-256 at 11:24:07 CET. I compared the source against the declarations recorded in `PhaseStatementReview.md` and the proof chain audited in `PhaseReproduction.md` for `run-8xq1lfay` and `run-4h6aegax`. No new proof run was needed.

- **P1, lines 26 and 40–44.** `Green007.phaseSplit` matches the natural variables, positive denominator, closed band, strict upper scale bound and both alternatives, including the carry of exactly one denominator. The proof follows the modular split. The decimal band in lines 30–37 is labelled as an illustration.
- **P2, lines 46–52.** `Green007.interiorPairs` matches arbitrary membership, the range strictly above the cutoff through the inclusive upper bound, the open interior, ordered positive distinct addends, and both directions of the equivalence. Membership of the candidate is unnecessary. The proof applies P1 under the global band hypothesis for that range.
- **Limits, lines 7, 55, 83 and 88–92.** The text separates an exploratory search on selected triples from the stronger premise on all relevant members. Its claims about checks and axioms agree with the reports. The note leaves density and frequency selection unresolved.

**Two wording cautions.** “An exact cutoff” refers to the equivalence for a given admissible cutoff. No minimal cutoff was proved. At line 83, “every sufficiently large term” means every member of $U$ with $K < t ≤ N$ for the fixed $K$, without a further threshold.

I recorded the PDF hash for identification only. I did not compare the rendering, figures, references, data, archive contents or proposed objection to earlier work. This review confers no release or human approval. Later revisions need their own comparison.
