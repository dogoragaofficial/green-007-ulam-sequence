# Independent replay record | GREEN-007 | 17 December 2026

**Internal AI review of specifications.** Start with [Specification-Review.md](Specification-Review.md). The revision labels R1, R2, C and D there are local to this second review. All proposed comparison propositions remain unproved. No choice of a theorem polarity or approval of a Challenge.lean is recorded here.

## Evidence and timeline

Times below are Europe/Stockholm (UTC+1). The log reconstructs the reading steps from saved tool outputs. Command records use UTC. All new persistent files are confined to Independent. The first review remains unchanged.

| Time | Input and method | Result |
|---|---|---|
| 11:29 | Compared raw SHA-256 digests with the requested candidate and checked the previous 17-entry source inventory. Read the candidate, map, README, audit file, toolchain pin and Lake configuration. Reinspected Green's complete p. 5 from the matched rendering. | No mismatch. Module imports Init. No external Lake packages. No supplied author scripts or built objects used. |
| 11:30:12 | Copied 13 review inputs byte for byte to Inputs. Checked all five Spec entries against the supplied inventory. | [Inputs.sha256](Inputs.sha256) identifies this exact snapshot. The live log had gained an activity entry since first inspection. Its Fourier paragraph at line 63 was unchanged. |
| 11:31:11–11:32:01 | Ran the independent [driver](recheck.py) in a fresh Ubuntu bubblewrap sandbox with no network. Only the five specification inputs were staged initially in the empty build directory. | Direct strict Lean check, Lake build, printed declarations, dependency audit and default kernel replay exited 0. No warning or stderr. The module and project input hashes were checked again at the end. |
| 11:32 | Read [ordinary output](Run01/audit.out), [expanded output](Run01/expanded.out), [map](Run01/map.json) and [axioms](Run01/axioms.json). Compared one-based and zero-based predicates, endpoint tests, casts, binders and polarity with the brief. | All 34 explicit definitions covered. The later independent inspection script asked Lean for the types of 16 alternatives across 14 map rows. It declared no answer. |
| 11:33:24 | Ran [the separate signature check](signatures.py) with only the two exact Lean sources and [ReviewSignatures.lean](ReviewSignatures.lean) in a second fresh sandbox. | Eight comparison definitions elaborated with no reported axioms. [Output](Signatures01/signatures.out) contains definitions only. The three lines in signatures.err are shell command tracing. No warnings or failures. |
| 11:35:16 | Compared the live brief with Inputs/Research.md. Rechecked the source module, map, README and both previous review inventories. | A later activity log was appended to Research.md. The entire captured brief remains its byte-for-byte prefix at the time checked. No change to the reviewed scope. No previous review artifact changed. |

No failed build, discarded mathematical trial, proof development or computation on Ulam numbers took place in this review. A decision about the mathematical questions cannot be inferred from these command outcomes.

## Identity and provenance

| Item | SHA-256 |
|---|---|
| [Candidate](Inputs/Formal/Spec/Green007.lean) | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| [Target map](Inputs/Formal/TargetMap.json) | `2b13a9fba6336d7612da6991997b6ec5484b2529bbec9ad9d470b39adce4aa94` |
| [Author README](Inputs/Formal/README.md) | `7d4a7b1c6e845da208c8b753a6cbb6af114e9e4b70a6a35f6181ecae7675b91c` |
| [Captured brief](Inputs/Research.md) | `a77acb772d7fa7242edccd4e4e090517e26947dfeb914a3e16da5fff4eddb5f6` |
| Live brief at first inspection | `ed92b899205ce5eccecd46b95c04fd7ab717e46bcc48417807f2329a5a0a7215` |
| Live brief at 11:35:16 | `ec86a5445b2942095673688856401c5a4b44f7beddf09404aa3db5976a72ae0b` |
| [Independent rule](Inputs/IndependentRule.lean) | `57bfb8f170ec8442ba0dc9cadc72f4f480ffa7edacaa3764adb3b32703144d6f` |
| Green PDF | `e06971245914947f152550dee59bbb29fe0e798f0c51b2bc2557f824c2f9a44a` |
| Green p. 5 rendering | `d5890c47167e1aa1699a5266f7d5ade7b8c6589188018c42be6b3297c72620d8` |
| Shared STANDARD.md | `73c424084ebafbf9ef332438b72b1b33ea690e1cdb07a7022ba2849ce1c057b7` |
| Review input inventory | `c9332651dffcca12b4d9e3c8e9b94bec3b78a2298cc7cb521fa053c242845dfb` |
| Supplementary signatures | `0b37214a444e404abe4f2bc47f46d60c14c68d202027eb4caa9545e2f80b445a` |
| Second report | `c8e00dc47c375a85ab5e7c524fc89537136f64f4095f1fcfb27ac8a1d488077e` |

The [previous reading](Inputs/01-Independent-reading.md) records the bibliography and the [previous source inventory](Inputs/01-inputs.sha256) identifies local access copies. G is Ben Green, [100 Open Problems](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5), p. 5, Problem 7 and comments. O is [OEIS A002858](https://oeis.org/A002858), name field, revision 314. S is Stefan Steinerberger, [A Hidden Signal in the Ulam Sequence](https://arxiv.org/pdf/1507.00267v6), arXiv v6, pp. 1–5, including §§2.1–2.3 and 2.5. G, O and S were accessed 17 December 2026. This stage uses the saved source versions only. It does not assess priority, current published status, numerical claims, or the separate P1/P2 work. External source files, other project directories, and the complete toolchain are not redistributed. The earlier reading and source README contain references to files in the original shared tree. The new review files and their evidence are indexed by Manifest.sha256.

## Reproduce the mechanical checks

Use a fresh extraction with Python 3, non-root Ubuntu, bubblewrap and the standard Linux Lean 4.37.0 toolchain installed at `~/.local/opt/MathVerification/lean-4.37.0-linux`. The binaries must match [Run01/run.json](Run01/run.json). The installed commit was `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. The actual invocations from the shared review directory were

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Independent/2026-12-17-Spec-01 --exec python3 -IB recheck.py Run01
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Independent/2026-12-17-Spec-01 --exec python3 -IB signatures.py Signatures01
```

The drivers preserve existing runs. On a new Linux checkout containing the saved evidence, run these from the directory containing this file.

```sh
sha256sum --check Manifest.sha256
python3 -IB recheck.py Repeat01
python3 -IB signatures.py RepeatSignatures01
```

Compare [commands and exits](Run01/commands.json), [replay marker](Run01/replay.out), [printed dependencies](Run01/axioms.json), [the independent inspection input](Run01/Inspect.lean), expanded declarations and [signature inputs and commands](Signatures01/run.json). The main commands inside the first sandbox were

```sh
lean --version
lake --version
lean -DwarningAsError=true Green007.lean
lake build Green007
lake env lean -DwarningAsError=true Audit.lean
lake env leanchecker -v --fresh Green007
lake env lean -DwarningAsError=true Inspect.lean
lean -DwarningAsError=true IndependentRule.lean
```

The replay marker refers to Green007. All 27 definitions outside the following seven had empty reported axiom dependencies. `ratio`, `Converges`, `PositiveNatural`, `positiveNaturalDensity`, `Obligations.naturalImpliesLower`, `Obligations.lowerWithoutLimit` and `Obligations.naturalCriterion` each reported only `propext`, `Classical.choice` and `Quot.sound`. These reports concern **definitions**, not future proofs. The proof comparator and its six checkers require an actual submission and a reviewed reference. Neither was supplied for this stage. This review package is an interim record, not a finished research contribution.
