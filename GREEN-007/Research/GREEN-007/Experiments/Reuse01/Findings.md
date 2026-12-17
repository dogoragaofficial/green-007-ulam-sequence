# Study 04 / Reuse01 / One missing value per long gap
**Exploratory and unverified.** Computational Experimenter (AI), 17 December 2026. Interim data note for GREEN-007. No Lean certificate or independent peer review.

**Yes on the supplied prefix.** Across all 7,591 gaps longer than 128, the nearest valid left choices gave 7,591 distinct x values. The nearest valid right choices also gave 7,591 distinct y values in a **separate assignment**. Neither selection required a reassignment. The nearest left choices stayed within 72 of p. On the right, two gaps required a distance of 177 from z.

## What was selected

For consecutive Ulam terms p<z, take g=z−p. Test all 30 Ulam probes v≤128 and both orders of distinct Ulam terms s,t strictly between v and p with s+t=p+v. Require both x=p−s and y=z−t to be absent. Study 03 supplies these definitions. Distinctness here uses the actual integer x or y over the entire range, including across block boundaries. Data cover 2¹²≤z<2²⁶ with no earlier qualifying gap found. No upper tail past the supplied table was examined.

| Selection, one orientation per gap | Different x | Different y | Largest p−x | Largest z−y |
|---|---:|---:|---:|---:|
| First legal orientation, same choice for both columns | 7,591 | 69 | 983 | 67,099,792 |
| Nearest per side among each probe's first alternative | 7,591 | 7,591 | 99 | 189 |
| Nearest per side allowing later alternatives | 7,591 | 7,591 | 72 | 177 |

The first rule scans v in increasing order and tries the smaller summand as s first. Its most common y was 146, used by 1,322 gaps. Of the 227,730 gap–probe rows, 201 first alternatives failed in both orientations. No gap lost all 30 probes. In the fixed-probe comparison, even after changing orientations the best single probe for x using only first alternatives was v=3, matching 7,588 gaps. For y, each of 38, 48, 53, 77, 82, 87, 99 and 126 allowed a full first-alternative match. These restrictions differ from the main test.

For the unrestricted nearest choices, the median and 95th percentile of p−x were both 3. For z−y they were 26 and 47. As a post hoc description, just nine (s,v) types occurred on the left. The choice s=3, v=1, t=p−2 worked for 7,422 gaps. Their outputs were x=p−3 and y=g+2. The remaining choices used s in {16,18,26,47,72}. Every selected left probe was at most 6. This is a compact finite pattern to investigate, without any guarantee of persistence.

## The four limiting gaps

The observed limits reflect unavailable closer witnesses, rather than competition for the same integer. Below the relevant limit, these gap vertices had no edges. The following rows report the selected witnesses, all with v=1.

| Side | Block j | p | z | g | s | t | x | y |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| x | 24 | 23,465,200 | 23,465,471 | 271 | 72 | 23,465,129 | 23,465,128 | 342 |
| x | 25 | 38,718,857 | 38,719,128 | 271 | 72 | 38,718,786 | 38,718,785 | 342 |
| y | 21 | 2,360,758 | 2,360,993 | 235 | 2,360,582 | 177 | 176 | 2,360,816 |
| y | 25 | 44,492,681 | 44,492,811 | 130 | 44,492,505 | 177 | 176 | 44,492,634 |

Write the large summand as p−k and the short one as k+v. The [predecessor audit](run/predecessors.tsv) found only the following options through each limiting radius.

- **Left.** Both gaps of length 271 had offsets k=2,71. The first would give y=g+2=273, a member, for every allowed v. The second worked at s=72 with v=1.
- **Right.** Both gaps had offsets k=2,176. The first would give x=2, a member. The second worked at t=177 with v=1. The gap ending at 44,492,811 was the only one with no admissible y strictly inside its own gap. Its nearest y was 47 below p. It remained distinct even though it lay inside the preceding counted gap.

Requiring distance ≤128 left every x assignment available and excluded those two y rows. Requiring y inside the gap left 7,590 assignments. The [block report](run/blocks.tsv), [exception rows](run/exceptions.tsv) and [obstruction list](run/obstructions.tsv) retain the separate counts.

## Correction, checks and limits

For h=g−v the upward shift y=z−t=s+h starts from **s**. Rechecking the earlier upward-only diagnostic recovered 2,065 source reassignments and 230,872 corrected source–shift keys. The earlier count of 14,267 occurrences of 168 concerns all missing upward shifts of the first alternatives. It is not the one-per-gap mixed count. See [control.json](run/control.json).

The two input digests matched Study 03. The audit rebuilt candidate lists through at least 1,024 by a different parameterization, verified every reported choice, and checked fixed-probe match sizes against explicit shortages of available integers. The search did not materialize billions of distant orientations. Every distance through the reported caps was covered. A repeated check by the same AI does not constitute independent research reproduction. There is no proof here of an infinite selection rule, an upper bound on later radii, a gap-count estimate or positive density. Restricting one coordinate to be distinct gives no control over all possible witnesses.

[Protocol](Protocol.md) · [Methods and replay](README.md) · [Source record](Sources.md) · [Dated log](Log.md) · [Audit](run/audit.log)
