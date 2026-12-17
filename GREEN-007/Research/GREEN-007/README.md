# GREEN-007 | Working note 01 | 17 December 2026

**Exploratory and unverified as a research contribution.** Read Paper.pdf, then Review.md. This snapshot covers the note only. Neither problem is solved. Two auxiliary proof modules were compared and independently reproduced. No numerical statement in this note has a Lean certificate.

## Package guide

- Paper.typ, References.bib, layout.typ, build.py, requirements.txt. Editable source and build inputs. Snapshots contains the earlier successful layouts, with the same build tools.
- Research.md, Sources.md, Review.md. Dated decisions, questions, claim map, status and lookup instructions. Original article PDFs and screen captures are retained locally and excluded here. Independent provides the initial scope review and translation. Formal contains the exploratory proposal for the main questions, separate from the checked modules. No main problem approval.
- Lead/Proof and Lead/Phase*.md. P1 and P2, exact inventory, separate comparator reference, strict solution, dependency pins and review. Lead/Interim*.md covers the two arguments in the paper. Earlier drafts of the solution and elaboration logs are evidence only.
- Lead/Protocol.md, Extension.md, probe.py, extend.py, whole.py and adjacent results. The table, abstract and first held interval are in probe.json. Crosscheck provides the second implementation and rank control. extension.json records the long test, sensitivity and matched controls. whole.log records the additional band test. depth.js is a separate early pilot, transcribed from an in-memory V8 trial, with the original numerical output. No random seeds.
- Experiments supplies the C++ generator, cross-checks, original run logs and exact terms.tsv used in the extension. Only the inputs and outputs relevant to this note are included. Additional parent-chain experiments and ongoing specialist work remain in the full research directory.
- At the archive root, Runs preserves the two clean runs, including their input snapshots. STANDARD.md, verify.py and integrity.py are the local review protocol and tools. SHA256SUMS.json inventories the remaining files.

## Reproduction

Use an extracted working copy, leaving the preserved original untouched. From its root, on Linux or in Ubuntu under WSL, with Python 3, Git, bubblewrap and Lean 4.37.0 installed at the path specified by verify.py, run as a non-root user. Use the actual new first-run folder in place of RUN below.

```bash
python3 integrity.py check .
python3 verify.py GREEN-007/Lead/Proof
python3 verify.py Runs/RUN/Sources
```

Original inputs were passed to verify.py as GREEN-007/Lead/Proof and Runs/run-8xq1lfay/Sources. The independent output is Runs/run-4h6aegax. Each run must be accepted with the same inventory and foundation list. The specification-only declarations in Challenge.lean have no role in the proof. Only the solution and its checked dependency chain provide proof evidence.

To reproduce the deterministic searches from the copy, use CPython 3.13 (original 3.13.14), standard library only. Retain the supplied CSV and JSON before generating new versions. Cross-platform newlines, metadata and times can change file hashes. Compare numerical values separately.

```bash
cd GREEN-007/Lead
python3 -B probe.py
cd Crosscheck
python3 -B sweep.py > independent.json
python3 -B compare.py
cd ..
python3 -B extend.py ../Experiments/run01/terms.tsv
python3 -B whole.py ../Experiments/run01/terms.tsv
```

For a new extended input, run the following in GREEN-007/Experiments on Linux with g++ supporting C++20, Bash, GNU coreutils and Python 3. The second script includes a separate integer convolution check. Compare the generated data to the saved input.

```bash
bash generate.sh replay
bash check.sh replay
cmp run01/terms.tsv replay/terms.tsv
```

From GREEN-007, rebuild the note with the pinned Python binding and bundled fonts. The original build used CPython 3.12.14 and the offline uv package cache.

```bash
uv run --python 3.12 --with typst==0.15.2 python build.py
pdftoppm -scale-to 910 -png Paper.pdf page
```

The packet has no external data requirement for the numerical rerun. A successful hash check concerns file integrity only. No script grants a research or peer-review status.
