# GREEN-007 | Gap02 reference review

**Decision at 12:01 CET on 17 December 2026. Approved for statement comparison only.** Independent AI statement reviewer, gap_reference. No solution source inspected. No approval of a proof, computational conclusion, novelty, manuscript or final result. No human review.

The reference is [Challenge.lean](Challenge.lean), SHA-256 `d15fd1aae446550042479477837ac6eb7a6e0d41df49c8a68d6ecb3ea8e4ed72`. Its five intentional admissions serve only as comparator targets. Neither this file nor any product of its elaboration may enter a proof dependency.

## Reading and scope

I checked the local brief in Research.md (project brief and L/D/F) and the Counterexample Hunter's Weighted01.md (W1–W3, specifically W3 Test A). This is a review of the proposed gap route to the lower bound L. The original source links, [Green, problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5) and [the target page](https://www.unsolvedmath.com/problems/GREEN-007), are taken from the brief. I did not repeat the external literature search.

All five names are in `Green007.Gaps`. I checked the order and names against both inventories. All parameters are explicit natural numbers apart from the sequence function on naturals and propositional hypotheses. No extra typeclass, choice of frequency, phase bound, sample data or asymptotic premise is implicit.

1. **gapHalf** asks for the strict inequality on twice the preceding gap at every nonseed. Slot zero is the step from the second to the third term. The seeds, strict increase on positive indices, exclusion of the diagonal, ordering of summands and least admissible successor are all enforced by Greedy. The unused value u(0) is never consulted. Strictness is appropriate because the smaller summand is strictly below the larger and the larger is at most the preceding term.
2. **layer** is a pointwise summation bound for arbitrary u. In a prefix of n slots the right indices are 3 through n+2. The block includes X and excludes 2X. The predecessor need not be inside. The event is strict, excluding equality at t. Both subtractions are natural truncated subtractions. This remains meaningful at n=0, X=0 or t=0 and for repeated or decreasing terms. For such u, slots are counted with multiplicity rather than as distinct values. Distinctness follows in the greedy applications.
3. **budgetOfDirect** fixes the same k,J throughout, with T=2^k. For each j≥J it covers *every* k≤r<j and every prefix, with t=2^r and X=2^j. The bound is uniform. Prefix counting agrees with the full-block reading for increasing natural terms because the counts are nondecreasing in prefix length and stabilize once all endpoints below 2X are included. For j≤k the threshold range is empty and the proposed excess is zero by gapHalf, since every included gap is below X≤T. The factor 3/8 is a deliberately loose excess budget below 1/2, not an assertion of optimality.
4. **lowerOfBudget** allows any natural T,J. T=0 is included as a conditional case with no claim that its hypothesis is realizable. The conclusion is literally Green007.positiveLowerDensity, using A counted on [1,N], with positive q and N₀ and all N≥N₀. A proof must connect greedy indices to that count. No assumption of the conclusion appears in the budget.
5. **lowerOfDirect** has the same L and only Greedy and Direct as premises. Neither the existence of successful k,J for the actual sequence nor a positive density limit D nor the Fourier question F follows from the target list without further work. The registered greedy-existence target is separate. Even with existence of a greedy sequence, satisfaction of the infinite gap hypotheses remains open. Test B, W2 in its full generality and finite test outputs are outside this review.

### Check of the integer reading

For W3 Test A multiply the real inequality by positive 16t. The right side becomes XT/t + √(Xt). Here XT/t is exactly the integer 2^(j−r+k) because r<j, so natural subtraction is safe. The left side is integral too. If the bound holds, take w to be the nonnegative part of the integer difference 16tN−2^(j−r+k). Conversely a natural w with w²≤Xt cannot exceed √(Xt). Thus no rounding loss or sign reversal enters the proposed witness formulation. This is a translation check in prose. There is no separate Lean theorem here about real square roots, full-block cardinalities or their equivalence to the prefix formulation. Present the formal theorem with the prefix and integer definitions.

## Record

Read at 12:00–12:01 CET. Hashes are SHA-256 on the bytes reviewed, relative to GREEN-007. The live brief may gain subsequent entries.

| Input | SHA-256 |
|---|---|
| Research.md | `fe9e3bb2bd27cde5963fdddd22a28035ebb94c4c914cab0bfab064a9dd1cb51c` |
| Challenges/Weighted01/Weighted01.md | `1847fd496efc208581fa2674177e653392cdfdb4f76c37b9c7acbcbe66f2e59d` |
| Lead/Gap02/Proof/Green007.lean | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| Lead/Gap02/Proof/GapDefs.lean | `e527ff1d89b9be44513b2aae7e056d8c94b774c6738291e88f2e6d981e1aa624` |
| Lead/Gap02/Proof/claims.json | `903800d28d551f88b1a103d1407c15bc7e2ccf42a667b4cdab26159e749a8f87` |
| Lead/Gap02/Proof/comparator.json | `8337f1f066459ee1d14ba4445bf2ca8105bba29a095406a91f33209ec2193934` |
| Lead/Gap02/Proof/lean-toolchain | `32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e` |

I copied only the reference and both definition files to a new Run01 directory, set LEAN_PATH to that directory, used the kit's Lean 4.37.0 Windows binaries and checked the bytes against the originals after elaboration. All commands exited successfully. [Run01/check.log](Run01/check.log) records the version and the five expected specification warnings. The definitions passed with warnings as errors. No comparator or kernel verdict is inferred from this step. For a fresh rerun, use the same three source files alone in an empty directory with the matching Lean binary on PATH.

```powershell
$env:LEAN_PATH="$PWD"
rtk proxy lean --version
rtk proxy lean -DwarningAsError=true -o Green007.olean Green007.lean
rtk proxy lean -DwarningAsError=true -o GapDefs.olean GapDefs.lean
rtk proxy lean Challenge.lean
```

Any change to the statements or their interpretation requires renewed review.
