# GREEN-007 · Study 04 · independent proof audit and reproduction

**Pass for S1–S8 as registered.** Signed by force_review, independent internal AI reference and proof reviewer, 17 December 2026 at 13:17 CET (Europe/Stockholm). No unresolved proof objection. This is a technical decision on the frozen proofs. It excludes manuscript and release approval, originality and human review.

The main assertion concerns any prescribed number of distinct ordered pairs, once a gap exceeds a common threshold. It does not show that gaps exceed every threshold or provide a growth rate. The [statement decision](Reference/Approval.md) and its S1 wording clarification stand.

## Independent rerun

I checked the approved declarations and shared definitions, inspected the imports, Lean pin, Lake project, comparator policy, verifier and initial report, and launched the following from the original run's frozen sources. The verifier staged a clean copy without any compiled project artifacts. The [original inventory](Proof/claims.json) supplied all eight targets. The separate rerun used the same host and pinned toolchain.

~~~powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-he7ii16a/Sources
~~~

The verifier returned zero. The initial directory is `Runs/run-he7ii16a`. The new directory is `Runs/run-qexmls6r`, with evidence written from 13:16:19 to 13:16:40 CET. I checked the actual bytes and hashes of all 24 files in each Sources directory against both source manifests and the working Proof inputs. All agree. The reference equals the independently written reference byte for byte. The eight approved names appear in the same order in the claim map and reported comparator configurations.

Both runs used Lean 4.37.0 on x86_64 Linux at commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. The runner invoked `lake comparator --paranoid --json`. The two raw reports both record sandboxed acceptance. I checked all seven stages individually, namely dependency resolution, both builds, both exports, statement comparison and the transitive axiom check. All succeeded. Each report has exactly six successful checker entries, Lean default, Lean paranoid, lean4lean, nanoda, con-ron and con-leche. In each report lean4lean prints 2,194 declarations and the two con checkers each print 2,197. These are checker log counts. The exported target count is eight. Timings and resource statistics differ. Both outer stderr files are empty. The con-leche diagnostic stream contains timing and memory statistics.

The plain Lake TOML makes Solution the default and promotes warnings to errors for every module apart from Challenge. The manifest contains no external packages. Each Solution build completed with 56 jobs and no warning or stderr. The eight deliberate warnings in each isolated Challenge build match its eight specification lines. A supplementary audit expression initially expected the standalone Lean warning format. I inspected both raw logs, corrected the expression to Lake's warning-first format and verified all eight locations again. This changed no Lean source, verifier setting, log or report.

Each of the eight declarations individually uses exactly `propext`, `Classical.choice` and `Quot.sound`. All 38 printed dependency listings in the two reports agree by declaration. Earlier declarations use the same three except `Green007.Proofs.tableSize`, which uses only `propext`. The line-by-line evidence is in `report.build_solution.output.proc.stdout` in each JSON report. I found no extra axiom, proof hole or unchecked calculation in the proof closure.

## Dependencies and exact comparison

Challenge imports only ShiftDefs, which imports ForceDefs, GapDefs and Green007 in succession. Solution imports Cover and Escape. Cover and LocalGraph use Structure and ShiftDefs. Escape uses LocalGraph. No proof imports the reference. The comparator has no separate definition target list. I directly matched the shared definition sources to their approved hashes in addition to checking the theorem comparison.

The thirteen reused modules match the earlier Study 03 `run-0e15k81g` manifest, with its Solution renamed Structure. They are Green007, IndependentRule, Construction, Enumeration, Indexing, Counting, GapDefs, Gaps, ForceDefs, Prefix, Two, Probes and Structure. The construction provides the value rule and the greedy sequence correspondence. Its theorem on unbounded members does not assert unbounded gaps. Study 04 uses the earlier gap inequality and structural lemmas. It does not assume either of the unresolved Study 02 frequency or excess-length estimates. The five Study 04 non-reference modules are ShiftDefs, Cover, LocalGraph, Escape and Solution.

## Proof review

All names below have prefix `Green007.Gaps.Forcing`. Write p and z for terms m+2 and m+3 of the same one-based greedy sequence, and g for z−p. The graph's vertices in (k,h] are the members of U in that interval. Two distinct vertices are adjacent when their positive difference belongs to U.

1. **S1, coverTwo, Cover.lean.** From 0<h<g and the earlier gap inequality, p and z exceed 2. Their unique parents are a<b and c<d respectively. Consecutiveness gives d≤p, hence c≥g. The first shift a is linked at p. The second is p−c when 2c≤p and p−c belongs to U, otherwise zero. When enabled the second shift is at least c and therefore above h. The proof uses the earlier forced alternative s<t for each probe and tests both orientations. A present reflection of a summand at an endpoint forces a parent or an exact midpoint. Two left reflections force t=b and a hit at a. Two right reflections force s=c, giving a hit at p−c if enabled. Otherwise the midpoint forces 2(p+v)=2c+z, so v equals the single exceptional natural value ⌊(2c+z)/2⌋−p with natural subtraction. The equation itself excludes truncation in this case. A summand reflected at both ends is either b or c with the second shift enabled. The other cases supply a good orientation. The exceptional value and shifts are fixed before v. The registered disjunction permits up to two linked shifts, possibly unused or coincident.
2. **S2, hitIndependent, LocalGraph.lean.** A zero shift cannot satisfy the positive Link requirement. A shift above h that hits a vertex is a U member. The earlier translateFree lemma therefore excludes adjacent hits through h, including on any smaller vertex interval (k,h].
3. **S3, oddObstruction, LocalGraph.lean.** In a proposed split, choose either covering class of p. For a hit at x≤w via r>k, the consecutive vertices of the walk p, r, r+x, x alternate classes. All lie in (k,p+w]. Their edge differences are p−r, x and r. This forces x into the opposite class from p even though the covering predicates may overlap. The two adjacent vertices v,w would belong to that same opposite class. The argument does not require the walk to be simple or the shifts to be different.
4. **S4, fixedEscape, Escape.lean.** This statement assumes unbounded gaps. For fixed k,a call a vertex a miss if the conjunction of a>0, U(a) and U(a+v) fails. This precludes the first hit independently of p. A left endpoint of a gap exceeding k+a is itself above k+a and is a miss. For a>0 the translated value lies strictly inside that gap. If two adjacent misses occur above k+a, choose their larger value as h and use S2. Otherwise choose a miss v of the endpoint kind using unboundedness and set h=v. Any tested longer gap has a left endpoint p that is another miss. A second hit on v forces v<b<p. The adjacent pairs (b,p) and (v,b+v) force b and b+v to be nonmisses. This gives membership of a, a+b and a+(b+v), with a>0. The last member would have two distinct legal pairs (a,b+v) and (v,a+b), since a<v<b. This contradicts uniqueness and covers a=0 through the forced positivity.
5. **S5, uniformEscape, Escape.lean.** In the bounded branch the threshold is chosen above a global gap bound and k. No slot qualifies. In the unbounded branch finite induction combines S4 for first shifts through any prescribed M. Enlarging the threshold preserves the applicability of the earlier tests and the prior escaping witnesses. If some graph through M admits no split, larger first shifts and allowed second shifts would, in the absence of an escape, yield a forbidden split by S2. If every finite graph admits a split, take a gap longer than k. Its right endpoint w and larger parent v give an edge above k, since even the smaller parent is at least the gap. Handle first shifts through w by the finite bound. For a>w, failure of escape would give each endpoint a hit via a shift above k at the same p. S3 contradicts the split through p+w. This proof assumes no consistent choice of colourings across intervals.
6. **S6, goodTail, Solution.lean.** Apply S5 twice to obtain k<j<h. Apply S1 once at h. Its second shift also qualifies at j. The same two shifts thus admit escaping vertices in (k,j] and (j,h]. They cannot both equal the one exception, so one is good.
7. **S7, manyGood, Solution.lean.** At n=0 take h=k+1. There are no constrained entries. In the inductive step first fix the bound j for n, then use S6 beyond j. For every gap exceeding the resulting h, append the new larger witness to that gap's first n entries. The bound is common to the gaps and the witnesses can depend on the gap.
8. **S8, manyPairs, Solution.lean.** For each constrained index the choice is made for one ordered pair of summands together. Outside the first n indices no witness condition applies. The earlier mixedHoles result supplies positivity, missing coordinates and missing sum in the open gap. The identity x(i)+y(i)+f(i)=z and strict increase of f imply strictly decreasing sums, hence distinct ordered outputs. Neither coordinate alone is proved injective. For n=1 the pairwise comparison is empty. For n=0 no witness is required.

The strict inequality g>h is essential to the registered result. No threshold rate, infinite occurrence of such gaps, coordinate reuse bound, lower density, convergence or Fourier explanation is asserted. The scope of the initial statement approval remains unchanged. Any change to formal inputs or scope requires renewed review.

## SHA-256 evidence

Paths in this first table are relative to the MathVerification kit root.

| File | SHA-256 |
| --- | --- |
| verify.py | `0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc` |
| GREEN-007/Lead/Gap04/Reference/Approval.md | `2cfc720fb69eeca867ce7ea55948bf2c0c923bb156bfffa3d5b3c7fad4cb28ec` |
| Runs/run-he7ii16a/report.json | `f4ef7a9b06c7c7177225d8fff86d01bac366f790c27592e8760068c967ef8097` |
| Runs/run-qexmls6r/report.json | `7e8a405c2897f128835642bd222189c48da36e8d003b0d4ec1bcf87da0d0ff7f` |
| Runs/run-he7ii16a/lean-version.txt | `aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986` |
| Runs/run-qexmls6r/lean-version.txt | `aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986` |
| Runs/run-he7ii16a/source-sha256.json | `c35a9dac5ffa6f2025a34f83983f9611f367bea8b110de3c4a358e4a457b3b38` |
| Runs/run-qexmls6r/source-sha256.json | `c35a9dac5ffa6f2025a34f83983f9611f367bea8b110de3c4a358e4a457b3b38` |
| Runs/run-he7ii16a/stderr.txt | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Runs/run-qexmls6r/stderr.txt | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The following entries apply to both frozen Sources directories and the checked working Proof files.

| File | SHA-256 |
| --- | --- |
| Challenge.lean | `ed3d136e8d6e69a1f32832ab07e03712f60b554b7f5c28d1e67a04c5e820b0fc` |
| claims.json | `c097b7a23ca1999130a9765d5a2faaad6f01cd872ed9b0145163c9c7aa3523ff` |
| comparator.json | `25b667a49a8bb7500dbb4f5cb5c6ec6a83d54d228edd13889c6c227bee22e32d` |
| Construction.lean | `4f3b6739b6c47406b73f70fdcc8c973af5094e5561d610f32647daea64a42de0` |
| Counting.lean | `4b7a56eb9f741c79641cdb15764327d7fe070fa21903154811a4da26b430b88a` |
| Cover.lean | `433d0b5c31875d7315df0f9f85aa8f560407df05348905e1295b51c6e1591bc1` |
| Enumeration.lean | `bac2016d95bab1e3081b5d0da0d80bdf1ac5fa54e3a874c74d27ae7fa10767b3` |
| Escape.lean | `4ee7f0d1d6c7e4a0cec7c6c0623f90aeb7b3dbf8cf97dbdff7075c3fd2d10d27` |
| ForceDefs.lean | `b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d` |
| GapDefs.lean | `e527ff1d89b9be44513b2aae7e056d8c94b774c6738291e88f2e6d981e1aa624` |
| Gaps.lean | `3daf101ae1f6a2f224535fd0ece9bc738091c0c6ac91ebedd80ca530be35e11c` |
| Green007.lean | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| IndependentRule.lean | `57bfb8f170ec8442ba0dc9cadc72f4f480ffa7edacaa3764adb3b32703144d6f` |
| Indexing.lean | `ba7cf47b9b7ffbb28c7b823ec9f1c26b5274779f7853cb3d06548b6eace75b03` |
| lake-manifest.json | `a330d7a558ec9064d6d0f27ac0a3dcbd7e1074d30546587bb09fc34c05252213` |
| lakefile.toml | `ea7c56d2b5b8a50050c0713f40ef8c6777888f5c7b2268c563ee91b8b58fbf2a` |
| lean-toolchain | `32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e` |
| LocalGraph.lean | `eb55f0374021c175c9e4c0277174ce984fbeccb53adeb7fb6a2243255740af6a` |
| Prefix.lean | `1802bd9ea26b58d8cf70a8650e152882d1aa43338441f71d4a8cd7d406b217b5` |
| Probes.lean | `190c624eee610aa5042ef75ae5b6c73abcbe0f6ac912ce8c4f5c501c993a49fe` |
| ShiftDefs.lean | `e9b70f1e5974b449af9bf9e6a7ac56b2c7af5263c2790836ca53e13fcc6073e8` |
| Solution.lean | `e19563dfa5bdbd75afb8407531e1671693c55e420248463c98215031f759ea12` |
| Structure.lean | `9e9ff5db0da32937c6458b42e0aa181517db2d4727c57d16182b1c6c3c7cb2b5` |
| Two.lean | `64dd9fedf14de6099a6278237a3ef88f69a7072068f0335859689bb9c18bf755` |
