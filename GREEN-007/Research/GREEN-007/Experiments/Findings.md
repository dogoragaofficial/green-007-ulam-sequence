# GREEN-007 / E01 / Parent chains in U(1,2)
**Exploratory, unverified.** Interim observations for the Mathematics Team Lead, 17 December 2026. Computational Experimenter (AI). No theorem, independent reviewer sign-off or human peer review.

In the last full block, a first jump larger than 1,024 was uncommon (8,890 of 620,595 endpoints), yet those jumps accounted for **90.21%** of pooled distance along the entire descent. Many paths reuse a few large jumps. The data give little support at these scales to a strategy that needs a small tail uniformly over endpoints for these four fixed cutoffs.

## Population and measurement
The scan through integer 16,777,215 returned 1,241,890 terms ending at 16,777,196. Seeds are included in those counts. The nonseed term x has parents a < b with a+b=x. Follow b to seed 2 and add a whenever a>K. The resulting integer D_K(x) divided by x−2 is the requested fraction. Seed 1 has no such path and seed 2 has zero denominator. Both are excluded from fractions. “Pooled” is the sum of numerators divided by the sum of denominators, counting shared edges once per path. The endpoint mean gives each fraction equal weight.

The last complete block uses term **values** 8,388,608 ≤ x < 16,777,216. The largest fraction in this block is also the observed prefix maximum for each K. Exact ratios, witnesses, minima and means for every block, with separate one-based index blocks, are in [blocks.tsv](run01/blocks.tsv). Every nonseed numerator and denominator is in [paths.tsv.gz](run01/paths.tsv.gz).

| Strict cutoff K | Whole prefix pooled | Last block pooled | Last block mean | Last block minimum | Maximum and exact ratio | Maximizing x |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 99.9162% | 99.9238% | 99.9207% | 99.8812% | 99.9633% (15,054,522 / 15,060,043) | 15,060,045 |
| 64 | 98.8401% | 98.9512% | 98.9100% | 98.3857% | 99.4922% (14,983,563 / 15,060,043) | 15,060,045 |
| 256 | 96.3734% | 96.7171% | 96.5850% | 94.9131% | 98.4047% (14,819,499 / 15,059,740) | 15,059,742 |
| 1,024 | 89.2015% | 90.2100% | 89.8049% | 84.6586% | 95.2385% (14,342,675 / 15,059,740) | 15,059,742 |

At the last term the four fractions in order were 99.9463%, 99.2445%, 97.6583%, 93.0608% over 11,036 steps ([analysis log](run01/analysis.log)). The large-tail percentages do not increase in every block. For example, the pooled share for K=1,024 fell from 79.97% in block 19 to 77.10% in block 20.

## Shared jumps and gaps
- The largest recorded step was 16,141,618 → 8,485,311, with a=7,656,307. Only 117 late paths used it. By contrast, 620,545 late paths passed through the single edge 4,519,217 → 2,626,004, with a=1,893,213. That one edge accounted for 15.04% of pooled late distance. The five largest contributions grouped by a summed to 50.59% ([jumps](run01/jumps.tsv), [impact](run01/impact.tsv), [audit](run01/audit.log)).
- The largest observed consecutive gap was 587, from 933,709 to 934,296. Of 96 gaps ≥256, 62 ended in the last block and 37 of those had a>1,024 at their upper endpoint. The largest late gap was 543, from 14,962,556 to 14,963,099. Its upper endpoint jumped by 2,581. Among 134,167 late paths starting from that point or higher, 92,417 crossed the gap via 15,341,805 → 8,823,174 instead ([large gaps](run01/large-gaps.tsv)). Gaps need not identify the most heavily used jumps.

## Phase diagnostics
Using Green7's decimal angle, the only nonnegative cosine values recorded occurred at 2, 3, 47 and 69, consistent in spirit with the shorter, differently rounded S15 check. The same list appeared at both offsets ±5×10⁻¹¹ radians per integer ([phase log](run01/phase.log)). This says nothing about a limiting frequency.

An exploratory follow-up measured angular distance to the closer of 2π/3 and 4π/3. In the last block, **all 12** terms with a≥x/4 and both their parents fell within 0.03 radians of those two points. The greatest deviation across these triples was about 0.02569 radians, or 0.02649 at the upper frequency perturbation. Only 3,748 of the 620,595 late terms themselves lay in these bands. Among the 62 late gaps ≥256, mean distance to the two points was 0.6166 radians on the left and 0.0819 on the right, versus 0.4254 over late terms ([bands](run01/bands.tsv)). The quarter-size cases had ordinary preceding gaps of at most 113 in this block. Band centers and width were chosen after looking at these data. A fresh range with frozen thresholds would be a useful test.

## What remains open
All values above are outputs of finite programs. Path overlap and post hoc selection preclude interpreting the frequencies as independent trials or predictive estimates. They do not establish an asymptotic tail, positive density, a limiting distribution, or a mechanism selecting a frequency. No finite computation has a kernel-checked certificate here. A formal specification for the prefix, accepted proof of the enumeration and aggregates, separate clean reproduction and the project's paper and review checks would be required for a finished contribution. See [methods and reproduction](README.md), [dated record](Log.md) and [sources](Sources.md).
