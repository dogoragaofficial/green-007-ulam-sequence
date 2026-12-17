# GREEN-007 / E01 / Reproduction guide
**Exploratory and unverified, 2026-12-17.** Read [Findings.md](Findings.md) first. This is the experimenter's interim evidence package. It does not replace the lead's paper, claim map, Lean proofs or reviews. No figures were generated.

## Inputs and commands
Only seeds 1, 2 enter generation. Testing candidates 3 through 16,777,215 in order enforces strict increase. Distinct unordered parent pairs only. No randomness. The independent small bound is 65,535. Prior numerical checks are documented in [Sources.md](Sources.md) and References.bib. The dated log includes the pilot and failure history.

On this host use PowerShell in this directory with the following command. The source directory must hold the scripts, and replay must be a new directory. Running under Linux from the extracted package uses the same inner Bash command. Use Bash, GNU coreutils, g++ with C++20 and CPython with gzip, no pip packages. The original host versions and command traces are in run01/*.log. Native compilation optimizes the bit scans for the local CPU. Build the programs locally from source.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Experiments --exec bash -c 'set -eC; bash generate.sh replay; bash check.sh replay; bash analyse.sh replay; bash phase.sh replay; python3 -B audit.py replay > replay/audit.log 2>&1; cat replay/audit.log'
```

Portable Linux equivalent and comparisons, run from the source directory in a fresh copy. Change replay to another new name if already used.

```bash
set -eC
bash generate.sh replay
bash check.sh replay
bash analyse.sh replay
bash phase.sh replay
python3 -B audit.py replay > replay/audit.log 2>&1
cat replay/audit.log
for f in run01/*.tsv; do cmp "$f" "replay/${f##*/}"; done
cmp <(gzip -dc run01/paths.tsv.gz) <(gzip -dc replay/paths.tsv.gz)
```

Compare integer columns exactly. Floating-point columns (phase, trigonometric means and rendered ratios) can differ in final digits across environments. Compare decompressed paths to avoid compression differences. Ignore elapsed times and host strings. A byte difference requires inspection. SHA-256 of terms.tsv in the original run was 9e8060b561f778e6c649a1d41fee08f4de3ba80a4b7b4355397c7f8e7a5b4fec.

## Algorithms and file index
All TSV files have headers. Column i is the one-based term index. Seed parent fields are zero sentinels. Distances and thresholds are in term-value units, angles in radians.
1. **generate.cpp → run01/terms.tsv**. Mark prior terms y in forward position y and reverse position M−y with M the ceiling of the limit to a multiple of 64. For candidate x, intersect position t with reverse position M−x+t to test t and x−t together for 0≤t<ceil(x/2). Position 0 is unset. Blocks of 32 machine words without hits can be skipped. Reject at two hits. Write the unique hit a and b=x−a on acceptance. No phase filters. The pilot/ folder includes an earlier scan to 1,048,575 and a preliminary peek.
2. **small.py → small-paths.tsv**. A separate forward-sum generator increments counts for each new member paired with every smaller member within the bound. Compare both parents and the full member list through 65,535. Trace each nonseed path explicitly. **convolution.cpp → check.log** squares the full indicator polynomial using an integer modular transform of length 2²⁵, modulus 2013265921, generator candidate 31. The program checks primality by trial division and the required root order. Zero padding accommodates twice the largest index and coefficients are bounded by the number of terms. Subtract the possible diagonal and halve ordered counts. Compare membership with exactly one representation at every candidate ≥3. Check both listed parents against earlier members and their sum. This is a different computation from generation. Both were written by the same AI.
3. **paths.py → paths.tsv.gz**. Use D_K(2)=0 and D_K(x)=D_K(b)+a·1[a>K] for K=16,64,256,1024, plus depth one greater than b. Denominator x−2 stored as distance. The strict comparison is in the code. Cross-check all independent small paths. **blocks.tsv** contains each nonempty dyadic block [2^j,2^(j+1)) separately by value and by index, and the full prefix. partial=1 flags the truncated final index block. Both axes omit seeds. Maximum and minimum fractions use integer cross-products with earliest ties. “end” means last term present. direct_gt_k counts immediate edges. **selected-paths.tsv** retraces the last term and every value-block maximizing endpoint. The terminal 2 is the final b.
4. **jumps.tsv** contains every a>1024, every 4a≥x and every new strict record of a. A descending pass counts descendants including the starting term at each edge, also restricting path starts to the late value block [2²³,2²⁴). **impact.tsv** groups by a and multiplies path occurrences by a. Checked against pooled distances at all thresholds. **large-gaps.tsv** records consecutive differences ≥256 by right endpoint, through the last observed term only. Count all distinct edges (x,b) with b below the right endpoint and x at or above it. Sum late descendants across those crossing edges and compare with eligible late starts. “top” maximizes that count within a gap, earliest on ties.
5. **phase.tsv, cos-nonnegative.tsv**. Use φ(t)=2.5714474995·t modulo 2π in [0,2π). Groups overlap. All except the sign list use nonseeds. a_special means a in {2,3,47,69}. Side denotes sign of φ−π. Gap groups use the preceding gap. Mean fractions weight endpoints equally. **phasecheck.py → bands.tsv, phase.log**. Recompute phases using integer arithmetic at scale 10³⁶, π numerically evaluated by 60 terms each for 16 atan(1/5)−4 atan(1/239), and the decimal α treated as exact for this diagnostic. Perturb by ±5×10⁻¹¹. The d columns measure distance to the nearer of 2π/3, 4π/3. Triplets use the maximum over x,a,b. The band is d≤0.03. Gap cohorts are selected by right endpoint. These are numerical checks with no interval proof.
6. **audit.py → audit.log**. Re-read original edges and compressed paths, reconstruct the dyadic summaries, check the event files and compare the earlier pilot where present. **package.py** creates a source and data ZIP with SHA256SUMS, verifies readback and excludes compiled executables, its archive and fresh replay directories. To check a copy after extraction use `sha256sum -c SHA256SUMS`. This checks bytes only. All material is exploratory.
