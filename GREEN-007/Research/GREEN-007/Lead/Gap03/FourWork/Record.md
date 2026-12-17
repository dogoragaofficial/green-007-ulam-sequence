# GREEN-007 | F7 proof development

17 December 2026, 12:33–12:40 CET. Internal AI author force_math. **Local strict elaboration only.** A separate reviewer and the Lead determine the exact approved comparison, manuscript and release. No claim of human review or novelty. My prior exploratory inspection of the architect’s argument is not an independent review of this proof.

## Statement and method

[Four.lean](Four.lean) contains only Green007.Gaps.Forcing.fourProbes. For every predicate P on naturals, Covered P 77 implies Four P 77, with strict order and upper endpoint included. The data are the registered F7 target in ../Proof/claims.json, shared ForceDefs.lean and the Lead’s separate Prefix.lean proof. No comparator reference or input experiment is imported. The argument uses the two-set cover, not the stronger endpoint structure.

For two free sets, join probes whose absolute difference is a Ulam number. Each free set meets the clique (1,2,3,4) in at most one vertex. Two such sets cannot cover an odd cycle, since assigning each covered vertex a containing set would alternate along the cycle. Use the disjoint cycles (6,8,11,47,53) and (16,18,36,72,69). The implementation makes the elementary cases explicit. It extracts the two ordered clique vertices and orders the two cycle witnesses afterwards.

For a short translation by a, use these eight edges.

| Label | Pair | Label | Pair |
|---|---|---|---|
| A | (8,77) | E | (1,2) |
| B | (47,48) | F | (4,6) |
| C | (53,57) | G | (36,38) |
| D | (69,72) | H | (18,26) |

Among ABCD, EFGB, FHGC and HGBD, at least one group avoids the translation at both ends of all four edges. The local packs proof checks all a in Fin 78 belonging to prefixList, by kernel reduction. The right endpoint 77 and the translate 77 explain the safe cutoff 154. The other free set cannot cover an edge. In ABCD the witness from A is either the very first or last among the four. The other three groups are already ordered with no interleaving. The finite reasoning and probe facts are checked from the real prefix proof. The Python search served only to find candidates.

## Dated work log

- 12:33–12:35. Read F7 and shared definitions. Explored ordered matchings after removing each possible small translate. Case a=2 suggested one long enclosing edge. Exhaustive search over four ordered, disjoint edges with two preselected groups found the four groups above. The data checking script and its output for the fixed choices are in ../Math. No external sources or random choices.
- 12:35. An initial bare declaration named prefix failed because it is a Lean keyword. Used the quoted identifier «prefix». The first author test used a temporary, isolated statement placeholder while the Lead’s source was developing. It was replaced entirely. No tested placeholder proof has been delivered. Draft01.lean.txt failed with the automated proof search reaching branch, instance and heartbeat limits. See Draft01.log.
- 12:37. Copied the Lead’s actual verified-by-elaboration Prefix.lean, Construction.lean and other source modules to the separate Clean directory and compiled them there. See Clean/base.log. Draft02 used this genuine proof and kernel evaluation of the translation table. Increasing elaboration limits alone did not repair the branch failures or synthesize the large decision instance. See Draft02.log.
- 12:38. Draft03 replaced the two search calls by explicit case analysis and alternating color implications. The remaining failure was synthesizing Decidable for the finite table. Draft04 raised synthInstance.maxSize locally. No checker options were disabled. This file elaborated successfully with warnings as errors. Draft03 and Draft04 were tested under temporary module name Trial in Clean. The final source was separately checked as Four with a fresh output object. The locally isolated input statement was replaced with the exact real Prefix module and its compiled dependencies. See final.log (zero bytes on success), Inspect.lean and inspect.log. Both final exit statuses were zero. The actual dependency printout lists propext, Classical.choice and Quot.sound. The Lead may rename Four.lean to Probes.lean without changing its bytes, then compare it independently under the registered project.
- 12:39–12:40. Rechecked selected edge packings and witnesses using ../Math/search.py. Those auxiliary exploratory checks do not enter the proof. Reported hashes and results to the Lead.

## Local reproduction

In an empty directory copy the five dependencies Green007, GapDefs, ForceDefs, Construction and Prefix as Lean files from the Lead's Proof folder and Four.lean and Inspect.lean from this author folder. Set LEAN_PATH to that directory. Use the installed 4.37.0 toolchain. The following commands reproduce the local checks. The final #print axioms belongs to Inspect.lean and the Lead's assembled Solution.lean.

~~~powershell
$env:LEAN_PATH="$PWD"
foreach ($f in "Green007","GapDefs","ForceDefs","Construction","Prefix","Four") {
  rtk proxy lean -DwarningAsError=true -o "$f.olean" "$f.lean"
  if ($LASTEXITCODE -ne 0) { throw $f }
}
rtk proxy lean -DwarningAsError=true Inspect.lean
~~~

| Input | SHA-256 |
|---|---|
| Four.lean | 190c624eee610aa5042ef75ae5b6c73abcbe0f6ac912ce8c4f5c501c993a49fe |
| Prefix.lean at author test | 1802bd9ea26b58d8cf70a8650e152882d1aa43338441f71d4a8cd7d406b217b5 |
| ForceDefs.lean | b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d |

Changes to shared inputs require fresh checking. Historical draft logs are evidence only. Do not copy the entire author directory into a comparator project.
