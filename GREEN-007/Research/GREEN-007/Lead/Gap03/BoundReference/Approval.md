# GREEN-007 · Gap03 · F10–F13 · independent statement decision

Decision on 2026-12-17 at 12:42 CET (Europe/Stockholm). Independent AI statement reviewer. Approved for comparator input only. This records neither proof acceptance nor a manuscript or human review. Review was of the registered targets, definitions and earlier scope. I did not inspect the Bounds solution.

## Scope and translation

The four declarations in namespace `Green007.Gaps.Forcing` in this directory's `Challenge.lean` match the same four fully qualified names, in order, in both Bounds inventories. The imported definitions are byte-identical to the earlier Gap03 reference inputs. All cutoffs and witnesses are natural numbers, including a possible cutoff of zero.

* F10 carries the very same predicate P from a larger cutoff j to a smaller i, allowing a new choice of auxiliary sets. A short translate at j with offset above i need not be short at i. A proof must address that case, for example by showing freeness at i with the earlier translation lemma.
* F11 and F12 put the universal quantifier over P **inside** the left side of the equivalence. Below 57 or 77 the asserted guarantee fails for at least one covered P at each such cutoff. Nothing says it fails for every P. At and above each respective cutoff it holds for every covered P. Two and Four ask for strictly increasing positive witnesses through and including h. They require P on those witnesses. Membership in U does not follow from an arbitrary P. In the gap application the predicate Good separately enforces this.
* F13 asserts coverage of exactly the displayed predicate on each cutoff through 128 inclusive. Values above a cutoff are irrelevant to its coverage requirement. It does not assert four witnesses below 36. It does not exhibit a gap with only these good rows or register a further theorem ruling out five.
* Covered asks for a cover of every positive U member through h using P, R or B. Overlaps are allowed. B must be free of pairs of such members whose positive difference is in U. R may be free or satisfy the stated translation by a positive U member at most h. The translate implication applies to every v satisfying R, with no bound on v. There is no nonexistence issue for the class itself, since taking P everywhere true and the other predicates empty meets the definition at any h. This is a semantic check, not an additional registered theorem.

The sharpness in F11–F12 concerns an abstract cover condition. These statements do not compare the best possible thresholds among actual consecutive Ulam values, imply the existence of long gaps or imply a density or frequency result.

## Clean reference check

Isolated run `Run01/check.log`, 12:40:57–12:41:01 CET. Lean 4.37.0, Windows x86_64, commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. I copied only the reference and the three source modules below into a fresh Run01, set LEAN_PATH to that directory, used the local kit's Windows binary, and checked copied hashes after elaboration. The log records the exact commands. Green007, GapDefs and ForceDefs compiled with warnings as errors. Each comparator-only declaration generated one intentional admission warning. The separate Names.lean printed all four signatures with warnings as errors. No other warning or error appeared. Neither the reference nor its compiled artifacts may be imported by proofs.

## SHA-256 at approval

| File relative to this directory | Digest |
| --- | --- |
| Challenge.lean | `5bfb91b70c9d9e9c4742b22d4af92d2a521be870bd70bc55954847d481be5873` |
| ../Bounds/Green007.lean | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| ../Bounds/GapDefs.lean | `e527ff1d89b9be44513b2aae7e056d8c94b774c6738291e88f2e6d981e1aa624` |
| ../Bounds/ForceDefs.lean | `b8feae8e49fb9f552071b498d3e2d7fd1856f193c3f4da9555cba5989b451c2d` |
| ../Bounds/claims.json | `2e80b67d080251dfb3c38a5cc3a8ea4ff42b69e39da4f8bdacbc80975e248616` |
| ../Bounds/comparator.json | `81fef392609246476dfcb90d5b6afbe2d4c7e5f522b94cb4d61ec60b00da0a1a` |
| ../Bounds/lean-toolchain | `32041a819f6cae66777e74d0192fe085aca70cf6933c88130ce8a5a15166341e` |
| ../Brief.md | `5a3f200a7dc4c860a0429392d56244b5330043185630573f26d16121c9ba3459` |
| ../Reference/Approval.md | `9f7b2b8fc1a9e4c3608eb3bb18d142950a4b5d2dded3424824b1a1a82165bbbc` |
| Run01/Names.lean | `c443b24afc46c27bf35c99e3e56ec78ab06368cf3e37b9741e2929a28c44bfac` |
| Run01/check.log | `ab15a2e751d687330e38543331470fcfad3ac09224c67d026dba867c08951d54` |
