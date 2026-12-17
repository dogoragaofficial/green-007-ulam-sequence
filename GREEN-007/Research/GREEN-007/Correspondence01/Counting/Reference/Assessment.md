# GREEN-007 | Correspondence01 | Counting | Independent target assessment

**Verdict.** Approved as an isolated comparator specification for C1, C3, C4 and C5 at the hashes below. Mathematical status remains **exploratory / unverified**. This assessment covers only the translation. No proof, other review or external literature was consulted. The assignment supplied candidate types, which I checked against the project brief and definitions.

## Scope and method

On 17 December 2026 at 11:43 CET, I read the project brief and the section on scope in `Research.md`, the four entries in the counting inventory, the definition module and the statement-review requirements in `../STANDARD.md` and `../PaperTemplate/README.md`. I traced each target through its definitions and compared the binders, endpoints and predicate directions. I wrote `Reference/Challenge.lean` inside the counting directory and inspected it separately. The module imports only `Green007`. The four `by sorry` bodies identify comparator targets only. Exclude this module from every proof dependency.

The common domain is a total function `u : Nat → Nat`. The hypothesis `Greedy u` uses seeds at indices 1 and 2, strict increase on positive indices and the step rule for every natural n ≥ 2. `IndexPair` imposes 1 ≤ i < j ≤ n. `UniqueIndexSum` requires one such pair and excludes any other. The open interval in the minimality condition excludes skipping an eligible candidate. The rule does not assume enumeration, a count correspondence or a density hypothesis. I found no conflicting premises in this reading. Existence of a total greedy sequence requires a separate proof before these implications can be applied unconditionally.

## Target check

| ID | Exact declaration | Check |
|---|---|---|
| C1 | `Green007.Proofs.greedyToValues` | `Obligations.greedyToValues` quantifies over every greedy u. `Enumerates` tests every natural x and both directions of membership, with a positive witness index. |
| C3 | `Green007.Proofs.countCorrespondence` | `Obligations.countCorrespondence` binds u, its greedy hypothesis, N, i and the positive-index hypothesis in that order. The equivalence compares i ≤ A N with u i ≤ N. There is no upper restriction on i and no positive-cutoff premise. |
| C4 | `Green007.Proofs.indexCard` | For each such u and N the list contains exactly the positive indices meeting the inclusive value bound. The list is duplicate-free, of length A N. There is no assumed bound i ≤ A N in its membership test. |
| C5 | `Green007.Proofs.valueCard` | The analogous list ranges over positive values x ≤ N with a positive witness i satisfying u i = x. The witness is scoped inside the membership predicate. Its list counts each value once and has length A N. |

Both list types use `List Nat` with ordinary membership and `List.Nodup`. For each claim a single existential list precedes the universal membership test. Neither claim prescribes an ordering, a common list across cutoffs or a witness-selection algorithm. The source of A is `countUpTo ulam`, filtering the offsets in `List.range N` by the Boolean predicate applied at offset + 1. This keeps the value count separate from the index count in the brief, so the intended correspondence must be proved.

## Boundary checks and limits

- **Index zero.** No restriction on u 0 is introduced. C1 and C5 exclude it as a witness, C3 excludes it as a query and C4 excludes it from the list. C1 still tests x = 0, consistent with the false entry at zero in the base table.
- **Cutoff zero.** The offset range is empty. C3 still covers each positive i. Both list claims require length zero and still impose their full membership tests. No division at zero occurs.
- **Seeds and equality.** The bounds include 1 and 2 at their respective cutoffs and include the threshold when u i = N. C3 includes i = A N when positive. A cutoff in a gap has no premise requiring it to be attained.
- **Representation convention.** The table starts at zero with a false entry and pushes the next bit using the two seeds or exactly one representation. The smaller-summand test in `repCount` requires 0 < a < x − a and tests both bits on the earlier table. This matches the intended exclusions of diagonal and swapped pairs at the level of definitions. A proof connecting the two recursions is still necessary.
- **Scope.** No existence, converse direction from enumeration to the greedy rule, uniqueness of total functions, asymptotics or Fourier conclusion is included. This review did not run Lean, compare proof terms, audit proof axioms or perform independent proof reproduction. No human peer review is implied.

## Evidence

Paths are relative to the project root. Digests are SHA-256 of exact file bytes at 11:43 CET.

| Artifact | SHA-256 |
|---|---|
| `Correspondence01/Counting/Reference/Challenge.lean` | `28b9dc9b543e12bd88aa2a5ec0252336b778cc4309c35a39d4e2b762d7d5506e` |
| `Correspondence01/Counting/claims.json` | `b08fefdbd9d69ff76043b67a051b588e58e451396a79aee30537455eda0f78e5` |
| `Construction01/Green007.lean` | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| `Research.md` | `ec86a5445b2942095673688856401c5a4b44f7beddf09404aa3db5976a72ae0b` |
| `../STANDARD.md` | `73c424084ebafbf9ef332438b72b1b33ea690e1cdb07a7022ba2849ce1c057b7` |

The first PowerShell hash attempt lacked `Get-FileHash`. I used Python's SHA-256 implementation instead. From the project root, reproduce the inventory with

```powershell
rtk proxy python -c "import hashlib, pathlib; print(*[(p.as_posix(), hashlib.sha256(p.read_bytes()).hexdigest()) for p in map(pathlib.Path,['Correspondence01/Counting/Reference/Challenge.lean','Correspondence01/Counting/claims.json','Construction01/Green007.lean','Research.md','../STANDARD.md'])], sep='\n')"
```

Reassess changes to the target, definitions or intended scope before accepting proofs. The running project record may acquire later entries.

Signed electronically by **count_ref**, independent AI statement reviewer, 17 December 2026, 11:44 CET (Europe/Stockholm).
