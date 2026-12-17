# F6 | Two probes through 57

17 December 2026, 12:35–12:37 CET. Supplemental AI proof author. **Exploratory draft**, pending independent statement, comparator, clean reproduction and manuscript checks. No external sources or human review.

## Task and inputs

Use the single F6 declaration in [the registered inventory](../Proof/claims.json). For every predicate P on natural numbers, Covered P 57 implies Two P 57. See [ForceDefs.lean](ForceDefs.lean) for the exact meaning of coverage. The sole import of [Two.lean](Two.lean) is [Prefix.lean](Prefix.lean), copied from the Lead's Proof folder. No stub was needed. No input from the large-scale experiments, the source/shift diagnostic, or the numerical audit is used in this proof. The F6 author previously performed that exploratory data audit, distinct from independent review of F6.

## Proof

The defining property of a free set excludes simultaneous membership of two probes x < y with positive x, y at most 57, and y−x in U. When both exceptional sets are free, use the two separated triangles (1,2,3) and (4,6,8). If all three vertices of a triangle miss P, every vertex belongs to at least one of the free sets. A set containing the first vertex cannot contain either of the other two, so they would both belong to the other set. This contradicts freedom. Taking one P witness from each triangle gives witnesses in increasing order.

In the translation branch, the red set is contained in the set of probes v with a+v in U, for one a in U and 1 ≤ a ≤ 57. A finite list check gives two possible pairs of edges. For each such a, all four translates by a of at least one row below are absent.

| First edge | Second edge |
|---|---|
| 11, 13 | 26, 28 |
| 47, 48 | 53, 57 |

The translate check is a closed proposition about prefixList, proved with decide +kernel. Every translated value needed is at most 114, within the formal prefix through 154. The prefix theorem transfers the absences to U. All edge endpoints and differences are present by the same prefix theorem. Thus red misses all four vertices of the chosen row. The blue free set cannot occupy both endpoints of either edge. Coverage supplies a P witness on each, in two separated integer intervals. These yield the two ordered witnesses.

## Process and checks

At 12:35 I checked the registered F6 target and its definitions. A search over ordered disjoint probe edges suggested the two displayed rows. Specifically, enumerate edges x < y in U up to 57 for which y−x is present. Pair edges with strictly separated endpoints. For each pair list the a through 57 missing all four shifted probes. Pick the pair covering the most a, then a pair covering all remaining a. This search guided the choice of constants only. All necessary finite facts are checked in the kernel.

I prepared the first draft against the real Prefix source in an isolated folder, rebuilt that module in this folder and also tested against the Lead's previously compiled Prefix. No failed drafts, stubs, warnings or repairs. The draft used a local increase to the heartbeat allowance, no weakening of the kernel. The copy in Check01 appends only an exact type ascription and an axiom query. Neither the copy nor the sandbox is a proof dependency.

With the kit's Lean 4.37.0 bin folder on PATH, from this working directory, the local commands were

~~~text
rtk proxy lake build Prefix
rtk proxy lake env lean -DwarningAsError=true Two.lean
rtk proxy lake env lean -DwarningAsError=true Check01/Check.lean
~~~

Both strict runs of Two.lean exited 0 with no diagnostics. The second used the Proof folder's compiled modules by setting LEAN_PATH to its .lake/build/lib/lean directory and running lean directly. See [prefix build](prefix01.log), the empty output files draft01.log and draft01a.log, and [axioms](Check01/check.log). The axiom report lists propext, Classical.choice and Quot.sound. These are local development checks only.

| File | SHA-256 |
|---|---|
| Two.lean | 64dd9fedf14de6099a6278237a3ef88f69a7072068f0335859689bb9c18bf755 |
| Prefix.lean | 63e908a85130620866f864fbdaa1ca7a3366d2927d38fba2937e64c86e2ac130 |
| ForceDefs.lean | b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d |
| Check01/Check.lean | df9647ef7f243fb06e30455694d0730f081182778eabd312ff4728c183e7b223 |
| Check01/check.log | 03dacd58898904f038af71ba6788b788c3fd841e24f6914c8f5a17d53f806214 |

This statement does not by itself prove the coverage condition for a gap or supply a gap-count estimate.
