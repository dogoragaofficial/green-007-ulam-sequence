# GREEN-007 · Study 03 · independent reproduction of F0–F9

**Pass for the ten registered proofs and their reproduction.** Independent AI reference and proof reviewer force_review, 17 December 2026, 12:43 CET (Europe/Stockholm). No discrepancy requiring a proof change. This decision covers the frozen mathematical sources below. Manuscript review, final archive review, priority, human review and the separate F10–F13 package are outside this decision.

## Procedure and evidence

I used the [independently approved reference](Reference/Approval.md) and [claim inventory](Proof/claims.json). After approval, I inspected the pinned project metadata, dependencies, imports, proofs, verifier and comparator settings. I launched the following in a fresh staging directory via the kit runner, using the original run's source snapshot as input. The runner returned zero. The new report dates from 12:40:55 CET. The runner and tool installation were shared with the initial run. This was an independent rerun on the same host.

~~~powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-jeurv77l/Sources
~~~

Both directories are relative to the MathVerification kit root under `Runs/`. Their `Sources/` subdirectories contain the full inputs. I independently compared all 19 files, each by actual bytes hashed with SHA-256, with each manifest and with the working Proof directory. Both manifests are identical. Reference and definition hashes still match those approved. The eight imported source modules Green007, GapDefs, Construction, Enumeration, IndependentRule, Indexing, Counting and Gaps match the earlier `run-mp84we_y` manifest, with its Solution renamed Gaps. No external Lake packages occur in this project. The Lake project uses plain TOML with Solution as the default target and warnings as errors for the proof modules.

| Evidence | SHA-256 |
| --- | --- |
| run-jeurv77l/report.json | `34edc376a9d5c389de4b183019014ebc0096141729b01506f9ce51b2afebe36a` |
| run-0e15k81g/report.json | `a76dc249af16f6994b8add7a9587e23f585d92d9313598770b9f1941ce76b10f` |
| source-sha256.json, each run | `f73ec7dca77433f2a8ce7505bfe2f3602f8095e544288e3c68e6ce839da4209a` |
| verify.py at kit root | `0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc` |
| Reference/Approval.md | `9f7b2b8fc1a9e4c3608eb3bb18d142950a4b5d2dded3424824b1a1a82165bbbc` |
| Challenge.lean | `42540d24ef034c4a041c76bc81f998fa226029b0538b11e70e80c8b597025ee5` |
| ForceDefs.lean | `b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d` |
| Prefix.lean | `1802bd9ea26b58d8cf70a8650e152882d1aa43338441f71d4a8cd7d406b217b5` |
| Two.lean | `64dd9fedf14de6099a6278237a3ef88f69a7072068f0335859689bb9c18bf755` |
| Probes.lean | `190c624eee610aa5042ef75ae5b6c73abcbe0f6ac912ce8c4f5c501c993a49fe` |
| Solution.lean | `9e9ff5db0da32937c6458b42e0aa181517db2d4727c57d16182b1c6c3c7cb2b5` |

Both `lean-version.txt` records identify Lean 4.37.0 on x86_64 Linux at commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. Each JSON report says accepted and sandboxed. I checked the success fields for dependency resolution, both builds, both exports, statement comparison, axiom checks and each of the six checkers. Lean default, Lean paranoid, lean4lean, nanoda, con-ron and con-leche all succeeded in both runs. Their respective logged declaration counts agree across runs where printed. Report timings and resource statistics differ. Both outer stderr files are empty. The statistics on con-leche's internal diagnostic stream accompany a successful verdict.

The ten theorem names in the reports, comparator config and claim inventory agree in order. The comparator specifies no separate list of definitions. I checked the shared definition sources and import graph directly. Only the isolated Challenge has the ten expected admission warnings. No proof module imports it. Solution built with no warning or stderr. I compared the actual axiom listings for all 30 printed declarations in both builds. Every one of F0–F9 individually depends on precisely `propext`, `Classical.choice` and `Quot.sound`. The same holds for the 20 earlier declarations except `Green007.Proofs.tableSize`, which uses only `propext`. The exact per-declaration listings are in each report under `report.build_solution.output.proc.stdout`. No additional axiom, unchecked native decision, proof admission or skipped checker appeared in the proof chain.

## Proof review and limits

All names below belong to `Green007.Gaps.Forcing`. Let p and z denote the consecutive positive-index terms at m+2 and m+3, with g their gap. The solution uses the checked membership bridge and earlier gap inequality. It does not depend on either conjectural gap count hypothesis.

* **F0, prefix.** Prefix.lean decodes the integer 401764670067661535392867611447098716633508190 by shifting and taking the low bit. Kernel computation checks both the exact filtered list and the recurrence on all values 0 through 154, including the two seeds. The proof then connects this finite bit predicate to the canonical unbounded recursion by strong induction. The pair filter excludes zero and uses only strictly smaller indices for positive candidate summands. The checked representation-count equivalence and value rule complete the bridge. No external list is presumed correct.
* **F1, forcedAlternative.** A positive member v below g has v<p. The sum p+v falls strictly between p and z, so it cannot have the unique pair (v,p). The value rule supplies another increasing pair. Its larger entry cannot exceed p by the empty gap and cannot equal p without repeating that pair. Both entries are strictly between v and p.
* **F2, mixedHoles, and F3, mixedInjective.** In an oriented edge the coordinates p−s and z−t are positive. Their sum z−v is internal to the gap. F2 assumes both individual absences and derives absence of the sum. F3 uses the separation of open gap intervals in the same increasing sequence to recover the slot from that sum. The two ordered coordinates then recover the summands and the offset. F3 needs no absence assumption. It gives no bound on repetitions of either coordinate in isolation.
* **F4, translateFree.** For a>h, adjacent v<w≤h in the translated predicate would give the distinct legal representations (w,a) and (w−v,a+v) of a+w. Strict inequalities keep the entries of each pair distinct.
* **F5, coverGap.** For 1≤h<g the endpoints both have unique ordered parents a<b and c<d respectively. The proof shows d≤p, hence c≥g. A surviving reflection about an endpoint must be a parent or its exact midpoint. The proof treats both possible orientations. Two left reflections force the larger entry b, two right reflections force the smaller entry c, and both reflections at one entry put it at b or at c with 2c≤p. The midpoint cases are retained. The red set uses the a-translate when z−b is present and otherwise a singleton equation. The blue set uses the p−c translate when 2c≤p and p−c is present and otherwise a singleton equation. The blue translate then exceeds h. The red translate may be short, as the definition allows. The choices apply to all offsets simultaneously.
* **F6, twoProbes.** For two free sets the disjoint triangles (1,2,3) and (4,6,8) require one witness each. For a short translate the checked alternatives use disjoint edges (11,13) and (26,28), or (47,48) and (53,57). All tested translates lie within the certified prefix.
* **F7, fourProbes.** A four-clique on 1,2,3,4 requires two witnesses and disjoint odd cycles (6,8,11,47,53) and (16,18,36,72,69) require one apiece. In the short-translate case kernel computation checks a choice of four disjoint edges for each permitted shift through 77. All translated tests are at most 154. The proof orders the witnesses explicitly, including the two possible endpoints of the wide edge (8,77).
* **F8, twoRows, and F9, fourRows.** The direct compositions apply F5 at 57 or 77 and F6 or F7 to Good. Thus membership in U is enforced for the actual witnesses, while Two and Four for general P require only positive increasing integers satisfying P. The hypotheses are strictly g>57 and g>77. No optimality for actual gaps, existence of infinitely many large gaps, lower-density bound, convergence or Fourier conclusion follows as a registered result here.

The preliminary examples in the reference review remain exploratory. I found no conflict with the scope restrictions of the approved ten statements. Changes to a checked input or to the intended scope require renewed review.
