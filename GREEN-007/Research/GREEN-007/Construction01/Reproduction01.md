# GREEN-007 Construction01 | Independent proof reproduction 01

**Pass for the separate proof and reproduction checks on V1–V4 only.** Internal AI review, 17 December 2026, Europe/Stockholm. I did not write the author proof, the frozen challenge or the first comparison. I inspected the first report before rerunning. This is a separate clean build on the same host and pinned toolchain. It is not a blind experiment, human review or a release decision. Keep the contribution exploratory pending all remaining project checks.

## Scope and input audit

I read the project brief in `../Research.md`, `Scope.md`, V1–V4 of `TargetMap.json`, the registered `claims.json`, the full Lean sources, `Reference/Assessment.md`, `Author/ProofNotes.md` and `Author/Sources.md`. The policy and procedure are in `../../STANDARD.md`, `../../PaperTemplate/README.md`, `../../PaperTemplate/Review.md` and `../../verify.py`. The statement reviewer signed at 11:38:27 CET, prior to the first comparator snapshot at 11:38:44. The author's earlier local build is distinct from these two runs.

Using SHA-256 over raw bytes, I matched all four reviewed hashes in the assessment to the local reference, definitions, inventory and target map. I checked the definition file against `../Formal/Spec/Green007.lean`. I checked the author pins, the staged proof and the source of the first comparison. `Compare01` and the two run snapshots have the same eight source files and bytes. The Lake TOML in the comparison adds only the Challenge library to the author's TOML. The earlier file `Construction01/source-sha256.json` covers the definition project. For these proofs use the inventories under `Runs` below.

The reference and solution each import only `Green007`, which imports only `Init`. No project package dependencies, imported proof objects, custom axioms, native decisions, disabled checks or unfinished proof steps occur in the proof sources. The four reference bodies are isolated specifications. All four `sorry` warnings refer to `Challenge.lean` lines 8, 10, 12 and 14. The definition and solution libraries treat warnings as errors and have none. The Lean pin and executable revision agree. The empty package list and the explicit runner pin are material because the manifest alone has `fixedToolchain: false`.

The comparator uses the four names below in order. Their exact types are `Green007.Obligations.<same suffix>`, without added hypotheses. The report has `definition_names: null`, with no separately listed definition targets. Both declarations for each target reference exactly the same named proposition in the byte-identical reviewed shared module. I inspected those bodies and the definitions they use directly. There is no independent comparator verdict on arbitrary other definitions.

## Draft and formal proof correspondence

The source locations are in `Green007.lean` (target) and `Solution.lean` (proof). The axiom column transcribes both solution builds and agrees with the separate author record in `Author/Runs/author-728kagh4/axioms.json`.

| ID | Theorem | Target | Proof | Actual axioms |
|---|---|---|---|---|
| V1 | `Green007.Proofs.tableSize` | 99–100 | 7–11 | `propext` |
| V2 | `Green007.Proofs.prefixStable` | 102–103 | 14–24 | `propext`, `Classical.choice`, `Quot.sound` |
| V3 | `Green007.Proofs.oneRepresentation` | 105–106 | 27–62 | `propext`, `Classical.choice`, `Quot.sound` |
| V4 | `Green007.Proofs.valueRule` | 108–109 | 65–94 | `propext`, `Classical.choice`, `Quot.sound` |

- **V1.** Every natural N is included. The initial false bit makes one entry at N = 0. Induction uses exactly one push and its size law for the step. The result counts entries, including zero.
- **V2.** For all natural N and x with x ≤ N, lookup at stage N equals the diagonal Boolean `ulam x`. Induction on the inequality starts at equality. V1 puts the old index strictly below the push index. The optional lookup is preserved, then the same false default applies. Both endpoints are covered, with no assertion outside the table.
- **V3.** For all Boolean membership functions s and naturals x, the count is one iff a unique pair of positive s-members a < b sums to x. The local equivalence `asPair` uses filtering, range membership and natural subtraction in both directions. The local implication `fromPair` identifies b with x − a. A singleton list forces both coordinates, and conversely uniqueness forces all entries to equal the first coordinate of the witness. Filtering a duplicate-free range preserves absence of duplicates. The count of the witness is one and equals list length. Zero, diagonal and reversed copies are excluded even for s 0 true. No table assumption enters.
- **V4.** For every natural x, the bit is true iff x = 1, x = 2 or both x > 2 and `UniqueValueSum ulam x`. At zero the alternatives and the bit are false. At a successor V1 identifies the newly pushed entry. V2 applies to both lookups for each positive candidate smaller summand, and a zero candidate fails its guard regardless of the other lookup. The resulting filter equality gives count equality. V3 and the two seed cases finish the equivalence. There is no prior greedy-enumeration hypothesis.

**Editorial clarification.** In V3 use “the naturals a with a < x, empty for x = 0” in place of “0 through x−1” when preparing the manuscript. The latter is ambiguous at zero if subtraction is read as truncated natural subtraction. The checked term uses `List.mem_range`, so this does not change the proof or target. The author draft is unchanged. Check the final text separately.

I checked the relevant library statements in the pinned local `src/lean/Init` tree. Main locators include `Data/Array/Basic.lean:47`, `Data/Array/Lemmas.lean:204`, `Data/List/Lemmas.lean:151,418,444,1310,1407,1423`, `Data/List/Nat/Range.lean:244,262`, `Data/List/Pairwise.lean:368,395`, `Data/List/Count.lean:357`, `Data/Nat/Basic.lean:976,1002,1136` and `Prelude.lean:2290`. These support the array, list and subtraction steps in the draft. The Lean builds check the instantiated uses.

## Procedure and observations

The first snapshot is `../../Runs/run-24g633o0/Sources`. I read the runner and checked inputs before executing it as a non-root user on Ubuntu 26.04 LTS, x86_64 WSL2, Python 3.14.4, bubblewrap 0.11.1 and Git 2.53.0. Lean 4.37.0 release commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. The first shell read could not run the PowerShell cmdlet Get-Content as an executable. Calling it inside PowerShell resolved that read before any verification. From PowerShell the actual independent rerun command was

~~~powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-24g633o0/Sources
~~~

The runner copied only source inputs into a new temporary directory and invoked `lake comparator --paranoid --json` using the pinned installation. Exit code 0. Separate evidence written at 11:40:08–11:40:12 CET under `../../Runs/run-g4fxot4c`. Both runs have `sandboxed: true`, `judgement: accepted`, successful dependency resolution, both builds, both exports, statement comparison and the transitive axiom check. In each run the six successful kernel judgements were Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron. The two runs agree on the reported counts of 1,880 for lean4lean and 1,883 each for con-leche and con-ron. Other checkers give no count. I make no inference from differences in counting conventions.

I used Python 3 with `pathlib`, `hashlib.sha256`, byte comparisons and parsed JSON, checking all names, the inventory, file types and hashes, source declarations, build logs, axiom lines, success fields and kernel key sets. I recursively compared all JSON values. Only the two build timing logs and the con-leche runtime statistics differ. Both outer stderr files are empty. To recheck the inputs and raw differences from PowerShell, the following commands reproduce the essential comparisons. The final diff is expected to return status 1 for the recorded timing differences.

~~~powershell
$root = '/mnt/c/Users/Mathias/OpenBot/Shared/MathVerification'
rtk proxy wsl.exe -d Ubuntu --cd $root --exec sha256sum verify.py Runs/run-24g633o0/report.json Runs/run-g4fxot4c/report.json
rtk proxy wsl.exe -d Ubuntu --cd $root --exec diff -r GREEN-007/Construction01/Compare01 Runs/run-24g633o0/Sources
rtk proxy wsl.exe -d Ubuntu --cd $root --exec diff -r Runs/run-24g633o0/Sources Runs/run-g4fxot4c/Sources
rtk proxy wsl.exe -d Ubuntu --cd $root --exec diff -u Runs/run-24g633o0/report.json Runs/run-g4fxot4c/report.json
~~~

## SHA-256 evidence

Paths in this block are relative to the MathVerification root. The eight `Sources` rows apply identically to both snapshots and `Compare01`.

~~~text
73c424084ebafbf9ef332438b72b1b33ea690e1cdb07a7022ba2849ce1c057b7  STANDARD.md
0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc  verify.py
b3c84ded19cd0bda30a79d08de1aedd24bebda68066298ee717b51ca7a148950  GREEN-007/Construction01/Reference/Assessment.md
2c715d17306180a8a4cac003adc78a27e28da05d7f914a6c265e45ec80002f57  GREEN-007/Construction01/Scope.md
5a6c8839e0418c6f595e5dc4290759e88007f3ddf7427959fbbd70c055dfd75c  GREEN-007/Construction01/Author/ProofNotes.md
535a356c6d0171ea686a6dafceda22a2039342a03506208bbec02f172856bb38  GREEN-007/Construction01/Author/Sources.md
2b13a9fba6336d7612da6991997b6ec5484b2529bbec9ad9d470b39adce4aa94  GREEN-007/Construction01/TargetMap.json
41ee6dfb6c4e2e91f7d8b88b09d963ccac1cd619da705d1db50521fd5695ed96  GREEN-007/Construction01/Author/pins.json
0850143c4500791e4ab03191774b36d935b12f50548e65f6c88807db474d29b9  GREEN-007/Construction01/Author/Runs/author-728kagh4/axioms.json
6b2fd334e08c6ddc28fd07e37c7c47e7a69663fea04a10f6722c62a989c3f3dd  GREEN-007/Construction01/Author/lakefile.toml
69a486b4eb9699ef2d13aaddbdb617a0bf5b5bce82036f902bd2fd84bc627b28  Runs/run-24g633o0/source-sha256.json
aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986  Runs/run-24g633o0/lean-version.txt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  Runs/run-24g633o0/stderr.txt
48ca26d706a64d73147dfc3c86ff4309adac566d258902a8925d3491c4e23e0f  Runs/run-24g633o0/report.json
69a486b4eb9699ef2d13aaddbdb617a0bf5b5bce82036f902bd2fd84bc627b28  Runs/run-g4fxot4c/source-sha256.json
aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986  Runs/run-g4fxot4c/lean-version.txt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  Runs/run-g4fxot4c/stderr.txt
05034846d67fef3c13117d36c29a19c962b582d225218c27cbaf25e4a4d3e4d7  Runs/run-g4fxot4c/report.json
48047aa8e18f1cea2a0e1517d03a30a28675e002a260960fd0e0fb1afa2b0766  Sources/Challenge.lean
3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464  Sources/Green007.lean
4f3b6739b6c47406b73f70fdcc8c973af5094e5561d610f32647daea64a42de0  Sources/Solution.lean
ff16c2ca225153fd3fffa9d472f0676882703e343f22b0f007cc368a85f70217  Sources/claims.json
c694fc778cc15894c52554ada10156580b742e8f283d21ef3a36b5080b5363f0  Sources/comparator.json
f1ead966e30e09f47ab688abbd0de852e650360e3d961ead7ed671f2b60a0561  Sources/lake-manifest.json
4994fe738b54444f09607440672058f890009b2eebe2505eb0748cc3a1fd6e30  Sources/lakefile.toml
32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e  Sources/lean-toolchain
~~~

## Disposition

No open proof defect found within V1–V4. This review does not certify existence, unboundedness, correspondence with the positive-index greedy sequence, count correspondence, density, Fourier behavior, numerical experiments or originality. It covers the specified draft arguments only. Independent review of the final paper, sources and archive and the lead's release checks remain separate. Changed mathematics, inputs or dependency pins require new verification and review.

Signed electronically by **table_repro**, independent AI proof and reproduction reviewer, 2026-12-17T11:42:11+01:00 (Stockholm). No human peer review asserted.
