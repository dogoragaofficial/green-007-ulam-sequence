# GREEN-007 | Indexing | Reproduction 01

**Independent AI audit, 17 December 2026, Europe/Stockholm.** The exact four targets R1, R2p, R2a and R2b passed a fresh sandboxed comparison. I found no statement mismatch, omitted target within this batch, or proof defect. This is a technical review of the specified snapshot only. The contribution remains exploratory under STANDARD.md pending the full documentation, manuscript review and release checks. No human peer review is claimed.

## Scope and evidence

I did not author the proof or its reference. I independently checked the claims against the strict rule in [the project brief](../../Research.md), the R1 and R2 requests in [the specification review](../../Independent/2026-12-17-Spec-01/Specification-Review.md) and its [proposed signatures](../../Independent/2026-12-17-Spec-01/ReviewSignatures.lean). I compared the actual statements, read the definitions and proof, and repeated the verification from the first run's sources. I used the same local Linux toolchain as the author. This was an independent rerun and proof audit on the same host, with knowledge of the first report. No external literature, priority or final paper review was undertaken.

All four names below have prefix `Green007.Proofs.`. Each function has domain and codomain `Nat`. Write `T u k = u (k + 1)`. The source of record for line numbers is [the frozen Solution](../../../Runs/run-6qg8grkk/Sources/Solution.lean). The four corresponding lines of [Challenge](Reference/Challenge.lean) and the [claims](claims.json) match [the inventory](../Inventory.json). No extra premises, hidden domain changes or new instances occur.

| ID | Name | Challenge | Solution | Checked proposition |
|---|---|---|---|---|
| R2p | `pairShift` | 9–10 | 8–36 | For every u and all naturals n,x, `UniqueIndexSum u n x ↔ OnePair (T u) n x`. |
| R2a | `greedyShift` | 12–13 | 38–71 | For every u, `Greedy u ↔ IsUlam (T u)`. |
| R2b | `exactImage` | 15–16 | 73–81 | For every v, `IsUlam v ↔ ∃ u, Greedy u ∧ T u = v`. |
| R1 | `uniquePositive` | 18–19 | 83–109 | For every u,v satisfying `Greedy` and every natural i with `1 ≤ i`, `u i = v i`. |

**Limit of these claims.** R1 only compares two supplied sequences at positive indices. R2b supplies a representative given an independent sequence. None of these declarations establishes existence of a sequence, `Canonical`, an assertion about the Boolean table or its enumeration and counts, either density property, or a Fourier claim. Existence needs separate evidence before using uniqueness nonvacuously. Index zero of a one-based function remains free. The local name R1 here identifies the uniqueness target in Correspondence01.

## Definition and proof review

[Green007.lean](../../../Runs/run-6qg8grkk/Sources/Green007.lean) lines 35–51 specify strict increase on positive indices, an ordered distinct index pair, unique representation by those indices and exclusion of every strictly intervening unique sum. [IndependentRule.lean](../../../Runs/run-6qg8grkk/Sources/IndependentRule.lean) lines 10–23 use an ordered pair below the prefix length and a least eligible next term. Both use seeds 1, 2. Both count representations by indices, including for a function with repeated values in R2p. Both exclude equal indices and allow only the increasing order of the two indices.

1. **R2p.** In a valid one-based pair both coordinates are positive. Split them into successors `a+1,b+1`. Its bounds reduce to `a < b` and `b < n`, and its sum at u is the sum at `T u` on a,b. In the forward proof, lift any competing pair by adding one to each coordinate. Uniqueness upstairs, injectivity of successor and pair extensionality give equality of the competing pair downstairs. In reverse, lift the witness and lower every competitor, excluding zero by the bounds. Equality of the lowered pairs gives equality of both original coordinates. This works even for n = 0 or 1 and x = 0. No monotonicity assumption enters.
2. **R2a.** Put `n = k + 2`. The current term is `u n` and the proposed term is `u (n+1)`. In the forward direction strict increase and R2p give eligibility. Any smaller eligible candidate would lie strictly between these terms and contradict the gap clause. In reverse the seeds give the first strict comparison and eligibility gives all later adjacent comparisons. Induction on the index inequality yields strict increase throughout the positive domain. R2p transfers the selected representation, and minimality contradicts eligibility of any intervening value. At k = 0 the prefix length is exactly two.
3. **R2b.** For a supplied v satisfying `IsUlam`, take `u i = v (i-1)` with natural subtraction. At every shifted argument `(k+1)-1` reduces to k, so the function equality is reflexive after reduction. R2a supplies greediness. In reverse, substitute the given function equality into R2a. The witness chooses a value at zero without making that value part of the target.
4. **R1.** Strong induction starts from the common seeds. Index zero is ruled out by the lower bound. To compare terms at `n+3`, transfer each pair predicate on the prefix through `n+2` by the induction hypothesis on both valid coordinates. Invalid bounds exclude the pair on both sides. The transferred predicate preserves existence and uniqueness of the pair for every x. Both next terms strictly exceed the same previous term. If either were smaller, its representation would contradict the other sequence's gap clause. Antisymmetry yields equality. This argument uses no assumed existence, uniqueness, nor value-table correspondence.

The proof dependencies between targets are R2p → R2a → R2b. R1 is independent of the other three. Both proof and reference import only the same two definition modules, each of which imports only `Init`. Neither imports the other or the earlier review signatures. No extra axiom, unchecked computation or proof hole appears in the solution chain. The comparator report has `definition_names = null`. It records target-statement comparison, with no separate list of named definition targets. I checked definition identity directly through imports, source inspection and byte comparison of the two shared modules against the approved files.

## Dated verification record

- **11:41–11:42 CET.** I read the standard, template instructions, brief, target records, approved reference, runner and all nine staged inputs. The [approval](Reference/Assessment.md) is dated 17 December and its file time is 11:40:29 CET, before the first report at 11:40:55. All five recorded input digests matched at audit time. The six records in [basis.json](../basis.json) also matched. The working Compare01 directory had one extra directory, `.lake`, containing local build products. Excluding that directory left identical files. Neither source snapshot contains it.
- **11:42 CET.** I ran the command below as a non-root WSL Ubuntu user. It returned 0 and generated [run-yt6m80ga](../../../Runs/run-yt6m80ga/report.json) at 11:42:12. The reviewed runner stages a new temporary tree from the snapshot before launching `lake comparator --paranoid --json`. The pinned release in both runs is Lean 4.37.0 for x86_64 Linux, commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. The Lake manifest has no external packages. The TOML project treats warnings in Solution and both definition modules as errors.
- **11:42–11:43 CET.** I checked both reports, all nine actual file digests per run, the target list against all four scopes, source manifests, configurations, versions, checker outcomes and axiom lines. I also compared the drafts and their build records. The failed [draft01 log](draft01.log) contains two unresolved arithmetic goals and provisional `sorryAx` output. [Draft02](draft02.lean.txt) rewrites both seeds explicitly and derives positivity of the intermediate index by transitivity. Its [build log](draft02.log) is clean. Its bytes equal the checked solution in both runs. I saw no residual dependency on that failed draft.

### Commands and comparison

Run from PowerShell. The first command is the independent reproduction. The next two compare the archived runs and the original staging folder. The first diff returns 1 for the recorded performance differences, the second returns 0.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-6qg8grkk/Sources
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec diff -ru Runs/run-6qg8grkk Runs/run-yt6m80ga
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec diff -rq -x .lake Runs/run-6qg8grkk/Sources GREEN-007/Correspondence01/Indexing/Compare01
```

[First raw report](../../../Runs/run-6qg8grkk/report.json) and [second raw report](../../../Runs/run-yt6m80ga/report.json) both show sandboxed acceptance. Dependency resolution, both builds, both exports, statement comparison and the transitive axiom check succeeded. Both runs show success for Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron. The reported counts are 1,422 declarations for lean4lean and 1,425 each for con-leche and con-ron in each run. Both latter checkers report reordering `Nat.mul._f` and `Nat.mul` and accepting with `--verified`. The only raw differences were timings and con-leche performance statistics. Both outer stderr files are empty.

The four warnings about `sorry` occur only in the isolated Challenge specification, exactly at lines 9, 12, 15 and 18 in both runs. Both solution builds were warning-free. These are the actual `#print axioms` dependencies, reproduced in both build logs.

| Line | Target | Dependencies |
|---|---|---|
| 113 | `Green007.Proofs.pairShift` | `propext`, `Classical.choice`, `Quot.sound` |
| 114 | `Green007.Proofs.greedyShift` | `propext`, `Classical.choice`, `Quot.sound` |
| 115 | `Green007.Proofs.exactImage` | `propext`, `Classical.choice`, `Quot.sound` |
| 116 | `Green007.Proofs.uniquePositive` | `propext`, `Classical.choice`, `Quot.sound` |

### SHA-256, raw bytes

The [first manifest](../../../Runs/run-6qg8grkk/source-sha256.json) and [second manifest](../../../Runs/run-yt6m80ga/source-sha256.json) are byte-identical. I recomputed each digest from actual file bytes.

| Input in both snapshots | SHA-256 |
|---|---|
| `Challenge.lean` | `c2ab2b664a1d25dabc0499f60cdcdae5d8a3b50761e63198ab92232b0a11f873` |
| `Green007.lean` | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| `IndependentRule.lean` | `57bfb8f170ec8442ba0dc9cadc72f4f480ffa7edacaa3764adb3b32703144d6f` |
| `Solution.lean` | `ba7cf47b9b7ffbb28c7b823ec9f1c26b5274779f7853cb3d06548b6eace75b03` |
| `claims.json` | `aa354244dd5fcfdea64051f71096070b84dd20332419426cf4c42331b693d80c` |
| `comparator.json` | `16b544f0c343e32b20780388c281a11def9afc4a5bdca288168f7dbd420dbc4f` |
| `lake-manifest.json` | `fafa486b50848d711c6aa8fbf6b1d03b64ba27c39f10e17d6f995c2817f2e45c` |
| `lakefile.toml` | `2d9313c0d2d1d25bdaeddf3a27d62aa46634bd85d4f1805445f31ec8348ea7f1` |
| `lean-toolchain` | `32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e` |

| Evidence | SHA-256 |
|---|---|
| Research.md at review | `ec86a5445b2942095673688856401c5a4b44f7beddf09404aa3db5976a72ae0b` |
| Correspondence01/Inventory.json at review | `10e52808267754ccb71e3eaad3d349508a0c6bf199f19b80a2399ceefa582fe8` |
| Correspondence01/basis.json | `a9a4b4cb044f0482f418ee0c3f24d693f6fca320376899d41b149463c6955d57` |
| Reference/Assessment.md | `d1cf0d21a3a61cf0431d2c6abf3f998236f6968729a3bf5572950a8a20400b39` |
| verify.py at audit | `0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc` |
| Both source-sha256.json | `6445db284481b325e647e3f3b13351c2e4155a9d38de8ec069a7bbadbac57da0` |
| Both lean-version.txt | `aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986` |
| Both stderr.txt | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| run-6qg8grkk/report.json | `b46629e06de2dc6916f29a3f38a6fd90359e6e3e151323c885eff649c1cce6d6` |
| run-yt6m80ga/report.json | `015984be5d4c3a1d3c4fbf07558827f04ea2a00e422be850740e31db03f835c3` |

**Signed 17 December 2026, index_repro, independent internal AI proof reviewer.** I accept the correspondence and proof reproduction of these four targets on the identified bytes. This sign-off does not extend to an altered proof, new claims, other batches, a manuscript or a release.
