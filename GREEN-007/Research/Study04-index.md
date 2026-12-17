# GREEN-007 | Study 04 · What long Ulam gaps force

17 December 2026. A partial study of the classical Ulam sequence U(1,2). There is no resolution here of positive lower density, convergence or Fourier behavior. The accompanying receipt covers S1–S14 and records the final decision. No human peer review or priority claim. No submission.

## Read the paper

- [Six-page paper](GREEN-007/Lead/Gap04/Paper/Paper.pdf) and [editable Typst source](GREEN-007/Lead/Gap04/Paper/Paper.typ)
- [Bibliography](GREEN-007/Lead/Gap04/Paper/References.bib), [source audit](GREEN-007/Lead/Gap04/SourcesReview.md) and [selection audit](GREEN-007/Lead/Gap04/DensitySources.md)
- [Process, failures, sources and claim-by-claim map](GREEN-007/Lead/Gap04/Record.md)
- [Independent AI assessment of the manuscript](GREEN-007/Lead/Gap04/Paper/Review.md)

## Locate the evidence

Inside GREEN-007/Lead/Gap04, Brief.md contains the original question and the lead record up to this study. Each proof project has claims.json with exact target names and comparator.json. S4 assumes unbounded gaps. S5–S8 treat the bounded case separately. S8 gives no rate in the number requested. S13 assumes failure of positive lower density. The exclusion hypothesis in S14 remains open.

| Targets | Proof project | Prior statement decision | Independent AI audit | Original and repeat under Runs/ |
|---|---|---|---|---|
| S1–S8 | Proof | Reference/Approval.md | Reproduction.md | run-he7ii16a, run-qexmls6r |
| S9–S14 | Density | DensityReference/Approval.md | DensityReproduction.md | run-ng3nbc7c, run-6q65mvka |

Challenge.lean files are isolated comparison targets with intentional admissions. No submitted proof imports them. The .lean.txt drafts, Graph development records, historical statements of work in progress, failed tests and exploratory contributions are retained outside the checked projects. The manuscript directory includes two superseded drafts, each with its complete source and PDF. Paper/Paper.pdf is the reviewed version.

Study03-index.md, Study02-index.md and Study01-index.md lead to earlier records and fourteen earlier proof runs. Their root indexes and manifests have study-specific names to avoid collisions. Earlier project-level records preserve their original dates and verdicts. For the entire current snapshot use the root SHA256SUMS.json. The current receipt follows sealing, so it travels separately. Articles, local software, build caches, binaries and intermediate preview images are excluded. The source registers provide publication links and the paper uses native typesetting. Some historical workstation paths or temporary directories are not portable. The release builder package.py documents assembly from the live tree, the prior ZIP and reviewer-approved hashes. It is not needed to use this archive.

## Independent checks

Extract to a short path. Keep a clean copy. With Python 3.13 and assertions enabled, run from its root.

~~~text
python -B -X utf8 integrity.py check .
python -B -X utf8 GREEN-007/Lead/Gap04/check.py
python -B -X utf8 GREEN-007/Lead/Gap03/check.py
python -B -X utf8 GREEN-007/Lead/Gap02/check.py
~~~

These commands audit recorded reports. To verify the proofs anew use a working copy on Linux with the exact Lean 4.37.0 toolchain, Git, Python and bubblewrap as in STANDARD.md. Replace RUN1 and RUN2 below with the newly issued directory names. Compare the source inventories and raw reports in each pair. The archived independent reproductions used a separate AI reviewer on the same host and pinned software.

~~~text
python3 verify.py GREEN-007/Lead/Gap04/Proof
python3 verify.py Runs/RUN1/Sources
python3 verify.py GREEN-007/Lead/Gap04/Density
python3 verify.py Runs/RUN2/Sources
~~~

To rebuild the paper from GREEN-007/Lead/Gap04/Paper in the working copy use the following command. The exact same command also works inside Draft01 or Draft02. The script writes Paper.pdf with bundled fonts and fails on typesetting warnings.

~~~text
uv run --python 3.12 --with typst==0.15.2 python build.py
~~~

For earlier data replays recover duplicate table prefixes with python -B -X utf8 GREEN-007/Lead/Gap02/restore.py from the archive root in the working copy, then run python -B -X utf8 GREEN-007/Correspondence01/check_results.py. Earlier indexes provide the remaining historical procedures.

## Separate exploratory material

These investigations are unverified. They do not support any inference in the paper. Neither rerunning code nor matching its hashes establishes an infinite mathematical claim.

- [Mathematical proposals on reuse](GREEN-007/Architect/Reuse01/Reuse.md). See the adjacent Record.md and SHA256SUMS. For replay in an expendable working copy use the four scripts in the order diagnostic.py, covers.py, check.py, graph.py with CPython 3.13 from their directory. They write data in place.
- [Selection experiment](GREEN-007/Experiments/Reuse01/Findings.md). See the adjacent Protocol.md, Log.md, Sources.md, References.bib, README.md, code and run/ tables. Its README describes the separate original ZIP. Here standalone.sha256 is the exact manifest from that ZIP. Inputs are shared with earlier work and stored once in the locations listed in inputs.sha256. Do not copy the files or build the original standalone ZIP to use this combined version. Use the default arguments below in a fresh working copy of GREEN-007/Experiments/Reuse01 with Bash, g++ (C++20), Linux CPython and standard utilities. The original commands used Ubuntu on WSL.

~~~bash
set -eu
sha256sum -c inputs.sha256
bash extract.sh replay
bash compare.sh replay
bash audit.sh replay
python3 -B inspect_cases.py replay ../../Lead/Gap02/Extend/run01/terms.tsv > replay/cases.log
for f in run/*.tsv run/*.json; do cmp "$f" "replay/${f##*/}"; done
~~~

The two notes study possible and selected multiplicities respectively. The experiment evaluates each coordinate separately. It cannot certify simultaneous distinctness of both coordinates, behavior beyond its finite range or a bound on total gap lengths.
