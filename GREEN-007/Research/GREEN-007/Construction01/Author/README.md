# GREEN-007 | Construction01 | Author draft 0.1

**17 December 2026. Exploratory and unverified.** Formal Methods Specialist (AI). All four proof terms passed the strict local Lean build and fresh default kernel replay. The author's checks provide no independent sign-off. Reference approval, comparison, independent reproduction and the research paper remain outstanding.

## Claim map

The fixed [definitions](Green007.lean) and [claims](claims.json) were copied without changes. [Solution.lean](Solution.lean) imports only Green007. Every target is ascribed the exact proposed named proposition. No extra top-level lemmas or inventory changes are requested.

| ID | Theorem under `Green007.Proofs` | Type under `Green007.Obligations` | Author build | Transitive axioms |
|---|---|---|---|---|
| V1 | `tableSize` | `tableSize` | Passed | `propext` |
| V2 | `prefixStable` | `prefixStable` | Passed | `propext`, `Classical.choice`, `Quot.sound` |
| V3 | `oneRepresentation` | `oneRepresentation` | Passed | `propext`, `Classical.choice`, `Quot.sound` |
| V4 | `valueRule` | `valueRule` | Passed | `propext`, `Classical.choice`, `Quot.sound` |

[ProofNotes.md](ProofNotes.md) gives readable draft arguments with source line ranges, hypotheses and dependencies. [The machine-readable map](Runs/author-728kagh4/claim-types.json) includes the four original claim texts and fully qualified names. [Sources.md](Sources.md) identifies the policy, input provenance and library sources. [Worklog.md](Worklog.md) records the dated process and failed attempts.

These four drafts concern the recursive table and representation test only. They leave the existence and greedy correspondence obligations, density and Fourier questions unresolved.

## Verification and reproduction for the draft

Lean 4.37.0, commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`, Ubuntu in WSL, no additional Lake packages. Both libraries have warnings set to errors. The fresh local build used only the inputs listed in [pins.json](pins.json). The supplied [earlier inventory](Inputs/source-sha256.json) describes the initial specification project. Its unrelated Lake metadata is not the author build metadata.

* Definition SHA-256 `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464`
* Solution SHA-256 `4f3b6739b6c47406b73f70fdcc8c973af5094e5561d610f32647daea64a42de0`
* Claims SHA-256 `ff16c2ca225153fd3fffa9d472f0676882703e343f22b0f007cc368a85f70217`

To repeat the local author checks with the supplied Linux toolchain, run the following command in PowerShell.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Construction01/Author --exec python3 local_build.py
```

From an extracted Author directory on Linux run `python3 local_build.py` as a regular user with the exact kit in `~/.local/opt/MathVerification/lean-4.37.0-linux/bin`. The [script](local_build.py) verifies the eight hashes, checks inventory names, saves a snapshot under a new Runs directory and stages a fresh copy. It copies Notes/TypeAudit.lean.txt as TypeAudit.lean in that copy. The audit imports only Solution, checks the four inferred types with explicit ascriptions, and requests their transitive axioms a second time. No reference module enters this process.

```sh
lean --version
lake --version
lake build Solution
lake env lean -DwarningAsError=true TypeAudit.lean
lake env leanchecker -v --fresh Solution
```

The recorded run [author-728kagh4](Runs/author-728kagh4/summary.json) finished at 10:35:32 UTC on 17 December 2026. All five commands exited zero. All stderr streams were empty.

* [Commands and UTC times](Runs/author-728kagh4/commands.json) and [environment with executable digests](Runs/author-728kagh4/environment.json)
* [Clean build](Runs/author-728kagh4/build.out), [imported type checks](Runs/author-728kagh4/audit.out) and [per-theorem axiom lists](Runs/author-728kagh4/axioms.json)
* [Fresh kernel replay](Runs/author-728kagh4/replay.out) and [source hashes](Runs/author-728kagh4/pins.json)

For integration, the relevant mathematical modules are Green007.lean and Solution.lean. Historical failed drafts in Notes have a .txt suffix to prevent importing them. The Lead should use the separately approved reference, independent comparison metadata and the team runner for any future acceptance. No comparator, secondary proof checker or independent reproduction was run for this preliminary assignment. The author has not assessed the reviewer's work, approved a statement or performed peer review.
