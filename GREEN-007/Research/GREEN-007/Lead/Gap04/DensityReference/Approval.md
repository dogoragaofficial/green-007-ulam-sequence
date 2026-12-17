# GREEN-007 · Study 04 · independent statement decision for S9–S14

**Approved for comparator statement use only**, 17 December 2026 at 13:19 CET (Europe/Stockholm). Independent AI reviewer force_review. [Challenge.lean](Challenge.lean) contains six comparator specifications and is outside the proof closure. I reviewed the [registered targets](../Density/claims.json), definitions and prior results before inspecting any new density proof. This decision covers neither the new proofs nor a manuscript, priority or human review.

## Exact meaning of the density milestone

The [brief](../Brief.md) distinguishes three questions. In the [Study 02 manuscript](../../Gap02/Paper/Paper.typ) the lower-density milestone L means that there are positive natural q and N₀ such that N≤qA(N) at all natural N≥N₀. The count A uses the recursive table for the classical sequence and values 1 through N inclusive. This is precisely `Green007.positiveLowerDensity`. Its negation does not assume convergence to zero. A positive limiting density and Green's Fourier question are separate. The letter L in the first two registered formulas is only a natural gap cutoff.

The four shared definition modules are byte-identical to their S1–S8 versions. I checked the new MassDefs definitions directly. For a predicate P on gap **slots**, mass sums the natural excess max(g−T,0) over slots m<n satisfying P whose right endpoint lies in [X,2X). The left endpoint may be below X. The prefix starts at m=0, with endpoints u(2),u(3). Here n counts slots inspected and is unrelated to the length of a probe prefix. No count of qualifying gaps replaces the sum of excess lengths. A zero prefix, a zero block width or equality g=T contributes zero as applicable.

Heavy has the order of quantifiers

~~~text
some natural d > 0
    for every natural cutoff T and every starting exponent J
        some natural j ≥ J and some finite prefix length n
            2^j < d · mass(u,P,2^j,T,n).
~~~

The lower bound on selected excess is strictly greater than 1/d times the **block width** 2^j. The denominator is fixed for this family before T and J are given. It may change for another family or probe prefix. No percentage of the total excess or number of gaps is part of the target. An arbitrarily late block suffices for each T and J. The condition need not hold on every late block. A witness block need not serve all truncations simultaneously. I flagged this normalization for the Lead.

## Individual target assessment

All names lie in `Green007.Gaps.Forcing`.

* **S9, massSplit.** The input u may be any sequence of naturals. The single cover hypothesis concerns all P slots with gap strictly larger than L. Q and R may overlap or contain other slots. All three expressions use the same X and n. The left cutoff is L+T+V and the two right cutoffs are T and V. All natural parameters may be zero. The literal conclusion is a summed inequality for every finite prefix.
* **S10, heavySplit.** With the same kind of cover and with P heavy, at least one of the two fixed output predicates is heavy. The disjunction sits outside each entire Heavy condition. A choice of side made anew at each block would not meet this claim. No preservation of the original d is required. Neither S9 nor S10 assumes Greedy.
* **S11, heavyOfFailure.** For any greedy u, failure of L implies heaviness of all slots together. Study 02 part 4 provides the proposed route. A proof must identify mass for the true predicate with the earlier charge and account for all thresholds and starting exponents in the negation of the Budget condition. No hypothesis that L fails has been established.
* **S12, heavyProbe.** For greedy u and a heavy predicate P, after k is specified one fixed v>k belonging to U must work. The new heavy predicate is exactly the intersection of P with the slots where v is good. Works includes both missing coordinates for an oriented witness at the slot's endpoints. The offset is fixed before the new family's d,T,J,j,n. The orientation may vary. There is no assumption here that L fails.
* **S13, persistentProbes.** Given a greedy u and failure of L, one entire function f on natural indices must be chosen first. Its entries are U members and increase strictly, including from index zero. For every length l the slot predicate Shared requires all i<l to work at that very same slot. Thus a single function and joint goodness on a heavy family are essential. Individual heaviness of each probe alone or a new function for each l would be weaker. The empty prefix imposes no Works condition but still requires the family of all slots to be heavy. Positive lengths can use different d and different block witnesses. No one slot or block need witness the whole infinite sequence.
* **S14, lowerOfNoPersistence.** For a given greedy u, excluding every such f suffices for L. This is a contrapositive direction of S13. It does not show the exclusion, the converse, L unconditionally or any positive limit.

## Nonvacuity and boundaries

The construction establishes existence of greedy sequences separately. Heavy is a substantive additional hypothesis. The strict comparison cannot be witnessed by zero mass, and a family with bounded gap lengths cannot witness it for all T. These are semantic checks of the quantifiers. This review makes no mathematical claim of a heavy family for the actual sequence. For S11 and S13 the explicit premise remains open. S14 likewise leaves its exclusion premise unresolved.

## Independent elaboration

I copied only the reference and the five definition modules into a fresh Run01. With the local Windows Lean 4.37.0 binary and LEAN_PATH set to that directory, I compiled the definitions in order with warnings as errors. Challenge imports only MassDefs. It gave six intentional admission warnings. [Names.lean](Run01/Names.lean) then printed all six types with warnings as errors. Every process returned zero. The [run log](Run01/check.log) records the exact command arguments, release, timestamps and signatures. I checked all input copy hashes following elaboration, the ordered names in the two inventories and the printed statement scopes. For replay in a separate working copy from DensityReference with the same Lean bin directory on PATH, use the saved Names.lean and these commands.

~~~powershell
Copy-Item ../Density/Green007.lean,../Density/GapDefs.lean,../Density/ForceDefs.lean,../Density/ShiftDefs.lean,../Density/MassDefs.lean,Challenge.lean Run01
Set-Location Run01
$env:LEAN_PATH="$PWD"
rtk proxy lean --version
rtk proxy lean -DwarningAsError=true -o Green007.olean Green007.lean
rtk proxy lean -DwarningAsError=true -o GapDefs.olean GapDefs.lean
rtk proxy lean -DwarningAsError=true -o ForceDefs.olean ForceDefs.lean
rtk proxy lean -DwarningAsError=true -o ShiftDefs.olean ShiftDefs.lean
rtk proxy lean -DwarningAsError=true -o MassDefs.olean MassDefs.lean
rtk proxy lean -o Challenge.olean Challenge.lean
rtk proxy lean -DwarningAsError=true Names.lean
~~~

## SHA-256 at approval

| File relative to this decision | Digest |
| --- | --- |
| Challenge.lean | `3747c0e2fc2b8e2d77eba469b087245ccd8b7394be62e0877b7b4ef91d979d0c` |
| ../Density/Green007.lean | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| ../Density/GapDefs.lean | `e527ff1d89b9be44513b2aae7e056d8c94b774c6738291e88f2e6d981e1aa624` |
| ../Density/ForceDefs.lean | `b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d` |
| ../Density/ShiftDefs.lean | `e9b70f1e5974b449af9bf9e6a7ac56b2c7af5263c2790836ca53e13fcc6073e8` |
| ../Density/MassDefs.lean | `04143a9415fe0df7f878d22b6f6b7184e5b11a66be314b9d6f531781d8fa0d78` |
| ../Brief.md | `fd6cb8141081ef28ee2331af63ba9c302742e270ea622dae045e25115b507a0d` |
| ../Density/claims.json | `9b3e82507055f7ba81d1b614c618fd87a376d6d12d3221613b83905909183e28` |
| ../Density/comparator.json | `43cdb948c5e0b7fe0381bd2114de6065f7516c86d24c5e23c525935241433ea4` |
| ../Density/lean-toolchain | `32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e` |
| ../Reference/Approval.md | `2cfc720fb69eeca867ce7ea55948bf2c0c923bb156bfffa3d5b3c7fad4cb28ec` |
| ../Reproduction.md | `16e1f7c335adc3b4b3aa6829ad76df52327859f3273960b5d1adf28957e4e98f` |
| ../../Gap02/Paper/Paper.typ | `72aeb1a5b9297ec12ff742f2c526fa986aa4629fbedddb644856322e50c6dc0d` |
| Run01/check.log | `82cff14cfa9d0df16d91213658d1251e0107be0d9ebbebcaddbed4ddd35d912e` |
| Run01/Names.lean | `a40025843396e086fe0c055e8765db3bdc1d814a94067dbfa445c3eba5b7dfec` |

Neither Challenge nor Names may be used by the proofs. Reassess any change to the statements, definitions or intended scope.
