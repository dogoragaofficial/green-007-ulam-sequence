# GREEN-007 | Correspondence01 | Enumeration, author draft 0.1

**Exploratory and unverified, 17 December 2026.** Formal Methods Specialist (AI). The three requested proof terms built locally with the exact registered types and passed a fresh default kernel replay. The project still requires independent reference approval, full comparison and independent reproduction. No research or human review status is asserted.

## Results of the author's local checks

| ID | Theorem in `Green007.Proofs` | Exact proposition in `Green007.Obligations` | Direct project dependencies | Local checks |
|---|---|---|---|---|
| E2 | `unbounded` | `unbounded` | V4 | Passed |
| C2 | `valuesToGreedy` | `valuesToGreedy` | V4 | Passed |
| E1 | `greedyExists` | `greedyExists` | E2, V4, C2 | Passed |

All three print exactly `propext`, `Classical.choice` and `Quot.sound`. All supporting arguments are local to the proofs. No additional theorem names or changes to the inventory are proposed.

* [Solution.lean](Solution.lean) contains the three new proofs and their audit directives. SHA-256 `bac2016d95bab1e3081b5d0da0d80bdf1ac5fa54e3a874c74d27ae7fa10767b3`.
* [Construction.lean](Construction.lean) is a byte-for-byte copy of Construction01/Author/Solution.lean with a different filename. Its proof of V4 depends on V1–V3. SHA-256 `4f3b6739b6c47406b73f70fdcc8c973af5094e5561d610f32647daea64a42de0`.
* [Green007.lean](Green007.lean) is the unchanged fixed definition file from Construction01. SHA-256 `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464`.
* [claims.json](claims.json) registers the three new targets. [TargetHashes.json](TargetHashes.json) maps each to its statement and proof, including whole-file and exact line-span SHA-256 digests. The spans begin at the declaration and include the final line ending. They are author-source digests. No independent reference hash is implied.
* [ProofNotes.md](ProofNotes.md) contains the plain-language arguments and paper locators. [Sources.md](Sources.md) records software, inputs and proof dependencies. [Worklog.md](Worklog.md) and Notes preserve decisions, attempts and diagnostics.

## Verification and reproduction

The import path is `Solution → Construction → Green007 → Init`. The construction proof is rebuilt from source. There are no extra Lake packages. Lean 4.37.0 is pinned at commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. All three libraries use warnings as errors.

Repeat the local check with the shared Ubuntu kit from PowerShell.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Correspondence01/Enumeration/Author --exec python3 local_build.py
```

On Linux run `python3 local_build.py` from the extracted Author folder as a regular user with the matching installation under `~/.local/opt/MathVerification/lean-4.37.0-linux/bin`. The [author script](local_build.py) checks [the input hashes](pins.json), the Lead's basis digests for the definitions, map and construction, the claim lists and the three explicit statement types. It saves a new snapshot, stages into an empty working directory and copies Notes/TypeAudit.lean.txt as TypeAudit.lean. This audit checks all seven imported and new types and collects their axiom dependencies separately from the build. No independent reference is imported. The actual staged commands are

```sh
lean --version
lake --version
lake build Solution
lake env lean -DwarningAsError=true TypeAudit.lean
lake env leanchecker -v --fresh Solution
```

The [recorded run](Runs/author-yc6lfd8x/summary.json) finished at 10:43:28 UTC on 17 December 2026. All five commands exited zero and stderr was empty. To regenerate the byte-span index for the archived run, run `python3 target_hashes.py`. The script reads the recorded source files and confirms their hashes against the current ones.

* [Commands and times](Runs/author-yc6lfd8x/commands.json) and [environment with executable digests](Runs/author-yc6lfd8x/environment.json)
* [Clean build](Runs/author-yc6lfd8x/build.out) and [type and axiom checks](Runs/author-yc6lfd8x/audit.out)
* [Claim types](Runs/author-yc6lfd8x/claim-types.json), [transitive axioms](Runs/author-yc6lfd8x/axioms.json) and [kernel replay](Runs/author-yc6lfd8x/replay.out)

## Remaining scope

No local proof gap remains for E2, C2 or E1 in these fixed types. The converse C1 is a separate target. These files supply no density, convergence or Fourier result. The independent reference, sandboxed six-checker comparison, independent reproduction and paper process under the team standard are still separate requirements. The archive is a preliminary author handoff only.
