# GREEN-007 | GapForcing01 independent data audit

17 December 2026, 12:30–12:34 CET. AI data reviewer, independent of the Proof Architect. **Exploratory and unverified by Lean.** The stored row counts, gap classes, missing-value multiplicities and mixed-reflection counts agree with the independent calculations. One attribution issue changes the count of distinct source/shift pairs. It does not change the stated frequency for (3,143). No claim about the infinite sequence or novelty. No human assessment.

## Correction

In [the original audit](../../../Architect/GapForcing01/audit.py), the branch testing absence of $z-u$ increments the key $(u,h)$, where $h=z-p-v$ and $u+w=p+v$. This is a valid label for the *subtracted* term. For the source of the *upward shift*, however, $z-u=w+h$. The correct label in that branch is $(w,h)$, using the other summand. In a row where both shifts miss, both labels are counted either way. When just one misses, this changes one credit.

- The first discrepancy is row 48, counting from 1 without the header. For $(p,z,v)=(38991,39126,57)$ the first alternative is $206+38842$. With $h=78$, the term 206 shifts to missing 284 while 38842 shifts to present 38920. The original source label is $(38842,78)$. The corrected label is $(206,78)$.
- 2,065 rows require this reassignment. Across all keys, 2,208 multiplicities change and the number of distinct keys changes from 230,803 to 230,872. The label $(3,143)$ still occurs 1,322 times. Counting missing values directly gives 168 a multiplicity of 14,267, of which 11,040 belong to the subset with smaller parent 339. The first occurrence of 168 was at $(89585,89751,1)$, where the smaller witness 3 is shifted by 165.
- [Corrected diagnostic](run01/corrected.json) records the affected field, input hashes, old and new counts and every differing key. SHA-256 ecbcc014552ecdadc5258f7f3da17dfb49930debec44524c39eff032ff3e8f12. Keep the original audit as history. This separate correction concerns only the shifted-source interpretation of first_witness.source_shift.

## Method and evidence

I read the [proposal](../../../Architect/GapForcing01/GapForcing.md), [record](../../../Architect/GapForcing01/Record.md), source and outputs before implementing these checks. This is a separate implementation on shared data, not a blinded test. Sources are internal project records accessed today. No external input was used.

1. At 12:31–12:32 I read the [Study 02 table](../../Gap02/Extend/run01/terms.tsv) and checked both seeds, order and listed parents. [audit_rows.cpp](audit_rows.cpp) squares the entire indicator polynomial under modulus 2,281,701,377, with a transform of length $2^{27}$ and a root of that order. The program checks primality by trial division and checks the root order. The degree after squaring is at most $2^{27}-2$. Each coefficient counts ordered pairs and can be no larger than the number of input members. Thus no wrap is expected in degree or coefficient. Products and unreduced sums use 64-bit unsigned integers. I checked the coefficient total, diagonal parity and membership by the unique unordered distinct-pair rule at every candidate 3 through 67,108,863. All agreed. This audit used different arithmetic from the architect's reflected bit intersection. It checks consistency of the listed table rather than regenerating the full sequence from the seeds.
2. For each gap and probe I subtracted the known pair $(v,p)$ from the unordered count at $p+v$. A separate ascending scan of listed members located the first smaller summand and the first giving two missing upward shifts, or established absence in that row. Every field of all 227,730 [rows](../../../Architect/GapForcing01/scan.tsv) matched. The computation made 148,279,179 sparse witness checks. See [run log](run01/rows.log) for hashes, command, toolchain and timing.
3. At 12:32–12:33 [check_stats.py](check_stats.py) rechecked the prefix independently by forward pair updates through 4,096. It compared all fields of [boundary.json](../../../Architect/GapForcing01/boundary.json) that carry numerical content, including the 14-pair matching for disjointness and membership, and computed the cover maxima by exhaustive subsets of the ten probes. It checked the gap counts against [Study 02](../../Gap02/results.json) at every block. For each row, invalid mixed orientations were counted by forming the set of failing *first coordinates* from left-endpoint and right-endpoint hits, with duplicate coordinates removed. This uses endpoint uniqueness and includes legal diagonal halves. The 34 billion alternatives were counted by convolution rather than enumerated one by one. Their 68 billion possible orientations were assessed by subtracting the finite loss set in each row. This does not independently prove global injectivity.
4. Every group and count in [classes.json](../../../Architect/GapForcing01/classes.json) and the counts section of [audit.json](../../../Architect/GapForcing01/audit.json) matched. The weighted sums are checks of numerical substitution only. The reported first-witness counts and the source-label issue above were rechecked separately using both formulas. See [statistics log](run01/stats.log) and [correction log](run01/correction.log).

| Quantity | All | Smaller parent 339 | Last block |
|---|---:|---:|---:|
| Gaps strictly above 128 | 7,591 | 2,340 | 3,740 |
| Rows | 227,730 | 70,200 | 112,200 |
| Alternatives | 34,268,631,163 | 10,487,967,774 | 25,550,314,137 |
| Good mixed orientations | 68,537,132,845 | 20,975,895,284 | 51,100,564,682 |
| Rows without two upward holes | 109 | 11 | 58 |
| Rows without a good orientation | 0 | 0 | 0 |
| Individual alternatives losing both orientations | 559 | 33 | 256 |
| Gap classes with 0, 1, 2 shared specials | 7,518 / 73 / 0 | 2,331 / 9 / 0 | 3,707 / 33 / 0 |

The columns overlap. The 109 failures split as 11 at $v=2$, 6 at 3, 21 at 47 and 71 at 69. Among all rows, 3,299 had only one alternative. Every tested row had a good orientation. Whether this holds in every later row remains open here.

## Counterchecks

- At $p=4,z=6,v=1$ the only alternative is $(2,3)$. Both upward shifts are present, as are both mixed pairs' coordinates. This is outside the tested large-gap range.
- The first individual mixed failure in the test occurred at $p=37562,z=37699,v=3$, for the alternative $72+37493$. One orientation gives $(37490,206)$, the other $(69,37627)$. The members 206 and 69 prevent both from being good. Other alternatives exist in the row.
- The first row failing the two-upward-holes test was $p=217353,z=217482,v=2$. The sole alternative $339+217016$ shifts by 127 to missing 466 and present 217143. The mixed pair $(217014,466)$ has both coordinates missing.

## Replay

Run from GREEN-007/Lead/Gap03/Data in an unchanged project copy. Keep the raw table, Study 02 results and original architect files in their recorded locations. Use assertions. The command log uses GCC 15.2 on Ubuntu, with C++20, and CPython 3.13.14 on Windows for the statistics. Ubuntu run time was 23 seconds in this environment, with under 1 GiB of array storage. Name a fresh folder instead of run01. The binary in that folder is dispensable. Date, path and timing fields can differ.

~~~text
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Lead/Gap03/Data --exec bash check.sh replay
rtk proxy python -B -X utf8 check_stats.py
rtk proxy python -B -X utf8 correction.py replay/corrected.json
~~~

Compare the replay JSON to run01/corrected.json. The two independent programs use the original audit as a comparison target. The Python check relies on the C++ validation of the saved row counts. The review does not certify the C++ or Python code with a proof assistant, establish an asymptotic estimate, or resolve GREEN-007.
