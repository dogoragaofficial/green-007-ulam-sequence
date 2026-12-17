# GREEN-007 · Study 04 · independent statement decision

**Approved for comparator statement use only**, 17 December 2026 at 13:13 CET (Europe/Stockholm). Independent AI reviewer force_review. The approved [Challenge.lean](Challenge.lean) contains eight unproved targets. I did not consult any Study 04 proof or draft. This decision covers the formal targets, subject to the wording clarification on S1 below. It does not accept a proof, a paper or a claim of originality. No human review.

## Question and definitions

I checked [Green, 100 Open Problems, p. 5, Problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5) in the saved page image, the [brief](../Brief.md) with its [catalogue](https://www.unsolvedmath.com/problems/GREEN-007) quotation, the independent initial reading and the [Study 03 manuscript](../../Gap03/Paper/Paper.typ) against the definitions and both target inventories. Green asks about positive density and Fourier behavior. Study 04 asks a narrower structural question concerning any gap that is sufficiently long. These targets do not address Green's two questions directly.

All numerical variables have type Nat. Greedy starts with 1 and 2 at indices 1 and 2. Positive indices increase strictly. The next term is eligible and every intervening candidate is excluded. Its unique representation uses distinct increasing earlier indices. The zeroth entry is irrelevant. Write p and z for terms m+2 and m+3, and g for z−p. Slot m=0 is allowed. U is the separately defined value recursion. The earlier existence and correspondence work on these same definitions is relevant to nonvacuity and must be checked when verifying dependencies. Green007, GapDefs and ForceDefs match the Study 03 definitions byte for byte.

The graph has vertices On(k,h), the members of U in (k,h]. An edge joins v<w when w−v belongs to U. Independent tests only those vertices. Split allows two independent predicates to overlap, provided their union covers every vertex. Link(p,r) requires 0<r<p, U(r) and U(p−r). A midpoint is permitted. Link itself does not demand U(p) or a pair of distinct parents. Hit adds U(r+v) and does not by itself demand U(v). Large(h,r) means r=0 or r>h. A zero shift cannot hit. Escape requires a **single** vertex avoiding both hits.

## Target check

All eight names are in `Green007.Gaps.Forcing`.

* **S1, coverTwo.** At each 0<h<g, one choice of a,b,e must work for all positive U members through h. Membership in Good, equality to e, or either hit is sufficient. The second shift is zero or strictly above h. The first is unrestricted. The disjunction imposes Link only through a successful hit. It does not force both shifts to be linked, used, nonzero or distinct. Read the inventory shorthand as **up to two linked shifts plus at most one exceptional offset**. The exceptional e need not be a vertex. The sets need not be disjoint. I notified the Lead of this wording constraint.
* **S2, hitIndependent.** All p,r,k,h are permitted. There is no assumption U(p). Zero or an invalid link gives an empty hit predicate. If k≥h the vertex interval is empty. The substantive case is a linked shift above h with vertices present.
* **S3, oddObstruction.** Two adjacent U members k<v<w hit shifts a,b above k linked to the same p. U(p) is a separate premise. The offsets and shifts need not all be distinct. Neither shift is required to be large relative to w. The conclusion forbids Split on the whole interval (k,p+w]. It does not name a particular cycle or prohibit a split on every smaller graph.
* **S4, fixedEscape.** Only this target explicitly assumes gaps are unbounded, in the sense that every natural threshold is exceeded. The first shift a and k are fixed before choosing h strictly larger than both. This h works for every slot with g>h and every second shift zero or above h. The escaping vertex may depend on the slot and the second shift. Unboundedness is left unresolved.
* **S5, uniformEscape.** The new h depends only on u and k. It precedes the universal quantifiers for the slot and both shifts. Now h need only exceed k. The first shift may equal or exceed h. Escape does not require the vertex to be good.
* **S6, goodTail.** For all gaps longer than one common h>k, at least one good probe must lie in (k,h]. A proof using S1 and S5 has to account for the exceptional e. A single escape is not automatically good.
* **S7, manyGood.** For each prescribed n and k the same h>k works across all qualifying gaps. Many supplies one function per gap. Its first n entries, indexed from zero, increase strictly and satisfy Good with values in (k,h]. This asserts at least n witnesses. The definition of Many alone does not impose U membership, whereas Good does.
* **S8, manyPairs.** For that same pattern of quantifiers, five functions of type Nat → Nat are chosen after the slot. For i<n the member offset f(i) belongs to (k,h]. Edge gives distinct members s(i),t(i) strictly between f(i) and p with sum p+f(i), in either orientation. The positive missing coordinates x(i)=p−s(i) and y(i)=z−t(i) have missing sum z−f(i) in (p,z). Subtraction cannot truncate either coordinate. As i increases the offsets strictly increase and sums strictly decrease. Distinct indices require a difference in at least one coordinate. Equal coordinates within a pair are allowed, and a single coordinate may recur. Only the sum is required to lie in the gap.

## Boundary and scope decision

As informal checks of the hypotheses, the initial consecutive values 4 and 6 allow h=1 in S1. For S2 one can test p=4, r=2, k=0, h=1. For S3 one can test k=0, v=a=1, w=b=2 and p=3. These examples are diagnostic only. They are not additional claims or proof steps. The existence of a greedy sequence by itself cannot establish unbounded gaps.

For S7–S8 the case n=0 retains h>k and imposes no conditions on function entries. For n=1 the pairwise comparison is empty. For all n the functions beyond index n−1 are unconstrained. There is no assertion that a qualifying gap exists. If gaps are bounded, S5–S8 can hold by choosing a threshold beyond all gaps. Otherwise they describe every qualifying gap, with no numerical rate. The offset bound is uniform across those gaps, while the actual offsets need not be the same. The inventory includes no separate assertion about sharpness, individual coordinate reuse, frequency of gaps, density or phase behavior.

## Isolated elaboration

The [log](Run01/check.log) records the local Windows Lean 4.37.0 version, exact commands, eight warnings and all printed types. In a fresh Run01 I copied only the four definition sources and the reference, with LEAN_PATH set to that directory. The four modules compiled with warnings as errors in dependency order. Challenge imports only ShiftDefs and gave precisely eight expected admission warnings. [Names.lean](Run01/Names.lean) checked each fully qualified name with warnings as errors. I compared the printed types with the inventory and verified the input copies after elaboration. The claim keys and configured names agree exactly and in order. All commands succeeded. Neither Challenge nor Names may enter the solution dependencies.

To reproduce from Reference in a separate working copy, with the matching Windows Lean bin directory on PATH, use the saved Names.lean and the following commands.

~~~powershell
Copy-Item ../Proof/Green007.lean,../Proof/GapDefs.lean,../Proof/ForceDefs.lean,../Proof/ShiftDefs.lean,Challenge.lean Run01
Set-Location Run01
$env:LEAN_PATH="$PWD"
rtk proxy lean --version
rtk proxy lean -DwarningAsError=true -o Green007.olean Green007.lean
rtk proxy lean -DwarningAsError=true -o GapDefs.olean GapDefs.lean
rtk proxy lean -DwarningAsError=true -o ForceDefs.olean ForceDefs.lean
rtk proxy lean -DwarningAsError=true -o ShiftDefs.olean ShiftDefs.lean
rtk proxy lean -o Challenge.olean Challenge.lean
rtk proxy lean -DwarningAsError=true Names.lean
~~~

## SHA-256 at approval

| File relative to this decision | Digest |
| --- | --- |
| Challenge.lean | `ed3d136e8d6e69a1f32832ab07e03712f60b554b7f5c28d1e67a04c5e820b0fc` |
| ../Proof/Green007.lean | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| ../Proof/GapDefs.lean | `e527ff1d89b9be44513b2aae7e056d8c94b774c6738291e88f2e6d981e1aa624` |
| ../Proof/ForceDefs.lean | `b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d` |
| ../Proof/ShiftDefs.lean | `e9b70f1e5974b449af9bf9e6a7ac56b2c7af5263c2790836ca53e13fcc6073e8` |
| ../Brief.md | `fd6cb8141081ef28ee2331af63ba9c302742e270ea622dae045e25115b507a0d` |
| ../Proof/claims.json | `c097b7a23ca1999130a9765d5a2faaad6f01cd872ed9b0145163c9c7aa3523ff` |
| ../Proof/comparator.json | `25b667a49a8bb7500dbb4f5cb5c6ec6a83d54d228edd13889c6c227bee22e32d` |
| ../Proof/lean-toolchain | `32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e` |
| ../../../Independent/Green-source.pdf | `e06971245914947f152550dee59bbb29fe0e798f0c51b2bc2557f824c2f9a44a` |
| ../../../Independent/Green-page5.png | `d5890c47167e1aa1699a5266f7d5ade7b8c6589188018c42be6b3297c72620d8` |
| ../../../Independent/01-Independent-reading.md | `ecf47058413a3980bb762f9356b61568ef101f5646a6af578118ca5a380578ae` |
| ../../Gap03/Paper/Paper.typ | `4eec1e55b52c5aa0176e3fe3434607a720ebe45ae5ad200a11b0893a22da4652` |
| Run01/check.log | `8dcf881144cf26cf3651dab639971ed08c7a6c67c0b569b80fdc71f432870669` |
| Run01/Names.lean | `2924e702245a1138186012869634223a8ac6af3df29427643fcb4e955b30524a` |
| ../../../Sources.md | `eaea6ba746bf0f76ad5cae8f7048c2bb92dbdd08905e05690468a71748ffa818` |

The archived source material and working bibliographic records are review context. Recheck changes to the formal inputs or intended scope before accepting proofs.
