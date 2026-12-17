# GREEN-007 | Complete research record

17 December 2026. Start with **01 - The Ulam sequence.pdf** in the enclosing folder, then use **02 - Research index.html** to search the notebook and follow claims to the evidence. The first five pages are an editorial guide to earlier work. The original seven documents follow, with their own pagination. This edition adds no mathematical claim.

## Scope of the record

The original target is [Green's problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5), assigned from [GREEN-007](https://www.unsolvedmath.com/problems/GREEN-007). The [project record](GREEN-007/Research.md) and [decision log](GREEN-007/Review.md) preserve dated entries. Read later assessments alongside the initial notes. The project asks whether the fraction of all integers through N belonging to U(1,2) tends to a positive limit, and how the selection rule produces the observed Fourier bias. The lower bound is an intermediate goal.

| Document | Scope | Reading copy | Evidence |
|---|---|---:|---|
| [Working note 01](GREEN-007/Paper.pdf) | Two mechanically checked conditional statements, interim manuscript only | 6–9 | [Phase checks](GREEN-007/Lead/PhaseReproduction.md) and [recheck](GREEN-007/Lead/InterimRecheck.md) |
| [Study 01](GREEN-007/Correspondence01/Paper01/Paper.pdf) | 15 declarations on construction, enumeration, indexing and counting | 10–13 | [Record](GREEN-007/Correspondence01/Record.md) and [decision](GREEN-007/Correspondence01/Decision01.md) |
| [Study 02](GREEN-007/Lead/Gap02/Paper/Paper.pdf) | 5 declarations on gap estimates, including two sufficient tests | 14–17 | [Record](GREEN-007/Lead/Gap02/Record.md) and [decision](GREEN-007/Lead/Gap02/Decision.md) |
| [Study 03](GREEN-007/Lead/Gap03/Paper/Paper.pdf) | 14 declarations on pairs and explicit thresholds | 18–22 | [Record](GREEN-007/Lead/Gap03/Record.md) and [decision](GREEN-007/Lead/Gap03/Decision.md) |
| [Study 04](GREEN-007/Lead/Gap04/Paper/Paper.pdf) | 14 declarations on long gaps and conditional persistence | 23–28 | [Record](GREEN-007/Lead/Gap04/Record.md) and [decision](GREEN-007/Lead/Gap04/Decision.md) |
| [Observed gaps](GREEN-007/Lead/Gap02/Observed-gaps.pdf) | Finite data supplement | 29 | [Independent recount](GREEN-007/Lead/Gap02/IndependentData/Review.md) |
| [Literature audit](GREEN-007/Literature/Audit.pdf) | Historical source assessment | 30–37 | [Search log](GREEN-007/Literature/Search.md) and [sources](GREEN-007/Literature/Sources.md) |

The reported status for the 48 declarations is **Lean-verified, awaiting human peer review**. Independent reproduction and review here refer to separate AI work on the same host with the same pinned tools. No external mathematician's approval has been recorded. No novelty or priority claim. An implication leaves its hypotheses to be established. The two phase statements outside the four studies are not included in 48.

### What remains open

Study 02 supplies sufficient bounds on counts or total excess length, with the required uniformity over late blocks. Study 04 shows what would be necessary if positive lower density failed. It does not exclude that configuration. The empirical frequency tests do not establish an infinite distribution law. No Study 05 paper has been released.

Read [the shift correction](GREEN-007/Lead/Gap03/Data/Review.md) with the original survey. In S1 of Study 04 read the inventory shorthand as **up to two active linked shifts**, with at most one exception. In the latest follow-ups, [selection](GREEN-007/Experiments/Reuse01/Findings.md) and [availability](GREEN-007/Architect/Reuse01/Reuse.md) answer different questions. Their recorded computations concern a bounded prefix. The latter's P1 and P2 labels refer to proposals about reuse, distinct from the working note's phase statements.

## Checking the archive

Use a fresh extraction. Python 3.13 with assertions enabled was used for checking the recorded evidence. From the enclosing folder, which contains Edition and Research, run

~~~text
python -B -X utf8 Edition/check.py
~~~

This checks the full outer inventory, the research inventory, the 20 historical file sets, all ten pairs of saved proof reports and the links in the new offline index. It reads recorded evidence. It does not run Lean. An inventory kept alongside files detects ordinary corruption. It is not a digital signature from an external party.

For the study-specific report readers, change into Research and run

~~~text
python -B -X utf8 integrity.py check .
python -B -X utf8 GREEN-007/Correspondence01/check_results.py
python -B -X utf8 GREEN-007/Lead/Gap02/check.py
python -B -X utf8 GREEN-007/Lead/Gap03/check.py
python -B -X utf8 GREEN-007/Lead/Gap04/check.py
~~~

### Running Lean again

Use a separate working copy. See [the standard](STANDARD.md) for the exact Linux Lean 4.37.0 toolchain path, dependencies and sandbox. Start in Research as an ordinary non-root Linux user with Git, bubblewrap and Python 3. Use a project below in place of PROJECT. For reproduction point the second invocation to the newly emitted run directory in place of RUN. The preserved runs and their raw reports are indexed in [the claim register](../Edition/Claim-register.tsv). Compare the source inventories, all kernel reports and the axiom output. The verifier uses the bundled comparator with the paranoid flag.

~~~text
python3 verify.py PROJECT
python3 verify.py Runs/RUN/Sources
~~~

| Group | PROJECT |
|---|---|
| Interim phase claims | GREEN-007/Lead/Proof |
| 01 construction | GREEN-007/Construction01/Compare01 |
| 01 enumeration | GREEN-007/Correspondence01/Enumeration/Compare01 |
| 01 indexing | GREEN-007/Correspondence01/Indexing/Compare01 |
| 01 counting | GREEN-007/Correspondence01/Counting/Compare01 |
| 02 | GREEN-007/Lead/Gap02/Proof |
| 03 pairs | GREEN-007/Lead/Gap03/Proof |
| 03 bounds | GREEN-007/Lead/Gap03/Bounds |
| 04 offsets | GREEN-007/Lead/Gap04/Proof |
| 04 persistence | GREEN-007/Lead/Gap04/Density |

Challenge.lean files are isolated comparator specifications with intentional admissions. They are never proof dependencies. Earlier development drafts, incomplete inventories and failed checks remain for transparency. Do not treat other folders as approved proof submissions.

### Rebuilding the PDF and index

Work on a copy. All original manuscripts have their editable Typst source, bibliography, setup and build script beside the original PDF. From the relevant manuscript folder use

~~~text
uv run --python 3.12 --with typst==0.15.2 python build.py
~~~

For the combined reading copy and the offline index, change to the enclosing collection folder. The PDF builder preserves the original 32 page content streams and restores the citation links. The five guide pages are created by Edition/reader.py. The register reads the original inventories and adds the S1 clarification above. The guide proofread and identities are in [Guide-review.md](../Edition/Guide-review.md).

~~~text
uv run --python 3.12 --with pypdf==6.14.2 --with reportlab==4.4.9 --with pillow==12.1.1 --with charset-normalizer==3.4.4 python -B -X utf8 Edition/reader.py
python -B -X utf8 Edition/index.py
~~~

### Experiments and historical versions

The E01, E02 and longer term tables are all present. The original data-generation commands, parameters, logs and limits are in [Experiments](GREEN-007/Experiments/README.md), [E02](GREEN-007/Experiments/E02/README.md), [the extension](GREEN-007/Lead/Gap02/Extend/README.md), [Study 03](Study03-index.md) and [Study 04](Study04-index.md). Use the Study 04 index for the combined-tree follow-up commands. If a standalone experiment assumes an inputs folder or an exact manifest, restore its historical snapshot as described below. Keep the originals unchanged.

The four study indexes preserve the instructions for their historical layouts. Current copies of Research.md and Review.md supersede earlier status notes. The corrected Study 03 package is study-03b. The earlier study-03 release is preserved for audit only. [Packaging history](GREEN-007/Lead/Gap03/Packaging.md) explains the missing draft and reconstruction. The files in History include the original receipts and post-sealing reviews.

The collection stores all the member contents of 20 earlier ZIPs as ordinary files, with shared content referenced wherever possible. Edition/Snapshots.json stores original names and SHA-256 digests, including the original ZIP digests. To list the keys and restore a historical folder with the same relative names and bytes, run the following from the enclosing collection folder. The destination must be a new directory outside the collection.

~~~text
python -B -X utf8 Edition/check.py list
python -B -X utf8 Edition/check.py restore study-04 ../Recovered-04
~~~

This recreates the extracted files, without attempting to recreate ZIP metadata or a byte-identical compressed container. Old ZIP digests identify those historical downloads only. The new outer SHA256SUMS.json covers the current collection except itself. The Research inventory covers its own subtree.

### Boundaries

This is a compilation of the team's research on GREEN-007 through 17 December 2026. It preserves current and superseded materials. No new literature search, mathematical result, external submission or human review is implied. Third-party articles and external data pages are cited via the source registers. Full third-party texts, compiled binaries, software installations, temporary caches and preview renderings are excluded. Some historical records mention workstation paths, original environments or external downloads. The new offline index supplies local links to the retained files. Rebuilding with dependencies not already installed may require internet access.
