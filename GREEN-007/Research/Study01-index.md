# GREEN-007 | Study 01 | December 17, 2026

**Start with GREEN-007/Correspondence01/Paper01/Paper.pdf.** This package covers the formal construction and count for U(1,2). The principal density and Fourier questions remain open in this investigation. Internal AI review only. No human peer review. The separate receipt identifies the sealed archive and its review status.

## Evidence index

1. GREEN-007/Correspondence01/Record.md maps the 15 statements to source, proof, manuscript, first run and independent run. The same directory contains the earlier brief, inventory at registration, staging scripts, results.log and review history. Treat earlier draft statuses as time-specific.
2. GREEN-007/Construction01, GREEN-007/Correspondence01/Enumeration, Indexing and Counting contain four independent project folders named Compare01. Each includes the approved isolated comparator targets, complete submitted solutions and vetted definitions. The project claims.json files are the authoritative lists of theorem names. Every project has its own Reproduction01.md. Runs contains all eight pristine snapshots and reports. The proof sources do not depend on the unproved reference bodies.
3. GREEN-007/Independent and Formal preserve the initial translations, proposed targets, objections and responses. See the separate Enumeration reference approval under Independent. The initial density targets are unproved. GREEN-007/Correspondence01/Analysis has no released proof.
4. GREEN-007/Correspondence01/Paper01 contains the editable source, bibliography, pinned typesetting dependency, dated manuscript assessment and prior drafts. Sources in the parent project record and the literature audit cover background and search limits. Third-party articles are linked rather than redistributed. The matching brief is preserved as BriefAtApproval.md. Older records also refer to the first phase note and earlier project-wide snapshots distributed separately.
5. The exploratory annex starts at GREEN-007/Lead/Gap01/Record.md. Literature/Audit.pdf and its sources, dated objections under Challenges, working proposals under Architect and the E02 experiments are outside the 15 checked claims. E02 includes its raw tab-separated data, all selection and provenance records, code and instructions. Its leading rows duplicate E01 exactly. The standalone E01 files and first phase note are in the earlier release. The prior P1 statement is supplied as context only. Earlier author scripts may require the original workspace structure. The verification commands below use the included snapshots directly.

## Reproduce from a working copy

Extract to a short path. Keep a pristine copy. The top-level directory contains verify.py, integrity.py, STANDARD.md, Runs and GREEN-007. Use Python 3 with UTF-8. These checks do not require the Lean installation.

    python -X utf8 -B integrity.py check .
    python -X utf8 -B GREEN-007/Correspondence01/check_results.py
    python -X utf8 -B GREEN-007/Lead/Gap01/check.py

For the PDF, in GREEN-007/Correspondence01/Paper01 use Python 3.12 and the pinned dependency. The working version used uv with the package already cached. Poppler renders previews.

    uv run --python 3.12 --with typst==0.15.2 python build.py
    pdftoppm -scale-to 1070 -png Paper.pdf page

To repeat the sandbox, work from the extraction root as a non-root Linux user with the exact Lean 4.37.0 binary, bundled comparator, Git, bubblewrap and Python 3. See STANDARD.md for the binary directory and how to invoke from Windows using WSL. The first runs used each Compare01 directory as input. Each independent rerun used the corresponding first snapshot. To reproduce the latter use these commands.

    python3 verify.py Runs/run-24g633o0/Sources
    python3 verify.py Runs/run-6qg8grkk/Sources
    python3 verify.py Runs/run-jwor1vpk/Sources
    python3 verify.py Runs/run-t_f6uqcn/Sources

For each new run compare source-sha256.json with the corresponding archived inventory. Require all steps and all six checkers to pass and inspect #print axioms in the build output. Variable timing and profiling information need not match. verify.py creates new Runs directories, so perform integrity checks on an untouched extraction. The full file manifest excludes only itself. Compare to the separate receipt to detect change to the inventory.

This archive deliberately excludes installed toolchains, compiled artifacts, remote article files, local caches, duplicate nested ZIPs and unrelated working directories. A historical log may refer to a temporary path or a superseded copy. Installation and fresh build commands are given above.
