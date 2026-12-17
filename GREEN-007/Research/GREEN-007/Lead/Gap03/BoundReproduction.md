# GREEN-007 · Study 03 · independent reproduction of F10–F13

**Pass for the four abstract cover statements and their proofs.** Independent AI reference and proof reviewer force_review, 17 December 2026 at 12:45 CET (Europe/Stockholm). No discrepancy requiring a proof change. This review covers the proofs against the [approved reference](BoundReference/Approval.md) and [registered claims](Bounds/claims.json). It does not approve any paper, archive, novelty claim or human review.

## Reproduction and comparison

I inspected the metadata, permissions, source hashes and proof before rerunning on the same host and pinned installation from the first run's source snapshot. The kit staged an independent source copy and the command returned zero.

~~~powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-z_syrydx/Sources
~~~

The two evidence directories are under `Runs/` in MathVerification. I compared each actual file against its digest in both manifests and with the working Bounds inputs. The 20-file inventories match exactly. The reference equals the independently written declaration file byte for byte. Every reused Lean module agrees with the earlier `run-0e15k81g` manifest. The earlier Solution is now named Structure. Its reference is not included. The new Solution imports only Structure. The new Challenge imports only ForceDefs. Both use the same Green007, GapDefs and ForceDefs sources as the approved definitions. There is no separate list of definitions in the comparator settings, so this source-level check matters. The plain Lake TOML uses Solution as default and warnings as errors for all proof modules. The Lake manifest has no external package.

| Record | SHA-256 |
| --- | --- |
| run-z_syrydx/report.json | `90814b38d73837817012a904c568d79f1a2e23c5f5b225520684a7ca7f29ae91` |
| run-lvx4mkxr/report.json | `d19be519eb23f0ee27890fd4b6a764c5aa25aba5f7bc9e1260b27f93ff3fd57d` |
| source-sha256.json, each run | `8ff297fa202eb68cadd08020e0f7d247933f34d3080c13005ec85fa21adff368` |
| verify.py at kit root | `0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc` |
| BoundReference/Approval.md | `509923bdf338b92c6556ebea7ca65a5845a7542303be38f9ea7a679edc6334de` |
| Challenge.lean | `5bfb91b70c9d9e9c4742b22d4af92d2a521be870bd70bc55954847d481be5873` |
| Structure.lean | `9e9ff5db0da32937c6458b42e0aa181517db2d4727c57d16182b1c6c3c7cb2b5` |
| Solution.lean | `334cad85d7649bc206815005a1b6594fdc9cef689d95e90cc8b9304f95248eb6` |

Both runs used Lean 4.37.0 on x86_64 Linux at commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. Both reports say accepted and sandboxed. I verified the exact four names and configuration, dependency resolution, both builds, both exports, statement comparison, axiom checks and the six successful reports from Lean default, Lean paranoid, lean4lean, nanoda, con-ron and con-leche. The exported targets here are F10–F13. For direct checks of F0–F9 see [the first reproduction](Reproduction.md).

The isolated reference has four expected admission warnings. No proof module imports it. Neither Solution build had a warning or stderr. The outer stderr files were empty. Both builds printed the same 34 axiom dependency sets in `report.build_solution.output.proc.stdout`. Each of restrictCover, twoThreshold, fourThreshold and fourOnly uses precisely `propext`, `Classical.choice` and `Quot.sound`. The same holds for the earlier declarations except tableSize, which uses only `propext`. No additional axiom or unchecked proof step appeared.

## Proof review

All names belong to `Green007.Gaps.Forcing`. The literal claims quantify over a natural cutoff h and use arbitrary predicates on natural numbers. The proof uses the certified F0 prefix for all bounded membership and nonmembership checks. The finite list tests use kernel computation. The proof does not import diagnostic data.

* **F10, restrictCover.** The same P, R and B work on restriction. Free sets remain free. A short translation remains valid if its shift is still at most the new cutoff. Otherwise F4 shows freeness because the shift is now strictly larger. This covers the zero cutoff as well.
* **F11, twoThreshold.** At 56 the predicate is the singleton {47}. Red uses the shift 2 on {1,2,4,6,11,16,26,36}. Blue is {3,8,13,18,28,38,48,53}. The verified cover, translate membership and freeness provide a counterexample to the universal guarantee at 56. Restriction gives counterexamples for all smaller cutoffs. The other direction uses F10 to reduce to 57, then F6 and the enlarged witness bound.
* **F12, fourThreshold.** At 76 take {47,53,72}, the same red list and shift, and blue {3,8,13,18,28,38,48,57,62,69}. All tests are verified. Four strictly increasing witnesses in that three-element predicate are impossible. Restriction covers every smaller cutoff. At 77 and above use F10 and F7.
* **F13, fourOnly.** At 128 both auxiliary sets are free. The first is {3,8,13,18,28,38,47,57,62,69,99,106}. The second is {4,11,16,26,48,53,72,77,82,87,97,102,114,126}. The finite coverage check uses precisely the predicate {1,2,6,36}. Restriction then gives the stated range h≤128. There is no claim that all four values lie below every such h.

F11 and F12 are exact thresholds for guarantees **over all covered predicates**. They do not prove that the lower examples arise as Good for a genuine gap. F13 only registers the coverage assertion. No separate impossibility theorem for five witnesses, optimal cutoff for actual Ulam gaps, gap count estimate, density statement or frequency conclusion is registered here.

## Additional exploratory diagnostic

I separately regenerated the value prefix by counting unordered pairs and screened the three proof lists with Python. The three checks passed. This diagnostic is outside the proof and is not an additional mathematical claim. To replay from GREEN-007, pipe this script to `rtk proxy python -B -X utf8 -` with assertions enabled.

~~~python
from pathlib import Path
from itertools import combinations
import re
d=Path('../Runs/run-z_syrydx/Sources')
source=(d/'Solution.lean').read_text(encoding="utf-8")
def nums(s):return [int(x) for x in re.findall(r'\d+',s)]
pairlist=[nums(a) for a in re.findall(r'let (?:R|B) : List Nat := \[(.*?)\]',source)]
cutoffs=(56,76,128)
assert len(pairlist)==6
u=[1,2]
for n in range(3,155):
 if sum(i+j==n for i,j in combinations(u,2))==1:u.append(n)
pfx=nums(re.search(r'prefixList : List Nat := \[(.*?)\]',(d/'ForceDefs.lean').read_text()).group(1))
assert pfx==u
for i,(h,P) in enumerate(zip(cutoffs,({47},{47,53,72},{1,2,6,36}))):
 R,B=pairlist[2*i:2*i+2]
 assert set(R)|set(B)|P=={x for x in u if x<=h}
 assert all(abs(y-x) not in u for x,y in combinations(B,2))
 if h<128: assert all(2+x in u for x in R)
 else:assert all(abs(y-x) not in u for x,y in combinations(R,2))
 print(h,len(P),len(R),len(B),'passed')
print('PASS')
~~~

Any change to proof inputs or intended scope requires fresh review.
