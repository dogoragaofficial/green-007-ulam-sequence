# Study 03 | Independent reference decision

**Approved for comparator statement use only**, 17 December 2026, 12:35 CET. Independent AI reviewer force_review. The approved [Challenge.lean](Challenge.lean) has SHA-256 `42540d24ef034c4a041c76bc81f998fa226029b0538b11e70e80c8b597025ee5`. It contains ten unproved specifications. It and the name-checking module must stay outside the solution import closure. I have neither read nor written a proof for this study. No approval of a solution, publication, originality, empirical finding or human review is implied.

## Question and remit

I used the [frozen project brief](../Brief.md), its distinction between the density and Fourier questions of [Green, problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5) and the separate lower-density milestone, and [the architect's note](../../../Architect/GapForcing01/GapForcing.md), especially §§1, 3 and 4. The catalogue link is in the brief. I did not repeat the external literature search. The catalogue and Green motivate the study. Neither supplies these statements.

The proposed inventory is for structural facts about actual consecutive gaps and auxiliary finite predicates. F8 and F9 are stronger proposed thresholds than the original two-row argument in §4. The targets do not purport to count arbitrary-length prefixes of all alternative pairs, prove the special-summand class bounds, bound the multiplicity of individual missing values, establish either Study 02 hypothesis, solve a density question or explain a signal. Such claims would require separate checks.

## Statement review

I checked Green007.lean, GapDefs.lean and ForceDefs.lean as definitions. The original greedy rule uses seeds 1, 2, strict increase on positive indices, one unordered pair of distinct preceding indices and exclusion of every strictly intervening eligible integer. The one-based input u has its zeroth entry unused. U means the independent value predicate from the recursive table. A proof combining U with the greedy rule must use a checked bridge between these conventions. Slot m starts at the term with index m+2 and ends at index m+3, so slot zero uses the second and third terms. All indices, values and cutoffs in the reference have type Nat. The namespace for all ten statements is Green007.Gaps.Forcing.

- **F0, prefix.** The domain is by value from zero through 154 inclusive, with equivalence in both directions. The explicitly named list is part of the vetted definitions. The target does not count the first 154 terms. The quoted name «prefix» avoids a parser keyword and resolves to the same fully qualified declaration as in the inventory.
- **F1, forcedAlternative.** A positive member v strictly below the gap demands an alternate unordered pair in increasing order for p+v. Edge forces both members strictly between v and p, so it excludes the original pair and the diagonal. Membership of v is a hypothesis here.
- **F2, mixedHoles.** With p and z the endpoints, take an ordered Edge(s,t), x=p−s and y=z−t. The two missing coordinates are hypotheses, also recorded in the conclusion. Additional conclusions include positivity, the open gap location of the sum, x+y+v=z and the absence of that sum. Natural subtraction cannot truncate a legal coordinate to zero. This statement does not assert that every orientation gives two absent entries. It does not require membership of v, order s<t, or x≠y.
- **F3, mixedInjective.** The two inputs refer to the same u. Equality is coordinate by coordinate with the same orientation of the map, and implies equality of slot, offset and both input summands. The claim is stronger in scope than an assertion restricted to good orientations, since it omits both absence hypotheses and both offset memberships. There is no inference of injectivity of a single coordinate or of an unordered output.
- **F4, translateFree.** Free tests both endpoints v,w among members from 1 through h, ordered strictly, and requires a member difference w−v. A member a strictly above h defines the translated predicate. The strict comparison prevents diagonal collisions in the two competing representations. The h=0 case is harmless. Free does not assert all pairs in its set avoid all positive differences.
- **F5, coverGap.** The quantifiers give one choice of predicates R,B per fixed u,m,h where 1≤h<g. The cover must work simultaneously for every positive member v≤h. It is an inclusive union, with no disjointness assumed. B is free. R is free or lies inside one translate by a fixed positive member a≤h. The latter implication R(v)→U(a+v) is required for every natural v. No choice of a separately for each failure is permitted. Good includes the membership and positivity of v, its strictly interior offset, and an oriented legal pair witnessing both missing entries. No extra size or angular restriction was introduced.
- **F6 and F7, twoProbes and fourProbes.** These quantify over an arbitrary predicate P on naturals. Covered P tests the cover on member probes. The literal conclusions Two P 57 and Four P 77 assert, respectively, two and four strictly increasing positive integers through the stated inclusive bound satisfying P. For arbitrary P the conclusions do **not** themselves require U membership. This distinction was raised with the Lead. Presenting the generic statements as requiring membership would overspecify the approved type. Setting P=Good restores that membership automatically. Covered is not inconsistent, as the always-true predicate with both auxiliary sets empty demonstrates.
- **F8 and F9, twoRows and fourRows.** These require, respectively, g>57 and g>77. They allow v=57 or v=77 within the indicated cutoffs. The chosen values are distinct Ulam probes with at least one good orientation each, on that same gap. The assertions do not request that all orientations work, or that the criteria hold at equality of g with the relevant threshold. The 77 case is unconditional on the number of shared special summands. No conclusion that such gaps occur infinitely often is registered.

## Independent checks and scope

The earlier existence and correspondence project supplies context for nonvacuity, with verification of those imports an obligation at proof review. As an additional **exploratory** screen I independently accumulated unordered distinct sums forward from the two seeds in [diagnostic.py](diagnostic.py). The resulting prefix agreed with the 34 listed entries through 154. The screen located gaps 2178 to 2247 and 4800 to 4878 satisfying the two strict tests and found sample good orientations. See [Run01/diagnostic.log](Run01/diagnostic.log). These numbers are unverified by Lean here. They are smoke tests only, not references, proof steps or claims for publication. F0 concerns exactly the bounded membership equivalence and is separate from the examples. The large raw data files were unnecessary.

The original claim keys and comparator target names agreed in the same order. I compiled only the three definitions, the isolated reference and the ten name checks in a fresh directory using the kit's Windows Lean 4.37.0 binary. All invocations returned 0. The definitions and name checks passed with warnings as errors. Exactly ten intentional reference warnings appeared. [Run01/check.log](Run01/check.log) records the version, command arguments, ten warnings and actual types of all requested declarations. No solution or comparator was run. A later comparator acceptance and independent clean reproduction are both required.

To replay from Reference in a separate working copy, put the kit's matching Windows Lean bin directory on PATH. In this example Run01 holds the archived logs and Names.lean. The remaining copies and generated objects are disposable.

~~~powershell
Copy-Item ../Proof/Green007.lean,../Proof/GapDefs.lean,../Proof/ForceDefs.lean,Challenge.lean Run01
Set-Location Run01
$env:LEAN_PATH="$PWD"
rtk proxy lean --version
rtk proxy lean -DwarningAsError=true -o Green007.olean Green007.lean
rtk proxy lean -DwarningAsError=true -o GapDefs.olean GapDefs.lean
rtk proxy lean -DwarningAsError=true -o ForceDefs.olean ForceDefs.lean
rtk proxy lean -o Challenge.olean Challenge.lean
rtk proxy lean -DwarningAsError=true Names.lean
Set-Location ..
rtk proxy python -B -X utf8 diagnostic.py
~~~

## SHA-256 record

Paths are relative to this decision. The four Lean copies in the first run matched the originals after elaboration. Review changed inputs afresh.

| File | SHA-256 |
|---|---|
| Challenge.lean | `42540d24ef034c4a041c76bc81f998fa226029b0538b11e70e80c8b597025ee5` |
| ../Proof/Green007.lean | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| ../Proof/GapDefs.lean | `e527ff1d89b9be44513b2aae7e056d8c94b774c6738291e88f2e6d981e1aa624` |
| ../Proof/ForceDefs.lean | `b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d` |
| ../Brief.md | `5a3f200a7dc4c860a0429392d56244b5330043185630573f26d16121c9ba3459` |
| ../Proof/claims.json | `d1795d65eaee82096ad74197c6dcc0e34923139282dc1ce0c38f7d18660fc83c` |
| ../Proof/comparator.json | `682f655dcdcfe67a0e3e56cd01a3d6b2a0d13662b4bdf8eb44a418ad94213181` |
| ../Proof/lean-toolchain | `32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e` |
| ../../../Architect/GapForcing01/GapForcing.md | `9c29bb5320e9e16610039deae9b89baa318aeaabfac8db02e7b786ad0d1bd531` |
| Run01/check.log | `95b8a83c33eb34b849b6f9dc25d3ed6d992272d30d2ac4eda2e7039b07170000` |
| Run01/Names.lean | `c32d94039bfe993ead8c04acdc143eb663b47d4beabd7c2c5221d0030585fccb` |
| diagnostic.py | `3d2e9483a6a6290b5a568fe64fab18d8528f9783ac81a505eeaf671d6269928b` |
| Run01/diagnostic.log | `d35e5bbe4ef358d2b3958b6807c369c9babdd58f2c75bce542f536dc4302d387` |
