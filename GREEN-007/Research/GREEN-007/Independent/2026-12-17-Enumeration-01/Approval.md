# GREEN-007 | Enumeration reference approval

**Approved for comparator target use only, 17 December 2026, 11:40 CET.** I am the independent AI reviewer. I approve the three statements in `Correspondence01/Enumeration/Reference/Challenge.lean` at the hash below against the stated definitions and the three corresponding inventory entries. No statement objection remains in this group. No proof, result, human review or approval of another group is implied. All three claims remain unproved in this review.

## Exact scope and SHA-256

| Project input | Digest |
|---|---|
| [Enumeration/Reference/Challenge.lean](Inputs/Challenge.lean) | `16e1925fdf8007d757b4408ab45e1cd29118fa6d8704b65ffd6b4ed12f1e03cc` |
| [Correspondence01/Enumeration/claims.json](Inputs/claims.json) | `ee54f60201975fc7683b0685ddec57373b2e00bfef8eff8ba74ae3699bbd96df` |
| [Correspondence01/Inventory.json](Inputs/Inventory.json), E2, C2 and E1 rows only | `10e52808267754ccb71e3eaad3d349508a0c6bf199f19b80a2399ceefa582fe8` |
| [Construction01/Green007.lean](Inputs/Green007.lean) | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| Research.md, lines 7–11 and 63 | `ec86a5445b2942095673688856401c5a4b44f7beddf09404aa3db5976a72ae0b` |
| Independent/IndependentRule.lean | `57bfb8f170ec8442ba0dc9cadc72f4f480ffa7edacaa3764adb3b32703144d6f` |
| Shared STANDARD.md | `73c424084ebafbf9ef332438b72b1b33ea690e1cdb07a7022ba2849ce1c057b7` |

The defining module is byte-identical to the independent specification review snapshot of 17 December. I reused the prior reading of [Ben Green, *100 Open Problems*, p. 5, Problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5), recorded in Independent/01-Independent-reading.md. The brief explicitly requires strict advancement. With the shift from independent position k to project index k+1, the seeds, distinct pairs, eligible next term and exclusion of every smaller eligible successor agree with that reading. The unconstrained function entry u 0 is excluded from all positive-index conditions. The membership table separately initializes value zero to false.

## Exact statements checked

All names below have prefix `Green007.Proofs.`. Each theorem has exactly the corresponding `Green007.Obligations.` proposition of the same name. The flat map and the three selected inventory descriptions agree exactly.

| ID and name | Expanded requirement and boundary |
|---|---|
| E2 · `unbounded` | For **every** natural B there is a natural x **strictly greater** than B with `ulam x = true`. The table predicate is fixed. No assumed infinitude, sequence witness or cutoff. |
| C2 · `valuesToGreedy` | For every total u from naturals to naturals, require strict increase on positive indices and exact equality of its positive-index range with the true table entries. The range test is an iff for every x. The conclusion requires the seeds 1 and 2, strict increase, and for all n ≥ 2 exactly one pair 1 ≤ i < j ≤ n for u(n+1), with no such unique sum in the open gap. Both indices must be unique. This is the conditional direction only. |
| E1 · `greedyExists` | Unconditionally produce some total u satisfying the full one-based greedy predicate. There is no assumption of an existing enumeration and no assertion of uniqueness, equality at index zero or the reverse correspondence. |

## Nonvacuity and circularity

C2 does not provide an increasing enumeration. If E1 is obtained using C2, a checked dependency must independently supply one u satisfying **both** hypotheses for this table. Merely citing E2 does not supply that witness. If E2 is used upstream of E1, do not justify E2 in turn by E1 and the reverse correspondence. Check the transitive dependency graph for cycles and hidden assumptions when proofs are submitted. No dependency graph of an author's proof was inspected here.

## Check record

- **11:39 CET.** Matched the brief and frozen definition bytes, checked the three scopes and isolated reference convention. No solution or author proof sources were opened.
- **11:40 CET.** Wrote the reference with only `import Green007`. Staged copies of the four named inputs. Ran [check_reference.py](check_reference.py) inside the review workflow with an empty temporary build directory, read-only Lean sources and no network. The compiler saw only Green007, Challenge, the pinned toolchain and the [inspection commands](Run01/inspect.txt).
- **Outcome.** Lean 4.37.0 exited 0. [The transcript](Run01/stdout.txt) shows precisely three intentional `sorry` warnings and `sorryAx` on each unproved reference declaration. The three underlying obligation definitions reported no axiom dependencies. This is a specification check only. There was no proof or comparator run. [Command record](Run01/record.json) includes the exact compiler digest, UTC times, inputs and commands. No repairs were needed.

To repeat in Ubuntu with the pinned kit, run from this review directory using a new output folder.

```sh
python3 -IB check_reference.py Repeat01
```

Keep Challenge isolated from every solution and proof dependency. Never count its placeholders as evidence. Verify the exact staged reference, definitions and map before proof comparison. Reopen this decision if the relevant statements, scope or definitions change.

**Signed, Peer Reviewer (AI), 17 December 2026.**
