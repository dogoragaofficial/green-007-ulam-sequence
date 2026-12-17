# GREEN-007 | Study 02 · Long gaps in the Ulam sequence

17 December 2026. **Conditional study.** The gap hypotheses remain open. No human peer review or assertion of priority. Use the independent reviews and the supplied receipt for release status.

## Read first

Within [GREEN-007/Lead/Gap02](GREEN-007/Lead/Gap02) the [paper](GREEN-007/Lead/Gap02/Paper/Paper.pdf) covers five declarations. The [research log and map](GREEN-007/Lead/Gap02/Record.md) connects each part to its evidence. The [one-page chart](GREEN-007/Lead/Gap02/Observed-gaps.pdf) reports a separate exploratory experiment. The chart and data do not establish the infinite premise. Only the five Lean claims are under consideration for verification in this study.

- Paper contains Paper.typ, References.bib, layout.typ, build.py, requirements.txt, the final PDF, prior drafts and independent Review.md. SourcesReview.md gives the citation audit and search limits.
- Proof contains the Lean sources, claim inventory and comparator project. Reference holds the independent specification, decision and log. Challenge.lean uses unproved targets only. These are isolated from all proof dependencies. Draft text and logs retain rejected attempts outside Proof. Reproduction.md and review.log cover the two recorded runs in Runs/run-mp84we_y and Runs/run-l34c4pmf at archive root.
- GREEN-007/Correspondence01 holds Study 01 and its proof map. Eight earlier run folders document its imports. The Study 01 baseline files retain their original scope, historical status and relative paths. Study01-index.md is the earlier index. The earlier saved manifest is included for provenance, not as the new archive inventory.
- GREEN-007/Challenges/Weighted01 contains the exploratory proposal, records, pilot and code. Audit.md in Gap02 covers its limitations. Extend contains generation and validation code, the original combined raw table and execution log. Protocol.md fixes the extension test. Pilot and extended summaries are pilot.json and results.json. IndependentData contains a second implementation, log and scope.
- Numerical and phase work, informal derivations in earlier files, checks of competing arguments, and possible research directions are exploratory. Internal links referring to a live workstation, external downloads or other historical packages are context only. Build outputs, executables, caches, intermediate renderings and third-party papers are excluded. The protocol, contribution, records, source and raw data needed for this study are included.

## Reproduce

From the extracted root, check the untouched archive first. Use CPython with assertions enabled. Use a second working copy for commands that create new files. Shell examples omit the optional RTK prefix except for the Windows-to-Linux invocation.

~~~text
python -B -X utf8 integrity.py check .
python -B -X utf8 GREEN-007/Lead/Gap02/check.py
python -B -X utf8 GREEN-007/Lead/Gap02/IndependentData/check.py
~~~

For a fresh Lean verification, follow STANDARD.md with the specified Linux Lean 4.37.0 toolchain, Git and bubblewrap, as a non-root user. In the extracted kit root run the following. Substitute the newly reported run directory for RUN. The original runs used the equivalent WSL command below from Windows.

~~~text
python3 verify.py GREEN-007/Lead/Gap02/Proof
python3 verify.py Runs/RUN/Sources
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py GREEN-007/Lead/Gap02/Proof
~~~

The kit itself is not a packaged Lean installation. Compare the source inventories, full JSON and printed dependencies. An isolated reference may have the five expected specification warnings. A solution must have none.

In a fresh working copy from the root, restore E01 and E02 from byte-identical slices of the single combined table. This avoids shipping the same input three times. Then the earlier report checks, recount, figure and paper can be rerun. With uv installed, the presentation commands below use the original versions. The runner and recount scripts use only their standard libraries.

~~~text
python -B -X utf8 GREEN-007/Lead/Gap02/restore.py
python -B -X utf8 GREEN-007/Correspondence01/check_results.py
cd GREEN-007/Lead/Gap02
python -B -X utf8 recount.py
python -B -X utf8 recount.py Extend/run01/terms.tsv
python -B -X utf8 IndependentData/check.py
uv run --python 3.12 --with reportlab==4.4.9 python chart.py
cd Paper
uv run --python 3.12 --with typst==0.15.2 python build.py
~~~

Compare the JSON values emitted by the two recount commands with pilot.json and results.json respectively. The chart consumes results.json. The two PDFs use deterministic builds. The release runs used offline packages. For independent generation from seeds, use the E02 generator and checker as described in GREEN-007/Experiments/E02/README.md. Compare to the restored E02 bytes before proceeding. From GREEN-007/Lead/Gap02/Extend in Ubuntu with g++ and Bash, run the following after restoring the old input. Use a fresh directory name. This regenerates the new block and checks the entire combined table.

~~~text
bash rebuild.sh confirm
cmp confirm/terms.tsv run01/terms.tsv
~~~

For the exploratory note's additional tests run python -B -X utf8 replay.py newcheck from GREEN-007/Challenges/Weighted01 after restoring the two prefix files. The archive's SHA256SUMS.json covers the untouched extraction only. The companion receipt supplies the ZIP digest and independent archive review.
