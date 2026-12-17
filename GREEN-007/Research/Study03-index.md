# GREEN-007 | Study 03 · Pairs missing from the Ulam sequence

17 December 2026. This is a partial study of the classical sequence U(1,2). The density and Fourier questions remain open in this project. The receipt accompanying this ZIP records the release decision. No human peer review, priority claim or external submission.

## Read the paper

- [Five-page research paper](GREEN-007/Lead/Gap03/Paper/Paper.pdf)
- [Editable text](GREEN-007/Lead/Gap03/Paper/Paper.typ) and [bibliography](GREEN-007/Lead/Gap03/Paper/References.bib)
- [Research log, decisions, claim map and qualifications](GREEN-007/Lead/Gap03/Record.md)
- [Source register, access dates and search limits](GREEN-007/Lead/Gap03/SourcesReview.md)
- [Independent AI manuscript assessment](GREEN-007/Lead/Gap03/Paper/Review.md)

## Locate the evidence

Inside GREEN-007/Lead/Gap03 the frozen brief and two claims.json files set the scope. Only F0–F13 are presented for this study. F8 and F9 give good probes for each qualifying gap. F2 and F3 express the sum and uniqueness properties of the resulting ordered pairs. The exact thresholds of F11 and F12 only concern the covering argument.

| Scope | Lean project | Independently approved reference | Review | Runs under Runs/ |
|---|---|---|---|---|
| F0–F9 | Proof | Reference/Approval.md | Reproduction.md | run-jeurv77l, run-0e15k81g |
| F10–F13 | Bounds | BoundReference/Approval.md | BoundReproduction.md | run-z_syrydx, run-lvx4mkxr |

The Challenge files are specifications with intentional admissions. No proof imports them. Drafts and exploratory scripts are outside the two proof projects. Runs contain frozen copies, source hashes and raw evidence. The two authors' development folders TwoWork and FourWork preserve earlier proof attempts and checks. Their logs may refer to temporary local modules. Use the approved proof projects for verification.

GREEN-007/Architect/GapForcing01 holds the original exploratory note and diagnostics. Read [the correction](GREEN-007/Lead/Gap03/Data/Review.md) before interpreting audit.json. Data/run01/corrected.json supersedes the shifted-source attribution only. See Math/Audit.md for the informal mathematical challenge. No counts from that survey are formal results.

Study02-index.md and Study01-index.md lead to the two earlier scopes, their raw materials and the ten earlier proof runs. The combined table is GREEN-007/Lead/Gap02/Extend/run01/terms.tsv. The older manifests document the original snapshots. The file SHA256SUMS.json in the root covers this package. The earlier parent-project documents retain their historical assessments. For Study 03 use Brief.md, Record.md and the companion receipt. Third-party articles, software installations, temporary author scaffolding, binaries, caches and preview PNGs are excluded. External sources are linked, and all manuscript graphics are native typesetting. Earlier internal or workstation links may point outside this snapshot.

## Reproduce from a fresh extraction

Keep one unchanged extraction. Check it with CPython 3.13 with assertions enabled. Use a second copy for commands that create files. Paths below start at the archive root.

~~~text
python -B -X utf8 integrity.py check .
python -B -X utf8 GREEN-007/Lead/Gap03/check.py
python -B -X utf8 GREEN-007/Lead/Gap02/check.py
~~~

The report readers compare saved evidence. To run Lean again use a Linux installation as in STANDARD.md, with the pinned Lean release, Python, Git and bubblewrap. For each of the two new runs below substitute its actual run directory for RUN1 or RUN2. Compare the resulting source inventories and reports. The initial runs used WSL Ubuntu on the same host as the independent reproductions.

~~~text
python3 verify.py GREEN-007/Lead/Gap03/Proof
python3 verify.py Runs/RUN1/Sources
python3 verify.py GREEN-007/Lead/Gap03/Bounds
python3 verify.py Runs/RUN2/Sources
~~~

In GREEN-007/Lead/Gap03/Paper the build includes the bundled fonts. It writes Paper.pdf in the working copy.

~~~text
uv run --python 3.12 --with typst==0.15.2 python build.py
~~~

For the earlier experimental inputs run python -B -X utf8 GREEN-007/Lead/Gap02/restore.py in the working root. See Study02-index.md for exact generation and checks from the seeds. For the exploratory survey, follow GREEN-007/Architect/GapForcing01/Record.md on a disposable working copy. To check the preserved survey independently run the following from GREEN-007/Lead/Gap03/Data with Bash, g++ supporting C++20 and CPython. Name a fresh folder instead of replay if needed.

~~~text
bash check.sh replay
python3 -B -X utf8 check_stats.py
python3 -B -X utf8 correction.py replay/corrected.json
cmp replay/corrected.json run01/corrected.json
~~~

The short finite graph search can be replayed with python -B -X utf8 search.py inside Math. Source certificates in the proofs are checked by Lean regardless of these experiments. package.py is the historical packaging procedure from the live project and earlier sealed archive. It is not required for checking a downloaded copy.
