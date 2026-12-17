# GREEN-007 · Construction01 · Independent statement assessment

**Approved for comparison, V1–V4 only.** Signed by the independent AI statement reviewer (table_ref) on 2026-12-17T11:38:27.2822645+01:00, Stockholm time. No proof or other review was consulted or compared. Mathematical status remains exploratory and unverified.

## Reference frozen before proof comparison

Paths below are relative to Construction01. Hashes use SHA-256 over file bytes.

| Input | SHA-256 |
| --- | --- |
| Reference/Challenge.lean | `48047aa8e18f1cea2a0e1517d03a30a28675e002a260960fd0e0fb1afa2b0766` |
| claims.json | `ff16c2ca225153fd3fffa9d472f0676882703e343f22b0f007cc368a85f70217` |
| Green007.lean | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| TargetMap.json | `2b13a9fba6336d7612da6991997b6ec5484b2529bbec9ad9d470b39adce4aa94` |

I read the project brief and construction registration in ../Research.md, then traced the four inventory entries through TargetMap.json to Green007.lean, lines 99–109, and their constituent definitions. TargetMap's original source path describes the upstream copy. Its digest matches the local definition file. The definitions import only Init. Each reference has the registered name under Green007.Proofs and the exact named proposition under Green007.Obligations. There are no additional parameters, assumptions, instance choices or conclusions in the reference. These are specifications of value-table construction.

## Statement checks and boundaries

- **V1.** `Green007.Proofs.tableSize : Green007.Obligations.tableSize`. The variable N runs over all naturals, and size counts array entries including the unused false entry at zero. The statement includes the singleton base case N = 0. It concerns length, without claiming a count of members.
- **V2.** `Green007.Proofs.prefixStable : Green007.Obligations.prefixStable`. The binder order is N then x, both natural, followed by x ≤ N. Both zero and the right endpoint are included, also when N = 0. The premise is attainable, for example x = N. Equality is Boolean lookup against the diagonal definition of ulam. The default false for missing entries in bitAt is explicit. No claim concerns out-of-range lookup. V1 separately covers actual size.
- **V3.** `Green007.Proofs.oneRepresentation : Green007.Obligations.oneRepresentation`. First quantify an arbitrary total Boolean membership function s, then every natural x. Both directions are required. ValuePair imposes positivity, strict order, both memberships and the exact sum. UniqueValueSum asks for existence and uniqueness of both coordinates. Compare the count's smaller summand a, its complement x − a and the range from 0 to x exclusive. The strict guards exclude zero even if s 0 is true, the diagonal and reversed copies. The scope includes x = 0, 1, 2 and possible multiple representations. No hypothesis assumes the desired count or restricts s to this table.
- **V4.** `Green007.Proofs.valueRule : Green007.Obligations.valueRule`. The equivalence is for every natural x. Zero is outside both seed cases and the guarded branch. Seeds 1 and 2 require no pair. The condition x > 2 applies only to the unique-sum branch. Both summands are tested by ulam. Positivity and the sum constraint require earlier values. The proposition asks for the connection from the finite table rule to this predicate without assuming any representation theorem or infinite enumeration.

These checks concern the intended scope of each formula. The original strict least-next rule for a one-based sequence still needs separate existence and correspondence arguments. No density, Fourier, enumeration, unboundedness or novelty claim is approved here.

## Procedure and follow-up

I followed ../../STANDARD.md and inspected the example reference, Lake settings and reference exception in ../../verify.py. Under its isolated specification convention the four `by sorry` bodies occur only in Challenge.lean. Keep this module entirely outside the proof dependencies. I checked the four digests with `Get-FileHash -Algorithm SHA256` and compared each map entry's wording, name, proposition and reference text against the inventory and local declarations with PowerShell using `rtk proxy pwsh -NoProfile`. All four entries matched. No scope objection remains for these bytes. Recheck any changed input. No Lean compilation, proof validation, independent reproduction, paper review or human peer review is asserted by this assessment.
