# GREEN-007 / E02 / Two fixed angles on the next Ulam block
**Exploratory and unverified.** Interim experiment report, 17 December 2026, Europe/Stockholm. Computational Experimenter (AI). No independent reviewer sign-off, Lean proof or human peer review.

Of 16 qualifying triples, **14 passed at the exact decimal angle and 16 passed at the rotation fitted on E01**. The two failures occurred at the sum x. Both parents were inside the band in each case.

## Frozen comparison
The [protocol](Protocol.md) was saved and hashed at 11:32:58 CET before generation began ([freeze log](freeze.log), [generation log](run/extend.log)). Use U(1,2) in increasing order and the unique pair 0<a<b, a+b=x. Select 2²⁴ ≤ x < 2²⁵ and 4a≥x. For each of x, a and b measure circular angular distance to the nearer of 2π/3 and 4π/3. All three distances must be at most 0.03 radians. The two angles were fixed before this run. No fit was performed here.

| Test input, radians per integer | Passes | First failing triple (x, a, b) | Worst deviation, radians | Responsible component |
|---|---:|---|---:|---|
| A = 2.5714474995 exactly | 14/16 | (25966501, 9291907, 16674594) | 0.038584736757147 | x = 32465964 |
| B = 2π × 15910000360709/38875178497725 | 16/16 | None | 0.010287288474430 | a = 11021380 |

B is approximately 2.571447498549203 radians per integer. The [provenance check](provenance.json) reproduced the midpoint from the stored endpoints and matched the input digest to the prefix through 16,777,215. The exact fraction drove the test.

## Individual witnesses
The table includes both A failures and the triple with B's largest deviation. Values are rounded for display only. [All 32 angle–triple rows](run/triples.tsv) and [all 96 component records](run/components.tsv) retain the decision evidence.

| x | a | b | A distance at x | A distance at a | A distance at b | B maximum |
|---:|---:|---:|---:|---:|---:|---:|
| 25,966,501 | 9,291,907 | 16,674,594 | 0.032012688282 | 0.011286267696 | 0.020726420586 | 0.007323813836 |
| 32,465,964 | 14,059,895 | 18,406,069 | 0.038584736757 | 0.014220459420 | 0.024364277337 | 0.007716191589 |
| 22,226,309 | 11,021,380 | 11,204,929 | 0.020379317986 | 0.000191807922 | 0.020187510065 | 0.010287288474 |

## Checks and boundaries
- **Population.** The regenerated prefix through 33,554,431 contained 2,482,471 terms. All 1,241,890 original rows and their parents matched E01 byte for byte. The new block contained 1,240,581 terms, from 16,777,216 to 33,554,391. No selected row was exactly on the size boundary. [Prefix check](initial-prefix.log) and [direct recount](run/recount.log).
- **Membership.** A separate modular convolution agreed on every candidate from 3 to 33,554,431 and checked all parent witnesses. Two-pointer counts confirmed a unique pair for all 16 selected rows. Separate selectors using 4a≥x and b≤3a agreed. [Generation and convolution](run/extend.log) and [selected rows](run/selection.tsv).
- **Closest call.** A's nearest component and triple maximum were both at x=24,766,641, with distance 0.029909075760149. The margin inside the cutoff was 0.000090924239851 radians. B's nearest margin was 0.019712711525570 radians. No interval straddled 0.03. [Summary](run/summary.json).
- **Numerical agreement.** A second calculation using 130-digit decimal arithmetic landed inside every rational enclosure and reproduced all decisions. Ordinary binary64 arithmetic changed zero decisions, with observed absolute errors below 0.000000009 radians. The two frozen inputs give materially different phases in this block even though the angles are close. [Audit](run/audit.log).

## Limits
E01 suggested the selection rule and the band. B also uses information from that earlier prefix. This is one subsequent block, with only 16 selected sums, shared parents and no statistical independence assumption. It gives no guarantee at larger scales, no density result and no proof of an infinite-frequency law. In particular A tests a specific finite decimal, not every nearby frequency. The computations come from one experimenter using multiple algorithms. Formal verification of the definitions, enumeration and numerical bounds, independent reproduction and the project's publication checks remain open. No mathematical contribution is presented as finished.

[Methods and reproduction](README.md) · [Dated record](Log.md) · [Sources](Sources.md) · [Bibliography](References.bib)
