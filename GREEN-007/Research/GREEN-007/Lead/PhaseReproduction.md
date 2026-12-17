# Independent reproduction of two auxiliary residue theorems

**17 December 2026, 11:21 CET (Europe/Stockholm)**  
Internal reviewer and signatory: independent AI reference author and reproducer for the two phase targets. I did not write the solution. I finalized the reference and reported its hash before reading the proof.

**Statement review passes.** Both declarations match the precise inventory in the two saved snapshots. See `PhaseStatementReview.md` for the translation audit.  
**Proof reproduction passes.** Both saved reports show sandboxed acceptance of these two declarations. No unresolved discrepancy in the reviewed proof chain. Project completion remains withheld. The scope limits below are essential.

## Procedure and provenance

All evidence paths below start at the shared `MathVerification` directory. I inspected `verify.py`, the seven inputs under `Runs/run-8xq1lfay/Sources` and the initial report. At 11:20 CET I invoked this command directly on the saved snapshot.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-8xq1lfay/Sources
```

The runner used a fresh temporary source copy, a non-root Linux process, and the pinned Linux toolchain for `lake comparator --paranoid --json`. Its exit code was 0. I read the resulting report separately. The two directories preserve `Sources/`, `lean-version.txt`, `source-sha256.json`, `report.json` and an empty `stderr.txt` each. No input changed. The first run's command history was outside this review.

| Evidence | Path | SHA-256 |
|---|---|---|
| Initial acceptance | `Runs/run-8xq1lfay/report.json` | `6d6c27c8cb58b06b577e0a740260e8bcfe04e45fe738fb6e82ef9490259a779b` |
| Independent acceptance | `Runs/run-4h6aegax/report.json` | `059e8c366af89dc752eb4eb73c8a7b2523f2b02895316bf149926ee288275ca0` |
| Both inventories | `source-sha256.json` | `562a5d7437c7b0edb902a2e92d92489e516ec3e93cdb2682728f94a7e8036d27` |
| Both toolchain records | `lean-version.txt` | `aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986` |
| Local runner used for reproduction | `verify.py` | `0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc` |
| Prior scope record | `GREEN-007/Lead/PhaseStatementReview.md` | `c29feb04bd830f793031f00400d9dc253a875fb89c66f6c9f3b6a84969e1e86e` |

I recomputed all seven SHA-256 values from raw bytes using Python's `hashlib`. Both source directories agreed exactly with both inventories and with the corresponding seven working files at 11:20:46 CET. The initial attempt to list files with `rtk ls` encountered a missing executable. Python's directory listing replaced it. The initial Windows text display failed on a Unicode inequality, so I repeated the inspection with `rtk proxy python -X utf8`. Neither issue affected the verifier. These commands repeat the comparison from the same directory.

```powershell
rtk proxy python -X utf8 -c "from pathlib import Path; import hashlib,json; a,b=map(Path,['Runs/run-8xq1lfay','Runs/run-4h6aegax']); sha=lambda x: hashlib.sha256(x.read_bytes()).hexdigest(); files=lambda y:{v.name:sha(v) for v in (y/'Sources').iterdir()}; print(files(a)==files(b)==json.loads((a/'source-sha256.json').read_text())==json.loads((b/'source-sha256.json').read_text()),(a/'lean-version.txt').read_bytes()==(b/'lean-version.txt').read_bytes()); [print(x,sha(x)) for run in (a,b) for x in run.iterdir() if x.is_file()]"
```

## Audit of statements and proof dependencies

Both versions identify Lean 4.37.0 on x86_64 Linux at commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. Both modules import only `Init`. No external package, custom mathematical definition or local instance was supplied. The seven inputs include an ordinary two-library Lake configuration with solution warnings treated as errors. The source hashes of the proof and isolated target are respectively `114131e4ca457cbcc5e56c8bd92028875b81aa7bf992c2fe908a0dc3b0e1623c` and `992bd9c03e2718b14b4986921c2c719cfef5897eec41b9c6d6120a0d6a43efa5`.

1. **Green007.phaseSplit** matches reference lines 6–16 and solution lines 6–13. The proof on lines 14–24 rewrites with `Nat.add_mul` and `Nat.add_mod`. It distinguishes the sum of the two residues below the modulus from the complementary case. The first branch uses `Nat.mod_eq_of_lt`. The second proves the subtraction bounds before using `Nat.mod_eq_sub_mod` and `Nat.mod_eq_of_lt`. The arithmetic tactic `omega` supplies checked terms for the remaining bounds and equalities. The statement retains all three denominator hypotheses. No stronger theorem with fewer assumptions is included in this verdict.
2. **Green007.interiorPairs** matches reference lines 19–27 and solution lines 26–32. Lines 33–43 preserve the whole original conjunction. When the smaller addend exceeds the cutoff, the proof uses the strict ordering, sum and upper bound to apply the window to each addend. The strict interior assumptions and scale bounds discharge the closed window for the sum directly, without assuming membership of the sum. The preceding theorem then yields two alternatives incompatible with that strict interior. In the reverse implication the first conjunct suffices. The construction permits equality at the cutoff and requires no existence of a pair.

No solution dependency imports the reference. The two expected reference warnings identify the isolated `sorry` bodies. The solution contains no admission, unchecked computation or added axiom. Both `#print axioms` lines agree in both reports.

| Exact declaration | Actual transitive axioms |
|---|---|
| `Green007.phaseSplit` | `propext`, `Classical.choice`, `Quot.sound` |
| `Green007.interiorPairs` | `propext`, `Classical.choice`, `Quot.sound` |

## Report reconciliation and limits

Both JSON reports identify the same modules, the two names in the same order, the same axiom policy, and no user definitions for separate comparison. Dependency resolution, both builds, both exports, statement comparison and axiom checks all succeeded. Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron each returned success on each run. Solution warnings were absent. The two reports differ in build times and runtime statistics. The checker-specific declaration counts agree across runs. No checker reported rejection or a skipped check.

This is internal proof evidence for two conditional propositions about natural residues. It certifies no experiment, Ulam-specific window, limiting rotation, density, Fourier explanation, originality or broader claim. The audit does not cover the paper, its sources, final archive, or their independent reconciliation. Those checks remain open for release. No human peer review is represented. Any change to proof inputs or scope requires fresh review and verification.
