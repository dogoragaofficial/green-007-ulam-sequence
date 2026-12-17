# Recount from raw Ulam table

17 December 2026, 12:04–12:06 CET · Independent AI data reviewer · Exploratory

**No discrepancy detected in the reported Test A summaries.** My fresh program matched 1,658 scalar fields of [results.json](../results.json) and 1,486 of [pilot.json](../pilot.json), including their nested keys, types, list order and the finite-scope label. The label is metadata. This is a recount conditional on the supplied data. I did not regenerate the sequence, repeat the convolution, prove mathematical correctness, assess novelty or obtain a human review.

## What was checked

1. I read [Protocol](../Protocol.md), the W3 definition in [Weighted01](../../../Challenges/Weighted01/Weighted01.md), the [generation notes](../Extend/README.md), [result](../Extend/Result.md), [run log](../Extend/run01/log.txt), raw header and sample rows. The log shows the current protocol hash before the main generator command, a complete scan through 67,108,863 and the checker reporting success. This is consistent with the recorded order. The log alone cannot authenticate blindness or validate the generator. I inspected [recount.py](../recount.py) to choose distinct arithmetic and reproduce tie conventions. The new implementation neither imports nor runs it.
2. Read all 4,964,115 [data rows](../Extend/run01/terms.tsv) in order, requiring both seeds, strict increase and two distinct earlier listed members summing to each nonseed. I compared the first 49,731,482 bytes to the E02 file and protocol digest. I checked the preceding member across each boundary. For example, the first gap in block 15 is exactly 64 and excluded at 64. Block 18 starts with a gap of 69 that counts at 64. The held-out block starts with 33,554,433 after 33,554,391, a gap of 42.
3. I sorted the large gaps by size and counted strictly larger values by upper-bound search. The direct bound is checked by setting $y=16N-XT/t^2$ and accepting if $y\le0$ or $y^2\le X/t$, using exact fractions. A binary search over possible counts gives the largest allowed integer. This avoids square-root evaluation. I summed the actual gap excesses and, separately, rounded each oversized gap up to the nearest power of two, subtracted the cutoff and checked against the threshold-weighted total. I compared exact dyadic excess ratios after float round-trip. Equal maxima use the first endpoint, and parent frequency ties use first occurrence.
4. The 156 original rows for start 64 contained five failures, all at threshold 64 in blocks 12, 16, 18, 19 and 20. The 143 original tests for start 128 passed. Counts and flags match [the pilot](../../../Challenges/Weighted01/pilot/rows.tsv). The fresh 2,481,644 rows passed all 18 primary and 19 secondary comparisons. They are nested tests on the same sample.

In the held-out block 3,740 gaps exceeded 128. Of these, 1,152 had smaller parent 339, compared to 573 of 1,932 in the preceding block. The held-out excess over 128 is 158,089 and its dyadic upper charge is 529,408. The largest held-out gap was 543, first ending at 38,319,682. The largest across all 14 inspected blocks was 587 in block 19. At threshold 64, the held-out count 32,536 was within the integer allowance 32,813. Equality matters because 3,724 additional gaps measured exactly 64. None of these comparisons implies a bound in later blocks.

## Replay and evidence

Run from the GREEN-007 directory with CPython 3.13.14 and PowerShell 7. The original run used the first command below. The second prints the log hash. If the separately stored E02 file is absent, its exact prefix digest is still required and the log will say the separate copy was omitted.

~~~powershell
rtk proxy pwsh -NoProfile -Command 'Set-Location Lead/Gap02/IndependentData; python -B -X utf8 check.py | Tee-Object -FilePath check.log; exit $LASTEXITCODE'
rtk proxy pwsh -NoProfile -Command 'Get-FileHash Lead/Gap02/IndependentData/check.log | Format-List'
~~~

[Source](check.py) and [original log](check.log) retain the procedure, input hashes, boundary gaps, maxima, comparison counts and failures. The run returned 0. For a fresh replay choose an unused log filename. Original log SHA-256 a6e981d5a138d892ff80aecbe7e9b4da17036004bf5edea03c373740a6eba81a. No external sources or packages were used.
