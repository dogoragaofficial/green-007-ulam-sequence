# Independent statement review of two auxiliary phase targets

**17 December 2026, 11:19 CET (Europe/Stockholm)**  
Reviewer and reference author: independent AI statement reviewer, phase assignment.  
**Verdict** I accept the two declarations as a faithful reference for the two entries of the identified claim inventory only. Their mathematical status remains exploratory and unverified.

## Scope and evidence

I read the team standard and template guidance, the project brief in `../Research.md`, the proposal in `Protocol.md`, and the two entries in `Proof/claims.json`. The latter determines the precise auxiliary targets. The brief and proposal serve as scope checks. I checked the names in `Proof/comparator.json` and the local toolchain and Lake metadata. The manifest lists no external packages. I authored `Proof/Challenge.lean` without inspecting any solution. Its original content was the single placeholder `/- Reserved for independent specification. No declaration submitted. -/`.

| File | SHA-256 at elaboration |
|---|---|
| `Proof/claims.json` | `08f1e4b27d09ca654c6dfc1a13512a051df51831444f055d05c389b87d83c49c` |
| `Proof/Challenge.lean` | `992bd9c03e2718b14b4986921c2c719cfef5897eec41b9c6d6120a0d6a43efa5` |

The exact types are recorded in the hashed reference at lines 6–16 and 19–27. The module imports only `Init`. Its two `sorry` bodies identify isolated comparator targets. No proof may import this module. Any change to these files calls for a fresh comparison.

## Translation audit

- **Common conventions** All numerical binders are explicit naturals. The operations use the standard natural number instances, with multiplication before reduction modulo the positive denominator. There are no custom definitions, implicit numerical variables, coprimality restrictions or assumptions on the numerator. The three bounds are `0 < d`, `d < 4 * h` and `3 * h ≤ d`, in that order. The lower endpoint for the denominator is closed and the upper one is open. The guard `3 * h ≤ d` permits additive comparisons against `d` for both subtracted thresholds without the ambiguity of truncated natural subtraction.
- **Green007.phaseSplit** The binders are `a b p d h`. The three separate closed windows apply to `a`, `b` and the positive-sign sum expression `a + b`, in that order. The disjunction preserves both ordered lists of four conjuncts. Each list bounds both addends and the sum residue, then compares the unreduced sum of the two residues with the sum residue or that residue plus exactly one denominator. Neither branch, an ordering of the addends, nor a representation hypothesis is assumed. The inventory uses the residue of the sum, while the motivating protocol also discusses a negated phase. No equivalence to the protocol's real-phase formulation is certified here.
- **Green007.interiorPairs** First comes an arbitrary predicate `U : Nat → Prop`, followed by `K N p d h`. The window hypothesis takes each `t` with `K < t`, `t ≤ N` and `U t` in order. The binder `x` has the upper bound `x ≤ N` and two strict interior conditions. There is no `U x` hypothesis. For each pair `a b`, the left side lists positivity, strict order, both memberships and the exact sum. The entire left side is repeated on the right, followed by `∧ a ≤ K`. Equality at the cutoff is retained. The bound on the smaller addend is absent from the hypotheses.
- **Vacuity and boundaries** The scale constraints allow the boundary family `d = 3 * h` for positive `h`. No mutually contradictory hypotheses were apparent in this syntax audit. A window with no eligible members, an empty discrete interior for some parameters, or a missing representation can make individual implications vacuous. The inventory permits those cases. Neither declaration asserts existence of parameters, triples, pairs or a limiting frequency. I ran no numerical tests and established no separate existence claim.

## Reproduction of the reference check

From `Lead/Proof` on Windows, the version and elaboration commands both exited with code 0.

```powershell
rtk proxy ..\..\..\lean-4.37.0-windows\bin\lean.exe --version
rtk proxy ..\..\..\lean-4.37.0-windows\bin\lean.exe Challenge.lean
rtk proxy python -c "import hashlib, pathlib, datetime; print(datetime.datetime.now().astimezone()); [print(f,hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()) for f in ['claims.json','Challenge.lean']]"
```

The first attempt to use PowerShell's `Get-FileHash` was unavailable in the invoked session. Python's standard library supplied the two hashes above at 11:19:11 CET. Lean reported the following.

```text
Lean (version 4.37.0, x86_64-w64-windows-gnu, commit 8ace68f13a4e75a6379035dc8cb6366221ca8c1d, Release)
Challenge.lean:6:8: warning: declaration uses `sorry`
Challenge.lean:19:8: warning: declaration uses `sorry`
```

**Review limits** No proof, proof dependencies, comparator run, independent proof reproduction, source literature, computation, manuscript or final package has been reviewed here. The two targets concern conditional residue constraints. This review does not certify any claim about Ulam's sequence, density, Fourier behavior, or GREEN-007 overall. No human review is recorded.
