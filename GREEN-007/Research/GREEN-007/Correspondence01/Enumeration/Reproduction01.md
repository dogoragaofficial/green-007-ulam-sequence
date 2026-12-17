# GREEN-007 | Enumeration | Independent proof reproduction 01

**Pass for the E2, C2 and E1 proof and reproduction checks.** Internal AI assessment, 17 December 2026, Europe/Stockholm. The existence proof constructs a witness for both hypotheses of C2. I found no circular dependency or unresolved proof objection. This is a technical review of three targets. Keep the project exploratory pending the full manuscript, evidence and release checks.

## Responsibility and inputs

I did not author the three proofs, their independent reference or the initial comparison. I previously reproduced the V1–V4 construction proof in `../../Construction01/Reproduction01.md`. This was a fresh source build on the same host and pinned toolchain. I read the first report before rerunning. The procedure follows `../../../STANDARD.md` and the proof review checklist under `../../../PaperTemplate`.

I compared the definitions with the brief in `../../Research.md` (lines 7–11, 63), the independent rule specification and the approval record in `../../Independent/2026-12-17-Enumeration-01`. The latter approved the three statements only. The approval file was saved at 11:41:18 CET, before the first comparator snapshot at 11:43:58. I verified every SHA-256 entry in its manifest, including the reference inspection transcript. I matched the live reference, claims, definition and inventory files to the approved snapshots. The brief and independent rule digests matched at inspection. The positive-index convention leaves u(0) free in the statement. The sequence starts with 1 and 2, admits only pairs with 1 ≤ i < j ≤ n and requires strict advance and the least eligible next value.

I matched the three names, registered wording and proposition names against `../Inventory.json`, `claims.json`, the construction target map, `Reference/Challenge.lean`, `Green007.lean` and `Solution.lean`. I checked the author pins, the earlier basis hashes and every proof and target span in `Author/TargetHashes.json`. All nine comparator inputs in `Compare01` match both snapshots byte for byte. The author's Lake manifest differs only in formatting from the comparison manifest. The comparison TOML adds only the Challenge library.

The proof path is `Solution → Construction → Green007 → Init`. The reference imports only Green007. Construction.lean exactly matches the previous Solution.lean in Construction01/Author, Construction01/Compare01 and the earlier runs `run-24g633o0` and `run-g4fxot4c`. Both Green007.lean and this renamed proof were rebuilt here. The first run's sources contained no links, extra modules, external packages, native decisions, disabled checks, extra axioms or unfinished proof steps in the proof chain. Only the three isolated reference specifications have `sorry` bodies. Their three expected warnings occur on Challenge.lean lines 9, 12 and 15. All three proof-side libraries treat warnings as errors and have none.

The reports set `definition_names` to null. The comparator tests the three theorem statements. Each side uses the exact same named proposition from the single reviewed definition module. I checked the bodies and hashes directly. No separate comparator verdict for an arbitrary definition is implied.

## Statement map and proof review

Each theorem has the exact type `Green007.Obligations.<same suffix>`. The line spans below refer to Green007.lean and Solution.lean. I checked all three arguments in `Author/ProofNotes.md` against these spans.

| ID | Theorem | Target | Proof | Direct project theorems |
|---|---|---|---|---|
| E2 | `Green007.Proofs.unbounded` | 114–115 | 7–41 | V4 |
| C2 | `Green007.Proofs.valuesToGreedy` | 120–121 | 44–116 | V4 |
| E1 | `Green007.Proofs.greedyExists` | 111–112 | 119–162 | E2, C2, V4 |

Write U for the naturals where `ulam` is true. V4 is `Green007.Proofs.valueRule` in Construction.lean lines 65–94. Its proof uses V1–V3. In particular it allows the seeds and characterizes all higher members by a unique increasing pair of positive members.

### E2. Unbounded membership

For each natural B the conclusion requires x in U with x strictly above B. Suppose all members were bounded by B. The local maximum principle uses induction on the bound for a nonempty predicate, including bound zero. V4 supplies both seeds. Thus a largest member b exists with b ≥ 2, and the set of members below b contains 1 and has a largest member a. Any other representation c < d of a + b has d ≤ b, hence c < b and c ≤ a. Equality of sums forces equality in both coordinates. Thus the representation is unique and a + b exceeds both 2 and b. V4 contradicts maximality. No sequence witness, converse or prior infinitude assumption enters E2.

### C2. Increasing enumeration implies the greedy rule

The hypotheses are strict increase on positive indices and exact equality of their range with U. V4 makes every positive-index term positive. Monotonicity, reflection of strict comparisons and injectivity give the seed values from their occurrence. For a fixed n ≥ 2 and any x ≤ u(n+1), the proof transfers unique representations both ways. An index pair in the prefix gives a value pair. Conversely a positive value pair a < b lifts to positive indices in order. Since b < x ≤ u(n+1), the larger index is at most n. Equality of both coordinates transfers back by injectivity. This bound also works at the right endpoint. V4 supplies the unique pair for u(n+1), which exceeds 2. A unique index pair for a point strictly in the gap would give a member there, forcing an index strictly between n and n+1. This proves the least-next requirement. C2 is conditional and independent of E1 and E2.

### E1. Existence without assuming an enumeration

Strong induction produces a least witness for any inhabited predicate on naturals. E2 makes the members above every t a nonempty set. The proof uses classical choice to select its least member for each t and iterates from u(0) = 0. This starting value is confined to this witness. The step gives strict growth and membership of every successor, then induction gives i ≤ u(i) and the required increase. For a member x, take the least i with x ≤ u(i), which exists since i = x works. V4 gives x > 0, excluding i = 0. If i = k+1, minimality gives u(k) < x. Least-member selection gives u(k+1) ≤ x, so equality follows. Conversely each positive index is a successor and gives a member. This constructs both C2 hypotheses for one u and establishes the existential conclusion. In particular E1 does not infer a full enumeration from unboundedness alone.

I checked the cited Lean Init sources, including `WF.lean:383` for strong induction, `Classical.lean:29,32,138` for choice, its specification and contradiction, and `Data/Nat/Basic.lean:431,434` for order facts. The proof terms using `omega` and ordinary `decide` go through the same kernel checks. The author's earlier C2 elaboration failure recorded in Worklog.md concerns an earlier draft. The staged code uses congruence at line 52 and explicit next indices at lines 83 and 115. Both comparison runs checked the corrected bytes.

## Clean run and comparison

I inspected the metadata and the runner before execution. SHA-256 for the runner and policy was unchanged from the construction review. Ubuntu 26.04 LTS on x86_64 WSL2, non-root user, Python 3.14.4, bubblewrap 0.11.1, Git 2.53.0. Lean 4.37.0 release commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. The project pin and executable revision agree. The runner creates a new temporary source copy and runs `lake comparator --paranoid --json`. I ran

~~~powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-jwor1vpk/Sources
~~~

Exit 0. Separate evidence written at 11:45:21–11:45:28 CET under `../../../Runs/run-qx1pk45c`. In each run the sandbox flag is true, the verdict is accepted and all seven stages passed, including dependency resolution, both builds, both exports, statement comparison and the transitive axiom check. Both runs report success for Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron. The counts agree across runs, 1,942 for lean4lean and 1,945 each for con-leche and con-ron. In both runs con-leche and con-ron report moving `Nat.mul._f` and `Nat.mul` earlier in checking order. Both report acceptance with `--verified`. Neither reports rejection or a skipped check.

All three new theorems individually print exactly `propext`, `Classical.choice` and `Quot.sound` in both builds. Construction V1 prints `propext` alone. V2, V3 and V4 each print the same three as the new targets. All seven agree with the author axiom file. I compared the evidence with Python 3 using byte checks, SHA-256 and recursive comparison of parsed JSON. Only build durations and con-leche performance statistics differ. Both outer stderr files are empty. These PowerShell commands allow inspection of the raw differences. The last diff is expected to return status 1 for timing and resource statistics.

~~~powershell
$root = '/mnt/c/Users/Mathias/OpenBot/Shared/MathVerification'
rtk proxy wsl.exe -d Ubuntu --cd $root --exec sha256sum verify.py Runs/run-jwor1vpk/report.json Runs/run-qx1pk45c/report.json
rtk proxy wsl.exe -d Ubuntu --cd $root --exec diff -r GREEN-007/Correspondence01/Enumeration/Compare01 Runs/run-jwor1vpk/Sources
rtk proxy wsl.exe -d Ubuntu --cd $root --exec diff -r Runs/run-jwor1vpk/Sources Runs/run-qx1pk45c/Sources
rtk proxy wsl.exe -d Ubuntu --cd $root --exec diff -u Runs/run-jwor1vpk/report.json Runs/run-qx1pk45c/report.json
~~~

## SHA-256 evidence

Paths below are relative to the MathVerification root. The nine `Sources` rows apply to both run snapshots and Compare01.

~~~text
73c424084ebafbf9ef332438b72b1b33ea690e1cdb07a7022ba2849ce1c057b7  STANDARD.md
0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc  verify.py
9dfdf52c57a7e13b48f4dcf4622d64ab7e7fc7b4528cf3aeb653b0b01817329e  GREEN-007/Independent/2026-12-17-Enumeration-01/Approval.md
a58698694d453598d429d562c77ddf03ebcdbde5e9ecac6f3e9998ceea309830  GREEN-007/Independent/2026-12-17-Enumeration-01/Manifest.sha256
a68e13e7fbf01bcda0005972616c07830efe8723605ce20ed5642f70f923eecb  GREEN-007/Independent/2026-12-17-Enumeration-01/Run01/stdout.txt
10e52808267754ccb71e3eaad3d349508a0c6bf199f19b80a2399ceefa582fe8  GREEN-007/Correspondence01/Inventory.json
a9a4b4cb044f0482f418ee0c3f24d693f6fca320376899d41b149463c6955d57  GREEN-007/Correspondence01/basis.json
e41b97db60004388e405d7c8013057b267bddcc93b9c90afe83a453965c6e8af  GREEN-007/Construction01/Reproduction01.md
c0849d03def54e3d287330f918129867e96b31054addb5d42b402e2456146a09  GREEN-007/Correspondence01/Enumeration/Author/ProofNotes.md
b915fc745c9452b38578bb2e862447ff82bb942ddc7221b43b80ace7fa65fdd2  GREEN-007/Correspondence01/Enumeration/Author/Sources.md
7981de25e856d4d13b46d4b0e2731f775e3fb9e3513a1f577e0b31685358e1d5  GREEN-007/Correspondence01/Enumeration/Author/TargetHashes.json
88cb8b0d2c619156af6b1ee478525104d016a7172c25341deb5f380b90721590  GREEN-007/Correspondence01/Enumeration/Author/pins.json
3afbefea3f6756d82ddb51809fb3743ea34bc98d0274298726d9f898c6c90d2d  GREEN-007/Correspondence01/Enumeration/Author/Runs/author-yc6lfd8x/axioms.json
b3be02ee456bbeddbabe06a73b5d51e3281273e55d259244d82ed5b0edb85fee  Runs/run-jwor1vpk/source-sha256.json
aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986  Runs/run-jwor1vpk/lean-version.txt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  Runs/run-jwor1vpk/stderr.txt
12e62454d1780fde9cb7eff0b66209798eab92abf3cfcb3ac993b022ca20b4cf  Runs/run-jwor1vpk/report.json
b3be02ee456bbeddbabe06a73b5d51e3281273e55d259244d82ed5b0edb85fee  Runs/run-qx1pk45c/source-sha256.json
aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986  Runs/run-qx1pk45c/lean-version.txt
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  Runs/run-qx1pk45c/stderr.txt
a8faf1881e59eee24e5ec93014eec3ebf9e081e1cf2c3bb7f5c20b6e801a7282  Runs/run-qx1pk45c/report.json
16e1925fdf8007d757b4408ab45e1cd29118fa6d8704b65ffd6b4ed12f1e03cc  Sources/Challenge.lean
4f3b6739b6c47406b73f70fdcc8c973af5094e5561d610f32647daea64a42de0  Sources/Construction.lean
3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464  Sources/Green007.lean
bac2016d95bab1e3081b5d0da0d80bdf1ac5fa54e3a874c74d27ae7fa10767b3  Sources/Solution.lean
ee54f60201975fc7683b0685ddec57373b2e00bfef8eff8ba74ae3699bbd96df  Sources/claims.json
a23b5f21acc443e7554b71dbd4d8b6703d6d0f33df1371f2293425dc54cfc9e9  Sources/comparator.json
43965446d3d3e03654ec0371967c4988885bccff298fdc24fe43a57eeab93759  Sources/lake-manifest.json
77b7b235729df6aea7daedcde22489f61ba5ed02dba3b1520ead6edbad364fbd  Sources/lakefile.toml
32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e  Sources/lean-toolchain
~~~

## Limits and signature

No claim here covers the converse C1, uniqueness across all greedy functions, the zero-based formal equivalence, count correspondence, density, Fourier behavior, computation, priority or publication. This review covers the identified draft, proof and reproduction. Review of the final wording, bibliography, rendered paper, archive and lead decision remains separate. No human peer review is asserted. Recheck changes to scope, definitions, proofs, imports or dependency pins.

Signed electronically by **table_repro**, independent AI proof and reproduction reviewer, 2026-12-17T11:46:59+01:00 (Stockholm).
