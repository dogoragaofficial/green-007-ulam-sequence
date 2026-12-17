# GREEN-007 / E02 / Reproduction guide
**Exploratory and unverified, 17 December 2026.** See [Findings.md](Findings.md) for the initial report and [Protocol.md](Protocol.md) for the predeclared test. No figures were generated. No final paper or formal proof is claimed.

## Replay
Use a fresh extraction. All scripts work relative to this directory. The raw sequence is supplied as run/terms.tsv. The machine was a Windows host using Ubuntu on WSL with Bash, g++ (C++20), GNU utilities and CPython. Only the standard libraries are used. See run/extend.log for the environment. The two programs with the largest demands run sequentially at reduced scheduling priority. The modular check uses roughly 420 MiB for the three main arrays. No random seeds or external downloads.

On Linux, including inside the WSL distribution, use a previously unused output name. Windows invocations from E02 used the prefix `rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Experiments/E02 --exec` before each bash or python3 command.

```bash
set -e
sha256sum -c SHA256SUMS
sha256sum -c Protocol.sha256
bash extend.sh replay
bash analyse.sh replay
for f in terms.tsv selection.tsv components.tsv triples.tsv summary.json prefix.sha256; do
    cmp "run/$f" "replay/$f"
done
```

The original commands were `bash extend.sh run ../run01/terms.tsv` and `bash analyse.sh run`. The optional last argument in extend.sh adds a direct byte comparison with the old E01 file. The old prefix digest, old last row and first new row are checked even without it. To audit the supplied numbers alone, run `python3 -B audit.py run`. The original angle provenance check ran as `python3 -B provenance.py ../../Lead > provenance.json` in the project. This optional step needs local lead sources, whose hashes are stored. No lead scripts are executed. Leave provenance.json intact and redirect any reproduction of this check to a new file.

## Index and methods
- **Freeze and inputs.** Protocol.md and Protocol.sha256, freeze.log and preflight.log record the local chronology and input checks. One initial comparison used the wrong directory for an old log. See Log.md for the correction. E01-SHA256SUMS is the inventory of the previous experiment. whole.log and provenance.json identify the exact second angle. Sources.md and References.bib give attribution. Dates are CET. Local timestamps are evidence of the recorded sequence of operations, without an external timestamp authority.
- **Generation.** extend.sh builds the unmodified E01 generate.cpp and convolution.cpp. Candidates x from 3 to 33,554,431 are tested in increasing order. The first program intersects bit vectors of earlier members and their reflections, scanning possible smaller summands t with 0<t<x−t. Two hits suffice to reject. A unique hit emits x,t,x−t. The two seed rows use zeros for parents. initial-prefix.log records an early byte check. run/extend.log and run/prefix.sha256 supply the final ones.
- **Second count.** The checker squares the indicator polynomial of the resulting set by a length 2²⁶ integer transform modulo 2,013,265,921. The program tests the modulus by trial division and checks the root order. Zero padding covers every possible pair sum and all counts fit below the modulus. Remove the diagonal and divide ordered counts by two. Compare with every admission or omission, checking both recorded summands are distinct earlier members and sum to x. As another check, reselect.cpp scans the table with the equivalent b≤3a condition. For each selected x, two pointers traverse the sorted earlier values and count the distinct pairs directly. run/selection.tsv and run/recount.log contain the output.
- **Exact inputs and numerical enclosures.** score.py applies 4a≥x and the declared bounds to the raw rows, independently of reselect.cpp. It brackets π with 16 atan(1/5)−4 atan(1/239), using 80- and 81-term rational partial sums, then rounds the bounds outwards to multiples of 10⁻⁹⁰. A target is 2πm/3 with m not divisible by three. Enclose the floor of three times the unreduced angle in turns and check the neighboring admissible integers on both sides. For exact decimal A, the signed distance is A·t−2πm/3. For B it is 2π(3Pt−mQ)/(3Q), where P/Q is the frozen rotation. Evaluate both ends of each affine interval, then take absolute bounds, allowing zero crossings. Use integer units of 1/(3·10⁹⁰·Q) radians throughout. Upper bound ≤3/100 passes. A lower bound above 3/100 fails. Unresolved intervals or ranks halt scoring. Reporting rounds only after the decisions.
- **Numerical audit.** audit.py separately uses 130-digit Decimal arithmetic and a Gauss–Legendre iteration for π. It reduces each phase into [0,2π), compares with both centers, checks its answer against the integer enclosures and independently compares all counts, rankings and margins. Binary64 with a symmetric remainder is an additional diagnostic only. selftest.py and smoke.log cover artificial and E01 edge cases, never added to E02.
- **Tables and logs.** run/summary.json contains the denominator, π enclosure, totals, first failures, worst deviations and closest margins. Null means no witness. In run/selection.tsv, i is the one-based index. run/triples.tsv gives both tests, x,a,b distances in radians, maximum and pass (1 or 0). run/components.tsv adds each role t, nearest grid integer m, residue j=m mod 3 and the exact integer interval lo_units to hi_units before rounding. run/analysis.log and run/audit.log give commands and checks. Time and host strings in logs are not expected to match. package.py writes a new source and evidence ZIP, excluding binaries, replays and itself as an output archive. The included program can also check an extracted copy using the manifest.

These are checks by one experimenter using several algorithms. There is no independent reviewer reproduction or Lean verification. No inference about behavior outside the block follows from these tables.
