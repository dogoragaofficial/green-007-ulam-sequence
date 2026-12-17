# GREEN-007 · Study 04 · independent proof audit and reproduction of S9–S14

**Pass for the six registered statements and their proofs.** Signed by force_review, independent internal AI reference and proof reviewer, 17 December 2026 at 13:21 CET (Europe/Stockholm). No unresolved proof objection. This is a technical assessment of the frozen proofs. It excludes manuscript or archive acceptance, novelty and human review.

If positive lower density fails, the checked argument selects one increasing sequence of Ulam probes. For each fixed finite initial segment, the slots where **every** probe in that segment is good have total excess greater than a positive fraction of the block width in arbitrarily late blocks after any fixed cutoff. The fraction may vary with the segment. This leaves both failure of the density milestone and exclusion of such sequences unresolved.

## Reproduction and input checks

I compared the metadata, [approved reference](DensityReference/Approval.md), definitions and imports with the [inventory](Density/claims.json) and first snapshot. I ran the verifier against that frozen source tree. It copied the sources to a fresh directory, omitting compiled project artifacts, and returned zero. The host and pinned toolchain were shared with the initial run.

~~~powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-ng3nbc7c/Sources
~~~

The source run is `Runs/run-ng3nbc7c`. New evidence under `Runs/run-6q65mvka` was recorded from 13:20:48 to 13:21:12 CET. I checked the actual bytes and SHA-256 of all 27 files, 22 Lean sources and five metadata files, against both manifests and the working Density inputs. All agree. The two manifests have identical hashes. The reference equals the independently written declaration file byte for byte. All six fully qualified names occur in the same order in the claim map, comparator input and both reported configurations.

Eighteen reused Lean sources are identical to the earlier clean S1–S8 run `run-qexmls6r`, with Solution renamed ProbesTail. The earlier Challenge is absent. The new Solution imports ProbesTail and Splitting. Splitting imports MassDefs. The separate new Challenge imports only MassDefs. The shared definition chain runs through ShiftDefs, ForceDefs, GapDefs and Green007. The comparator has no separate list of definition targets. I checked those shared source hashes directly. No proof module imports the reference. The Lake project uses plain TOML, defaults to Solution and promotes warnings to errors throughout the proof chain. The dependency manifest has no external package.

Both runs used Lean 4.37.0 on x86_64 Linux at commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. The verifier invoked `lake comparator --paranoid --json`. In each raw report I verified sandboxed acceptance, successful dependency resolution, both successful builds, both successful exports, exact statement comparison and the transitive axiom check. All six checker entries succeeded in each report, Lean default, Lean paranoid, lean4lean, nanoda, con-ron and con-leche. Where printed, the respective log counts agree across runs, 2,311 declarations for lean4lean and 2,314 for each con checker. Runtime statistics differ. Both outer stderr files are empty. The con-leche diagnostic stream contains timing and memory statistics.

Both Solution builds completed with 65 jobs, no warnings and empty stderr. Each separate Challenge build generated exactly the six expected admission warnings at the approved locations. The 44 axiom listings agree by declaration. Each of S9–S14 uses precisely `propext`, `Classical.choice` and `Quot.sound`. The earlier declarations report the same three except `Green007.Proofs.tableSize`, which uses only `propext`. For individual listings see `report.build_solution.output.proc.stdout` in each JSON report. I found no unsupported computation, additional axiom, missing proof step or skipped checker. The noncomputable definition of mass uses classical predicate decisions in a mathematical sum. No external numerical result enters it.

## Proof review

All names below have prefix `Green007.Gaps.Forcing`. L as a density goal means the existence of positive integers q and N₀ such that every integer N≥N₀ satisfies N≤qA(N), with the original canonical count. In S9–S10 the bound named L in Lean is instead a natural gap cutoff, called C here. For a family P of slots, mass adds max(g−T,0) at slots m<n in P whose right endpoint lies in [X,2X). The block width X is 2^j in Heavy.

1. **S9, massSplit, Splitting.lean.** Induction on prefix length handles an empty sum and one appended slot. A slot outside P or the block gives zero left increment. A gap at most C also contributes zero at cutoff C+T+V. Otherwise the cover places the slot on at least one side. Its excess there at T or V dominates its contribution on the left. Overlap is permitted. Neither greediness nor monotonicity of u is assumed.
2. **S10, heavySplit, Splitting.lean.** Fix the positive d witnessing heaviness of P. If both sides failed to be heavy, testing each negation at 2d would give fixed cutoffs T,V and starting exponents J₁,J₂ with 2d times each corresponding mass at most X for all later blocks and all prefix lengths. Invoke P at C+T+V and J₁+J₂. On its one witness block and prefix, S9 forces d times the left mass to be at most X, contradicting strict excess. Thus one fixed side is heavy. Its coefficient need not be d.
3. **S11, heavyOfFailure, Solution.lean.** Induction identifies mass for all slots with Study 02 charge at every width, cutoff and prefix. The proof chooses d=8. If no required block and prefix existed for some T,J, then 8 times charge would be at most X throughout that tail. In particular it would be at most 3X, which is the earlier Budget condition. Applying the proved lowerOfBudget contradicts the assumed failure of L. The proof does not assume Budget holds.
4. **S12, heavyProbe, Solution.lean.** The earlier S6 supplies h uniformly across all gaps exceeding h. Consider the P slots with some working probe between k exclusive and a finite upper bound inclusive. At upper bound h this family is heavy by S10, using the same output predicate on both sides. A descending finite elimination splits off each permissible last probe by S10. If the last value is invalid, Works cannot hold for it. At upper bound zero the family has identically zero mass and cannot be heavy. Hence a single fixed member v>k preserves heaviness after intersection with the slots where it works. The argument does not extract a uniform d.
5. **S13, persistentProbes, Solution.lean.** The state contains a lower cutoff and a heavy predicate. The initial cutoff is zero and all slots are heavy by S11 under failure of L. Classical choice applied to S12 at each state selects a larger member. The step retains the intersection with its working slots and carries the new proof of heaviness. Natural-number recursion defines one path of states, and f(i) is the selected member at step i. The next cutoff equals f(i), proving strict increase first for successors and then for all indices. An induction and predicate extensionality identify the family at step l with exactly Shared(u,f,l). The base is the empty probe prefix. The step adds the constraint at index l while retaining every earlier one. This proves joint goodness on a heavy family for every prefix of the same function.
6. **S14, lowerOfNoPersistence, Solution.lean.** Under exclusion of every persistent f for the greedy u, classical contradiction with S13 gives L. Neither this exclusion nor the converse implication is established.

## Quantifier and scope decision

In S13 one function f precedes all finite prefix lengths l. For each l there is a positive integer d before the universal cutoff T and starting exponent J. Only then may the witnessing j≥J and finite slot prefix length n be selected. The inequality is strictly X<d times the selected excess. It concerns a fraction of block width, with no count of gaps or division by total excess. There is no common lower bound across l in this statement. The same slot must work for all probes of the chosen segment to contribute, but no one slot, prefix length n or block must work for every segment. Neither persistent probes nor a heavy family for the actual sequence are proved to exist without a condition. No unconditional lower density, limit or Fourier claim is accepted here.

## SHA-256 evidence

Paths in this first table are relative to the MathVerification kit root.

| File | SHA-256 |
| --- | --- |
| verify.py | `0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc` |
| GREEN-007/Lead/Gap04/DensityReference/Approval.md | `fd721bb9993ba18c7b27f92b369a990e169d88501fe11b87e92f96c17120b3b5` |
| Runs/run-ng3nbc7c/report.json | `51fd7679609dac58ca5d8b783525d1e975468069c398f788d7a4494ae7f23abb` |
| Runs/run-6q65mvka/report.json | `43968ea913cbb039a15ad3824eb94c62cf07e5785f9211e7eea5c18484979839` |
| Runs/run-ng3nbc7c/lean-version.txt | `aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986` |
| Runs/run-6q65mvka/lean-version.txt | `aebecd68edaaa8cf646cc8d10c1c2b39fb577894aa6acea3ea7b9f3fe6178986` |
| Runs/run-ng3nbc7c/source-sha256.json | `2f92f6564f16dd82ff5565420dcfcbbb7cc41b2d4b8855776b9027fdc78c09f1` |
| Runs/run-6q65mvka/source-sha256.json | `2f92f6564f16dd82ff5565420dcfcbbb7cc41b2d4b8855776b9027fdc78c09f1` |
| Runs/run-ng3nbc7c/stderr.txt | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Runs/run-6q65mvka/stderr.txt | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

These 27 entries apply to both frozen Sources trees and the checked Density inputs.

| File | SHA-256 |
| --- | --- |
| Challenge.lean | `3747c0e2fc2b8e2d77eba469b087245ccd8b7394be62e0877b7b4ef91d979d0c` |
| claims.json | `9b3e82507055f7ba81d1b614c618fd87a376d6d12d3221613b83905909183e28` |
| comparator.json | `43cdb948c5e0b7fe0381bd2114de6065f7516c86d24c5e23c525935241433ea4` |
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
| lakefile.toml | `3496b480f9ff7b8ca0475b776f26d7a02db17f7edbf07c6029472901620c12ad` |
| lean-toolchain | `32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e` |
| LocalGraph.lean | `eb55f0374021c175c9e4c0277174ce984fbeccb53adeb7fb6a2243255740af6a` |
| MassDefs.lean | `04143a9415fe0df7f878d22b6f6b7184e5b11a66be314b9d6f531781d8fa0d78` |
| Prefix.lean | `1802bd9ea26b58d8cf70a8650e152882d1aa43338441f71d4a8cd7d406b217b5` |
| Probes.lean | `190c624eee610aa5042ef75ae5b6c73abcbe0f6ac912ce8c4f5c501c993a49fe` |
| ProbesTail.lean | `e19563dfa5bdbd75afb8407531e1671693c55e420248463c98215031f759ea12` |
| ShiftDefs.lean | `e9b70f1e5974b449af9bf9e6a7ac56b2c7af5263c2790836ca53e13fcc6073e8` |
| Solution.lean | `179cda5ec5a4b6f638646d41534e569e3c7d66eda291e2fa935a510188d33516` |
| Splitting.lean | `816313ae7977016361d58cf8e9c6b95d5ed141c7056ae4a809b6252035fd682f` |
| Structure.lean | `9e9ff5db0da32937c6458b42e0aa181517db2d4727c57d16182b1c6c3c7cb2b5` |
| Two.lean | `64dd9fedf14de6099a6278237a3ef88f69a7072068f0335859689bb9c18bf755` |

Any changed proof input or mathematical scope needs fresh review.
