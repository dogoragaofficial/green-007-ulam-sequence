# Study 04. Excess mass under a two-part cover

17 December 2026, 13:18–13:19 CET. Internal AI author force_math. **Local strict Lean checks passed for S9 and S10.** These are author tests only. Formal comparison, independent reproduction, manuscript review and any final release remain separate.

## Statements and argument

The source of the statements is ../Density/claims.json. The file ../Density/MassDefs.lean defines mass and Heavy. It imports the earlier ShiftDefs module. No external sources or experiments entered the proof. Only Splitting.lean belongs in the comparison project. The other files are evidence.

Mass adds the excess of each eligible gap above a chosen truncation, using natural subtraction. Thus a gap below the truncation contributes zero. The first n slots are inspected and the right endpoint must lie in the half-open interval [X,2X). Heavy requires a single positive integer d such that, for every truncation T and every starting index J, some j at least J and some prefix n have d times the mass in [2^j,2^(j+1)) strictly greater than 2^j.

**S9, massSplit.** Cover the eligible P slots of gap greater than L by Q or R. At a slot contributing to P, write g for its gap. The excess at L+T+V vanishes if g≤L. Otherwise at least one of the eligible Q or R terms occurs in the same interval. Either of its respective excesses at T or V dominates the P term when present. Overlap causes no problem since both summands are nonnegative. Induction on the prefix length establishes the stated inequality. Neither greediness nor any monotonicity of u enters this claim.

**S10, heavySplit.** Let d witness heaviness of P. If both parts failed to be heavy, apply each failure with coefficient 2d. There would be truncations T,V and starting indices J₁,J₂ such that 2d times each corresponding mass is at most 2^j for every sufficiently late j and every prefix. Apply heaviness of P with truncation L+T+V and index J₁+J₂. At the resulting j,n both upper bounds hold. Adding them and using S9 gives 2d times the P mass at most 2·2^j, contrary to its strict lower bound. The disjunction does not identify which part is heavy or give a common coefficient for repeated applications. No density conclusion follows from these two statements alone.

## Local build and checks

- 13:18. Read the register and definitions and confirmed that ../Density/.lake/build/lib/lean/MassDefs.olean existed. Used the installed Lean 4.37.0 binary, commit 8ace68f13a4e75a6379035dc8cb6366221ca8c1d. The source imports only MassDefs. No placeholders, extra top-level lemmas or unverified computed values were used.
- 13:18. First draft failed strict elaboration with exit code 1. Both occurrences of if_pos were deprecated in this toolchain. MassDraft01.lean.txt and MassDraft01.log preserve that attempt. Replaced only those occurrences with ite_eq_left. The second strict build exited 0 with an empty MassDraft02.log. MassDraft02.lean.txt is the final source snapshot. 
- 13:18–13:19. Separate InspectMass.lean ascribed the two registered types and printed dependencies. Exit code 0. InspectMass.log lists only propext, Classical.choice and Quot.sound for both. MassInputs.sha256 records Splitting.lean and InspectMass.lean here plus claims.json and MassDefs.lean in ../Density. Delivered the source hash to the Lead and checked the recorded inputs again. The final SHA-256 for Splitting.lean is 816313ae7977016361d58cf8e9c6b95d5ed141c7056ae4a809b6252035fd682f.

## Commands

The original commands ran through rtk proxy pwsh -NoProfile from the Graph author directory. The working imports were already compiled in the sibling Density project. In a fresh copy these commands reproduce the local checks. The failed attempt used the same compiler invocation on MassDraft01.lean.txt copied as Splitting.lean with its output directed to MassDraft01.log.

~~~powershell
$env:LEAN_PATH="$PWD;$(Resolve-Path ../Density/.lake/build/lib/lean)"
$lean=(Resolve-Path ../../../../lean-4.37.0-windows/bin/lean.exe)
& $lean --version
Copy-Item Splitting.lean MassDraft02.lean.txt
& $lean -DwarningAsError=true -o Splitting.olean Splitting.lean *> MassDraft02.log
if ($LASTEXITCODE -ne 0) { throw 'Splitting' }
& $lean -DwarningAsError=true InspectMass.lean *> InspectMass.log
if ($LASTEXITCODE -ne 0) { throw 'InspectMass' }
Get-FileHash Splitting.lean, ../Density/claims.json, ../Density/MassDefs.lean, InspectMass.lean | ForEach-Object { "$($_.hash)  $(Split-Path $_.Path -Leaf)" }
~~~
