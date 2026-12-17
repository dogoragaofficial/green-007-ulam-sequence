# E01 and growth follow-up, Lead

2026-12-17 11:31 +01:00. Exploratory, no Lean certificates. Inspect Experiments/Findings.md and Architect/Growth-v02.md. Recompute final block path weights using only Experiments/run01/terms.tsv. Check shared step, the pooled proportion with that one edge removed from numerator and denominator, endpoint maxima and quarter-size cases. Check the original file hash, the order, both input terms and lengths. Use arithmetic over integers except for phase diagnostics and ratio display. Retain the distinct-pair and greedy generation audit separately. No proof or originality claim.

The alternative sum count is a different question. Check it on moderate value cutoffs using the complete list through twice each cutoff, independently of any density fit. The full sparse regime is outside direct computational reach. Record failures as well as examples.

## Lead arithmetic checks on 17 December 2026, 11:32 to 11:33 CET

The source is the deterministic list of Ulam pairs in Experiments/run01/terms.tsv. Its digest is in check.json. For standalone reproduction extract the earlier GREEN-007-evidence-01.zip. Place this directory as GREEN-007/Lead/E01Audit so the relative path resolves. Use Python 3.13, standard library only. From this directory use these commands in a working copy.

    rtk proxy python -B check.py
    rtk proxy python -B example.py

check.json records the output of the first command and the interpreter and system versions. check.err was empty. example.log is the second output. No random choices. The raw sequence is the same input as for the original experiment. This is a new calculation on existing data, not a fully independent reproduction of their generation. No transitive proof checks cover these experiments.

Follow each larger summand until 2. At x=a+b with a<b the step length is a. Tabulate the cumulative length of steps exceeding 1024 and a separate indicator for traversing 4519217 to 2626004. The value block is [8388608,16777216). The calculation agreed with the tabulated maximum, count of first steps, largest gap and pooled totals in run01/blocks.tsv. Of 620595 starting values, 620545 paths traversed this same step. It represents 15.044% of total distance. To check sensitivity, subtract 1893213 times that count from both the total length and total length in steps exceeding 1024. The resulting share was 88.48%, versus 90.21% including the step. The 1.43% first-step rate uses a different denominator. Repeated paths create dependence between observations.

For 4a≥x, the recorded 12 triples met the post hoc 0.03-radian band test at the decimal 2.5714474995 in floating point. A small difference from the original in the last displayed digits is consistent with ordinary angle arithmetic. No certified rounding bound. E02 requests a new block [2^24,2^25) at that fixed decimal and separately at 2π times 15910000360709/38875178497725, fitted in the earlier note. No retuning.

## Alternative sums, exploratory audit of Growth-v02 sections 5 and 6

The proposed growth estimate needs an unproved bound on alternative sums. The earlier finite pattern supplies many distinct pairs, which can still reuse the same summands. In the first illustrative test after a preliminary conservative screen, direct greedy reconstruction through 57 gives parents 6 and 47 for 53, and 1 and 2 for 3. The missing 56 has the original pair (3,53), a regrouping (6+2,47+1) and also (18,38). The latter does not arise by repartitioning those four parents into two pairs. The small example illustrates both possibilities. It is not a counterexample to the proposed large-scale conditional statement.

The supplementary pilot tested y=3 with gaps above 3 by excluding x+1,x+2,x+3, both parent translates by 3, and a member at x/2. On the shared file, CPython 3.13.14 produced conservative counts 5,63,625,9523,76128 at powers 8,12,16,20,23 of two. The function conservative in check.py reproduces the filter. Its general screen checks whether an alternative could exceed x or use a parent of x or a member at half x. This screen relies on the greedy rule and is itself unproved. It agreed with explicit pair enumeration on 10176 eligible pairs at x up to 32768. The test only addresses the finite record. It cannot disprove an asymptotic estimate.

Proposed narrowing for the author to scrutinize. Retain the notation from Growth-v02. Test the count only under A(2X)≤L² log₂ L. With q=2, remove band indices below m/16 from the good bands in section 5. Try one band from each of the first and last m/16 remaining. A low term marks fewer than m/128 indices. The candidate loss probability per term is at most 1/8, so a pair retaining at least r/8 terms in both bands should be available by averaging. At least 7m/48 intervening indices would imply g(y)>X^(1/16) and g(x)>y X^(1/8). This argument and any upper bound on the resulting count require separate checking. No theorem is being claimed. The architect was asked to distinguish actual regroupings from unrelated alternatives. This exploratory work does not resolve density or explain the frequency.
