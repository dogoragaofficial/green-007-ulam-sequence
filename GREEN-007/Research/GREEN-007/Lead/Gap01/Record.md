# Ancestry, gaps and the next block

17 December 2026, Europe/Stockholm. Lead audit. Everything in this file, in the experimental files, the comparison models and the proposed growth arguments remains **exploratory and unverified**. They are outside the 15 construction targets. No claim of a new theorem or a solution.

## 1. What a jump measures

In U(1,2), the parent of x=a+b with a<b is b. A parent jump travels a units. The preceding gap is the distance from x to the immediately preceding term. See Funayama, *A criterion for sign alternation along parent chains in Ulam sequences*, p. 4 Definition 1 and Lemma 2 [Fchain in Literature/Sources.md]. The parent chain, telescoping identity and exceptional alternatives are prior work. They must be cited in further uses. Funayama assumes uniqueness along the portion considered. Equal summands are outside the rule.

The Counterexample Hunter chose 61451 after inspecting a prefix. I regenerated every value through 61451 by adding each new value to all smaller previous terms, using the full count and admitting each eligible integer. This method has no dependency on the team's C++ code. All 4728 terms, including every parent pair, agreed with the E02 file up to this point. Following the larger summand ended at 2 in 116 steps. These were the six starts with a > 1000, in path order.

| Start | Parent | Jump | Gap just before start |
|---:|---:|---:|---:|
|61451|47920|13531|12|
|47920|39912|8008|130|
|39912|21868|18044|7|
|20643|19620|1023|100|
|17179|14598|2581|42|
|13531|7424|6107|25|

The jumps total 49294 of 61449 units. The gaps at these six starts total 316. Summing the gaps at **all** starts with a > 1000 across the entire prefix gives 2883. The latter is a different population. For all terms x in the next block [2²⁴,2²⁵), including the gap to the last preceding term at its left boundary, 17947 starts had a > 1000. Their preceding gaps totaled 682262 out of 16777195. This gives no upper estimate at arbitrary scales.

In Challenges/Challenges-2026-12-17.md §3 both auxiliary sequences omit the compulsory 6. Their rational half-turn examples address only a relaxation of the greedy rule. A separate AI read-through reported no algebraic objection to §3. It did not supply a formal proof. Counting rare jumps cannot by itself justify a small sum of actual gaps. Test the latter using compulsory inclusion and spacing, while treating convergence separately. A follow-up on distribution of preceding gaps has been requested.

## 2. Two fixed angles

The test was fixed by the experimenter before extending the first block. The lead saw the outcome before this cross-check. The two frozen angles per integer are A = 2.5714474995 radians exactly and B = 2π times 15910000360709/38875178497725, fitted on the previous prefix. See Experiments/E02/Protocol.md, provenance.json and Lead/extension.json. E02's first comparison of log hashes used a mismatched directory. The old and new work logs were different by design. Both program inputs already matched. The corrected inventory check and the original freeze are preserved. No independent timestamp service was used.

From the regenerated data I selected 2²⁴ ≤ x < 2²⁵ with a+b=x, 0<a<b, 4a≥x. All 16 selected rows among 1240581 new terms matched selection.tsv. Each of x,a,b must have circular distance at most 0.03 radians from either 2π/3 or 4π/3. I used an independent numerical evaluation of π by nine terms of the Chudnovsky series in 85-digit Decimal arithmetic, copied no angle values from the scores, and compared the 96 distances with triples.tsv to an absolute tolerance of 1.01 × 10⁻²⁴ radians. See check.py, check.json, and the experimenter's separate rational and numerical methods. This was a cross-check on the same large input, without regenerating the entire block. It is not a Lean certificate.

A failed at sums 25966501 and 32465964 and passed at the other 14. B passed all 16. The maximal distances were about 0.038585 and 0.010287 radians respectively. A is only a printed approximation to the phenomenon under study. Its finite failure at this tolerance does not contradict a claim about a different exact angle.

**A further check chosen after seeing these data.** Every selected vertex is at least 2²². For B I also scanned *all* 2171581 recorded members in [2²²,2²⁵). The largest distance outside the closed middle third was 217259881812 / 116625535493175 turns at 6518631, about 0.011705 radians. This statistic is zero for a point inside the band. It measures a different quantity from distance to a boundary.

For interpretation only, let e be the displayed fraction in turns. The conditional phase split P1 of the first working note suggests that if all three phases of a+b=x lie between 1/3−e and 2/3+e then the two summands lie on one side and x on the other, each within 2e of a boundary. To compare to P1 use denominator 3Q, multiplier 3P and lower endpoint Q−217259881812 with P/Q the rotation in B. Twice the observed outward allowance is about 0.02341 radians, below 0.03. Thus the 16 passes could already be explained by confinement in the larger sample. Do not count them as separate evidence for a mechanism selecting the frequency. This application, the data and the numerical threshold are unverified. A rational test angle does not meet the proposed irrational-turn target.

## 3. Other obstructions

Read Architect/Protected-v05.md §§1–5 alongside Growth-v02.md. In addition to counting sums without a regrouping of the parents, the proposal needs control on the paired arrays that many successful regroupings might create. Its Fibonacci comparison set misses 4 and therefore is not the greedy sequence. The proposed savings are assumptions. No improvement on the growth bound or priority claim is accepted. Keep the case a=x/2 in the difference test.

The literature register contains 32 citation keys and explicit search limits. I compared the original Fchain p. 4, Ffinite p. 30 and Def26 p. 80 with the notes. All three source PDFs matched the log digests. Ffinite Remark 6.14 assumes only finitely many outliers at one fixed rotation. This is stronger than seeing a small fraction at any finite cutoff. The apparent issue in Def26 is that increasing first indices does not force both indices to increase. In Agama v12, pp. 4–5 [A26], a shortest-chain length bound is applied to an arbitrary chain. The consecutive chain 1,2,…,n is a useful diagnostic because its successive regulators are all one. Neither objection is a formal assessment of the density claim itself. No publication or author contact.

## Reproduction

From the extracted GREEN-007 directory run the following in a working copy.

    rtk proxy python -X utf8 -B Lead/Gap01/check.py

Compare the JSON to Lead/Gap01/check.json, allowing for the interpreter version. CPython 3.13.14, standard library, no randomness. The downloaded articles are excluded. For optional local reading, copy Literature/replay.py and Access.jsonl to a new Lead/Gap01/Cache directory, run the replay there for Fchain Ffinite Def26, then run excerpts.py from its original location using pypdf 6.14.2. The historical offline attempt to resolve 6.21.4 failed, so the lead used the available cached version. The report's references are attributed to the respective sources in Literature/Sources.md. The proof paper is independent of these calculations.
