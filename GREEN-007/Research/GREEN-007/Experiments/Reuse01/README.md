# Study 04 / Reuse01 / replay and data guide
**Exploratory and unverified, 17 December 2026.** Read Findings.md and Protocol.md first. The package includes read-only copies of both supplied tables under inputs/. The originals were not modified. The standalone replay assumes a new output directory.

## Replay
Use Linux (originally Ubuntu on WSL) with Bash, g++ supporting C++20, CPython 3.14 and standard utilities. No downloads or random seed. From the extracted root run

```bash
set -e
sha256sum -c SHA256SUMS
bash extract.sh replay inputs/terms.tsv inputs/scan.tsv
bash compare.sh replay
bash audit.sh replay inputs/terms.tsv inputs/scan.tsv
python3 -B inspect_cases.py replay inputs/terms.tsv > replay/cases.log
for f in run/*.tsv run/*.json; do cmp "$f" "replay/${f##*/}"; done
```

The original commands ran in Experiments/Reuse01 under GREEN-007 with these arguments. On Windows the prefix was `rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Experiments/Reuse01 --exec`. The two default paths are in inputs.sha256.

```bash
bash extract.sh run
bash compare.sh run
bash audit.sh run
python3 -B inspect_cases.py run ../../Lead/Gap02/Extend/run01/terms.tsv > run/cases.log
```

The logs include hashes, dates, environment, commands and diagnostics. Ignore host and timing differences. The packaged manifest uses portable paths. The original inputs.sha256 refers to paths in the shared project. Run package.py from the original directory only for creating a new bundle when no prior archive is present.

## Methods and index
- **extract.cpp** verifies both seeds, order, listed parents, aligned gaps and probe rows. It scans earlier terms in ascending order for the first alternative and the first with both upward shifts missing. When none has both missing it checks the row count by exhaustion. Otherwise it only checks a lower bound against the recorded count. In run/first.tsv a mixed mask of 1 enables (s,t)=(c,d), 2 enables (d,c), 3 enables both and 0 neither. Upmask bits 1 and 2 instead indicate absence of c+h and d+h. run/control.json counts the corrected source labels before filtering by the mixed condition. bad_first.tsv lists first alternatives with no good order.
- **Near choices.** run/near.tsv stores sorted radius:probe lists. Try every member radius r, with the other summand p+v−r. Set s=r for x or t=r for y. Keep the smallest v for a feasible coordinate. All v remain eligible, so only duplicate edges to the same integer at the same gap are removed. Completeness extends through max(1024,g). An extra tail of up to 64 feasible radii per side is retained and unused. No global negatives are inferred from that tail.
- **compare.py** matches gap identifiers to integers, first greedily and then by alternating paths. The two sides have separate graphs. Radius caps limit admissible edges. A full assignment at the largest individual minimum was achieved on each side. Matching is not restarted by block. certificates.json stores zero-neighbor gap IDs, additional alternating-reachable competing gap IDs and their exact neighbor union, and unmatched IDs. The excess of left vertices over their available values accounts for any shortage. These are replay data, not Lean certificates.
- **witnesses.tsv** gives every selected orientation for each rule. ID counts gaps from one. j assigns the right endpoint z to [2^j,2^(j+1)). a is the smaller parent of z. For x the radius is p−x=s, for y it is z−y=t. Clearance is the coordinate minus the previous counted gap's same endpoint (zero sentinel for the first). Negative clearance alone is not a repeated integer. h=g−v. first uses v order then c before d. nearest_first and match_first use only the first pair per probe. nearest and greedy use later alternatives too. cap128 and strict_gap restrict r≤128 and r<g, respectively. tight uses the observed smallest successful common radius cap per side. one_less lowers that bound by one.
- **blocks.tsv** reports all, the overlapping parent-339 subset and j=12 through 25. Distinct counts and modes are within each scope. repeats_global counts rows whose coordinate appeared earlier anywhere. first_owner_other_block compares against its earliest owner. r50 and r95 are nearest-rank percentiles. reaches_previous counts selected integers at or below the preceding counted endpoint. obstructions.tsv details repeats and unmatched rows. minima.tsv gives each minimum, nearest probe and counts under each cap.
- **probes.tsv** fixes one v at a time using only first alternatives. It separates absence of legal orientations from losses to competition. matched_global counts members of a single global matching falling in that scope. probe_selections.tsv gives those chosen integers. Use first.tsv for reconstruction.
- **audit.py** reselects from the original files and rebuilds all small-radius coordinates by setting the large summand to p−k. For x this gives (p−k−v,g+k), for y it gives (k,z−k−v). This checks all minima and excluded shorter radii, emitted witnesses, graph shortages and block counts. Independent code by the same AI is a consistency check only. profiles.tsv and template.tsv describe the selected types and the post hoc (s,v)=(3,1) check. Its exclusion reasons overlap. exceptions.tsv, inspect_cases.py and predecessors.tsv give the four limiting examples.
- **Log.md, preflight.log, Sources.md, References.bib** cover chronology and attribution. pilot.txt and readback.txt are intermediate views described in the log. No production table relies on them. No source was changed outside this folder.
