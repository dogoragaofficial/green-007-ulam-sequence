# GREEN-007 | Counting | Reproduction 01

**Independent AI audit, 17 December 2026, Europe/Stockholm.** I found no statement mismatch, omitted target within this batch, or proof defect. The clean reproduction of C1, C3, C4 and C5 passed all six checks. This assessment is confined to the frozen counting inputs. The contribution remains exploratory under STANDARD.md pending final documentation, manuscript review and release checks.

I did not author the counting solution or its specification. I previously reproduced the Indexing batch, one of its dependencies. I had access to the first counting report and used the same host and pinned toolchain for this independent rerun.

## Exact scope

I checked [the approved reference](Reference/Challenge.lean) and [approval record](Reference/Assessment.md) against [the brief](../../Research.md), [inventory](../Inventory.json), [four claims](claims.json), [definitions](../../../Runs/run-t_f6uqcn/Sources/Green007.lean) and [solution](../../../Runs/run-t_f6uqcn/Sources/Solution.lean). The reference imports only Green007. C1 and C3 expand the identically named `Green007.Obligations` propositions. C4 and C5 have explicit list statements. Each target bears the prefix `Green007.Proofs.`.

In each row, u is **any** total function from naturals to naturals satisfying `Greedy u`. The two seeds are 1 and 2 at positive positions 1 and 2. Subsequent terms strictly increase, have a unique pair of indices with `1 ≤ i < j ≤ n`, and leave no eligible sum in the open gap. The value `u 0` is unrestricted. A(N) is the length of the list obtained by filtering offsets j in `List.range N` by `ulam (j+1)`, so it is defined by values.

| Claim and declaration | Challenge | Solution | Exact content |
|---|---|---|---|
| C1 `greedyToValues` | 9 | 6–60 | For every natural x, `ulam x = true ↔ ∃ i, 1 ≤ i ∧ u i = x`. |
| C3 `countCorrespondence` | 11 | 62–105 | For every natural N and every positive i, `i ≤ A N ↔ u i ≤ N`. |
| C4 `indexCard` | 13–15 | 107–119 | For every natural N, some duplicate-free list of length A(N) contains exactly the indices i with `1 ≤ i ∧ u i ≤ N`. |
| C5 `valueCard` | 17–20 | 121–140 | For every natural N, some duplicate-free list of length A(N) contains exactly the x with `1 ≤ x ∧ x ≤ N ∧ ∃ i, 1 ≤ i ∧ u i = x`. |

I checked x = 0 in C1, N = 0 in the other three targets, the inclusive boundary at an attained cutoff, and the absence of an attainment premise for cutoffs in gaps. Index zero is excluded in all four roles. The two list targets choose one list per u and N before testing membership for every natural. Neither prescribes an ordering. C3 places no assumed upper bound on the positive query index.

## Independent proof analysis

1. **C1, range equality.** The proof constructs a local increasing enumeration v. Strong induction on a witness of a nonempty natural predicate gives a least witness. Apply that fact to the table members strictly above each current value, using E2 for nonemptiness. Starting from zero, at each step choose this least larger member. The step gives strict growth and hence `i ≤ v i` by induction. For a table member x there is therefore a least index i with `x ≤ v i`. V4 rules out x = 0, so i is a successor, say k+1. Minimality of i gives `v k < x`, and minimality of the next chosen member gives `v (k+1) ≤ x`. Equality follows. Conversely every positive position was chosen as a table member. C2 now makes v greedy. R1 identifies the supplied greedy function with v at positive indices. This transfers witnesses in both directions. The choice of v at zero imposes no condition on the supplied function.
2. **C3, rank test.** Appending the last offset to the filtered range increments A exactly when n+1 is a member. Induct on the cutoff, keeping all positive indices in the induction hypothesis. At zero the count vanishes, and the seed 1 and strict increase exclude any positive index with value zero. If n+1 is a member, C1 supplies a positive j with `u j = n+1`. The induction hypothesis gives `j > A n`. When j > 1, strict increase puts the preceding term at most n, hence `j-1 ≤ A n`. For j = 1 the latter inequality follows from nonnegativity. Thus `j = A n + 1`. Strict increase, with equality at j, gives the new test for every i. If n+1 is absent, C1 excludes equality with n+1 at every positive index. Both the count and the test then retain their old values.
3. **C4, index count.** Map successor over `List.range (A N)`. Its length is A(N), and successor is injective, so there are no repeated entries. The entries are the positive indices through A(N). C3 supplies both membership directions, using i−1 for the inverse map when i is positive.
4. **C5, value count.** Filter `List.range N` by membership of the offset plus one and map successor. Filtering preserves absence of duplicates, and successor preserves distinctness and the list length. The filtered length is A(N) by definition. For any included offset, C1 supplies a positive index witness for its successor. Conversely a positive attained x at most N gives an offset x−1 in range. C1 makes it pass the filter, and positivity gives `x−1+1 = x`. This proof uses C1 directly.

### Dependency audit

I traced the actual proof directions. Construction proves size and prefix stability, then uses stability and the smaller-summand count equivalence to prove V4 (`valueRule`). In Enumeration, E2 (`unbounded`) uses V4. If there were a largest member and its predecessor, their sum would be unique by maximality of both coordinates, and V4 would put that sum beyond the largest member. The seeds ensure both members exist under the assumed bound. C2 (`valuesToGreedy`) starts from an increasing exact enumeration. Positive summands of a candidate at most the next term occur in the prefix, so strict increase and V4 transfer the unique-pair rule and exclude gaps. Neither E2 nor C2 calls C1. In Indexing, R1 (`uniquePositive`) uses strong induction and the common greedy rule alone.

C1 calls V4, E2, C2 and R1. It reconstructs the witness used in E1 locally to retain its exact range. It does not infer a range statement from E1's existence assertion. E1 (`greedyExists`) is separately proved in Enumeration and supplies nonvacuity. C3 uses C1, C4 uses C3, and C5 uses C1. I found no circular assumption.

The proof imports Enumeration and Indexing. Enumeration imports Construction, which imports Green007. Indexing imports Green007 and IndependentRule. Both definition modules import only Init. No proof imports Challenge. I found no holes, extra axioms, disabled checks or unchecked computations in these proof dependencies. The report lists `definition_names = null`. I checked shared definition identity by inspecting the import chain and comparing exact bytes with the approved modules. I make no claim of a separate comparator test for named definition targets.

## Dated verification record

- **11:45–11:46 CET.** I checked the target approval and all five of its recorded digests. The approval file time was 11:44:42 CET, preceding the first report at 11:45:30. I checked the runner against the previously inspected digest, all twelve original inputs, Lake configuration, the standard and the approved upstream source hashes. The manifest contains no external packages. The TOML sets warnings as errors on every library except the isolated reference. The working Compare01 directory matches the snapshot after excluding local `.lake` build products.
- **11:46 CET.** I invoked the standard runner on the first snapshot. It copied the sources to a fresh temporary tree and ran `lake comparator --paranoid --json` in Ubuntu on WSL. Exit status 0. [First report](../../../Runs/run-t_f6uqcn/report.json) and [reproduction report](../../../Runs/run-hajp18wy/report.json) both show sandboxed acceptance. The reproduction report time was 11:46:41 CET. Both toolchains report Lean 4.37.0, x86_64 Linux release, commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`.
- **11:46–11:47 CET.** I compared the reports, all input bytes and actual axiom declarations. Raw differences are limited to timings, con-leche performance statistics and the order in which Construction and IndependentRule finished building. I rechecked the three batches of imported proofs against both prior runs each. The two copies of each earlier inventory matched, and all six earlier reports showed sandboxed acceptance, target and axiom checks and six successful checkers.
- **Earlier draft discrepancy resolved.** [Draft01](draft01.log) failed on deprecated names for conditional rewrites and incorrect uses of list mapping lemmas. Its provisional output included `sorryAx` for C4 and C5. [Draft02](draft02.lean.txt) supplied the correct conditional rewrites, explicit successor arguments and proofs preserving distinctness. It has a [successful build log](draft02.log) and the exact submitted solution bytes. Neither accepted solution run contains that dependency.

### Results in both counting runs

Dependency resolution, both builds, both exports, statement comparison and transitive axiom checks succeeded. Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron each returned success. The logs show 2,026 declarations checked by lean4lean and 2,029 accepted by each of con-leche and con-ron with `--verified`. The latter two checkers both reported reordering `Nat.mul._f` and `Nat.mul`. Outer stderr files are empty. The only build warnings were the four isolated specification placeholders at Challenge lines 9, 11, 13 and 17. Both solution builds were warning-free.

| Solution line | Actual theorem | Actual printed axiom dependencies |
|---|---|---|
| 144 | `Green007.Proofs.greedyToValues` | `propext`, `Classical.choice`, `Quot.sound` |
| 145 | `Green007.Proofs.countCorrespondence` | `propext`, `Classical.choice`, `Quot.sound` |
| 146 | `Green007.Proofs.indexCard` | `propext`, `Classical.choice`, `Quot.sound` |
| 147 | `Green007.Proofs.valueCard` | `propext`, `Classical.choice`, `Quot.sound` |

Both logs additionally print all eleven earlier theorem axiom sets. `tableSize` uses only `propext`. Each of the other ten lists exactly the three foundations above. Only the four counting names are comparison targets in this run.

### Commands from PowerShell

The first command reproduces the submitted proof. The first diff returns 1 for the recorded raw log differences. The second returns 0. The final command rechecks the eight archived source directories and the imported module identities.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-t_f6uqcn/Sources
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec diff -ru Runs/run-t_f6uqcn Runs/run-hajp18wy
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec diff -rq -x .lake Runs/run-t_f6uqcn/Sources GREEN-007/Correspondence01/Counting/Compare01
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 -c "from pathlib import Path
from hashlib import sha256
import json
def inputs(name):
    run=Path('Runs')/('run-'+name)
    files={p.name:sha256(p.read_bytes()).hexdigest() for p in (run/'Sources').iterdir()}
    assert files==json.loads((run/'source-sha256.json').read_bytes())
    return files
current=inputs('t_f6uqcn')
assert current==inputs('hajp18wy')
for module,first,second in [('Construction','24g633o0','g4fxot4c'),('Enumeration','jwor1vpk','qx1pk45c'),('Indexing','6qg8grkk','yt6m80ga')]:
    earlier=inputs(first)
    assert earlier==inputs(second)
    assert current[module+'.lean']==earlier['Solution.lean']
    for k in ('Green007.lean','IndependentRule.lean','Construction.lean'):
        if k in earlier: assert earlier[k]==current[k]
print('All source and imported module hashes matched')"
```

## Source provenance and SHA-256

For each imported proof file, its bytes matched the earlier `Solution.lean` in the matching working Compare01 directory and both saved runs named below. I checked the earlier reference hashes against the [Construction](../../Construction01/Reference/Assessment.md), [Enumeration](../../Independent/2026-12-17-Enumeration-01/Approval.md) and [Indexing](../Indexing/Reference/Assessment.md) approvals. The shared definition and nested proof files also matched across the relevant runs.

| Imported proof | Earlier run pair | SHA-256 of both earlier source-sha256.json files |
|---|---|---|
| Construction.lean | run-24g633o0 and run-g4fxot4c | `69a486b4eb9699ef2d13aaddbdb617a0bf5b5bce82036f902bd2fd84bc627b28` |
| Enumeration.lean | run-jwor1vpk and run-qx1pk45c | `b3be02ee456bbeddbabe06a73b5d51e3281273e55d259244d82ed5b0edb85fee` |
| Indexing.lean | run-6qg8grkk and run-yt6m80ga | `6445db284481b325e647e3f3b13351c2e4155a9d38de8ec069a7bbadbac57da0` |

The [first counting manifest](../../../Runs/run-t_f6uqcn/source-sha256.json) and [reproduction manifest](../../../Runs/run-hajp18wy/source-sha256.json) are byte-identical. I recomputed SHA-256 on all files in both source directories.

| Input in both snapshots | SHA-256 |
|---|---|
| `Challenge.lean` | `28b9dc9b543e12bd88aa2a5ec0252336b778cc4309c35a39d4e2b762d7d5506e` |
| `Construction.lean` | `4f3b6739b6c47406b73f70fdcc8c973af5094e5561d610f32647daea64a42de0` |
| `Enumeration.lean` | `bac2016d95bab1e3081b5d0da0d80bdf1ac5fa54e3a874c74d27ae7fa10767b3` |
| `Green007.lean` | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| `IndependentRule.lean` | `57bfb8f170ec8442ba0dc9cadc72f4f480ffa7edacaa3764adb3b32703144d6f` |
| `Indexing.lean` | `ba7cf47b9b7ffbb28c7b823ec9f1c26b5274779f7853cb3d06548b6eace75b03` |
| `Solution.lean` | `4b7a56eb9f741c79641cdb15764327d7fe070fa21903154811a4da26b430b88a` |
| `claims.json` | `b08fefdbd9d69ff76043b67a051b588e58e451396a79aee30537455eda0f78e5` |
| `comparator.json` | `2e8863a84b2b835cd132bf7b321d6e08cd5c9f041841b7c94e58acb8d69e279b` |
| `lake-manifest.json` | `a330d7a558ec9064d6d0f27ac0a3dcbd7e1074d30546587bb09fc34c05252213` |
| `lakefile.toml` | `c66818e4e1f2c9deb9858b95638808d5c8e17e8e269ef70c55574de74caaf2a5` |
| `lean-toolchain` | `32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e` |

All paths below are relative to the MathVerification root at audit time. The two counting runs also agree exactly on `lean-version.txt` and `stderr.txt`.

| Evidence | SHA-256 |
|---|---|
| `GREEN-007/Research.md` | `ec86a5445b2942095673688856401c5a4b44f7beddf09404aa3db5976a72ae0b` |
| `STANDARD.md` | `73c424084ebafbf9ef332438b72b1b33ea690e1cdb07a7022ba2849ce1c057b7` |
| `GREEN-007/Correspondence01/Inventory.json` | `10e52808267754ccb71e3eaad3d349508a0c6bf199f19b80a2399ceefa582fe8` |
| `GREEN-007/Correspondence01/Counting/Reference/Assessment.md` | `4490bd17f6ce2ba3431b31b831500adaa600d8a4bb5065f785e5f0d1770317c0` |
| `verify.py` | `0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc` |
| `Runs/run-t_f6uqcn/source-sha256.json` | `0f499bf9bbacbfbaadd8cffb64c81d9ac4eea175d8a2ae88275b27b57f088ec9` |
| `Runs/run-t_f6uqcn/lean-version.txt` | `aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986` |
| `Runs/run-t_f6uqcn/stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `Runs/run-t_f6uqcn/report.json` | `9a03f219aecb33edf9687e0b8b0b4e3178c2ce59b3e951ee3ab188a05d040f86` |
| `Runs/run-hajp18wy/report.json` | `ec28f24e0cfd009b08c4fed0a09a6cc381329d2ad1e29bb0b51f120319684372` |
| `GREEN-007/Correspondence01/Counting/draft01.lean.txt` | `36b1bf4813890ed986501bd6331b8d5310e1d2ba161425286945db061b65f19b` |
| `GREEN-007/Correspondence01/Counting/draft01.log` | `3066f30018638d1faea925402ba31af4437afdbdbc5ef4ea3e782033593fb74c` |
| `GREEN-007/Correspondence01/Counting/draft02.log` | `b898a5cad26900d7a3c1218b74f30c16508afa23221d7581a96bfea4095c1a54` |

**Signed 17 December 2026, index_repro, independent internal AI proof reviewer.** I accept the statement correspondence and proof reproduction of the four counting targets at these exact bytes. They do not resolve either density question or the Fourier question. No novelty, literature, full manuscript, archive or human peer review is asserted here.
