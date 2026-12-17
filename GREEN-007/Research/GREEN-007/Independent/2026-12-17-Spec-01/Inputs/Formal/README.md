# GREEN-007 | U(1,2) and the two density questions

**Interim specification 0.1, 17 December 2026. Exploratory and unverified.** Prepared by the Formal Methods Specialist (AI). Lean type-checked the definitions. No claim has been proved or accepted. There is no independent sign-off, human review or final research paper in this package.

Start with [the proposed module](Spec/Green007.lean) and [the exact target map](TargetMap.json). The module SHA-256 is `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464`. This is the author's draft hash, **not an approved reference hash**. See [sources](Sources.md) and [dated record](Worklog.md).

## Definitions for the paper

The following explains the intended reading of definitions. All proposed identifications and implications still require review and proof.

**Construction (lines 11–33, 90–95).** The table starts with a false entry at 0. Each step appends one bit for the new positive value x. It accepts seeds 1 and 2, otherwise testing whether exactly one a from 0 through x−1 satisfies 0 < a < x−a and both a and x−a have true entries in the preceding table. The smaller summand is tested first to exclude equal summands and avoid counting both orders. Out-of-range lookup defaults to false. V1–V4 are the obligations concerning the array size, persistence, the representation test and the rule using final membership. The implementation prioritizes a transparent recursion. Counting re-evaluates the table separately at each argument, so this is not intended for large experiments.

**Correspondence and nonvacuity (lines 37–54, 99–124).** The separate predicate `Greedy u` uses natural indices starting at 1, with no restriction on u(0). It requires the seeds, strict increase on positive indices, a unique index pair 1 ≤ i < j ≤ n representing u(n+1) for every n ≥ 2, and no uniquely represented value strictly between u(n) and u(n+1). The strict advancement is an explicit interpretive choice from [Brief]. Both [UM7] and [Green7] leave that condition implicit in their first formulation. It needs independent confirmation.

`Enumerates u` asks for equality of the positive-index range with the computed membership set. E1 and E2 separately ask for a greedy sequence and for arbitrarily large true entries. C1 and C2 ask for the two directions of correspondence, with increase required in C2. C3 asks that for each greedy u and positive i, i ≤ A(N) exactly when u(i) ≤ N. An implication about all greedy sequences alone would leave their existence open. Neither density question assumes a greedy witness or uses a conditional over such witnesses.

**Questions (lines 59–86).** The common count `Green007.A` uses the inclusive interval [1,N], empty when N = 0. Every asymptotic threshold is strictly positive.

| Key | Proposition in Lean | Intended question |
|---|---|---|
| L | `Green007.positiveLowerDensity` | Are there positive integers q and N₀ such that N ≤ q·A(N) for every N ≥ N₀? |
| D | `Green007.positiveNaturalDensity` | Is there one strictly positive real d to which A(N)/N converges? |

D uses the Dedekind convention [Cut] with Lean's exact rationals [Lean]. Its existential witness is a predicate on rationals, intended as the set of rational numbers strictly below the limit. `RealCut` requires a nonempty proper lower set without a greatest member. Positivity is membership of 0. For every rational a in the cut and every rational b admitting an r outside the cut with r < b, all ratios must eventually be strictly between a and b. The witness r enforces a **strict** upper endpoint even for a rational limit. The limit itself is not restricted to rationals. A direct equivalence to an alternative formalization using real numbers and epsilon limits has not been proved. If that wording is required for the reference, review and add the bridge before transferring any result.

**Density gap (lines 126–142).** G1 asks for D ⇒ L for general membership functions. G2 asks for some set with L and no limit at all. It makes no prediction about U(1,2). G3 asks for the equivalence of D with L plus a Cauchy condition, which tests closeness of pairs of late ratios. Its inequality is quantified over all ordered pairs M,N above a common positive threshold depending only on the positive accuracy parameter k. No convergence assumption has been added to L. No Fourier question is formalized here.

## Proposed claim inventory

[TargetMap.json](TargetMap.json) identifies exactly two questions and twelve unproved obligations by section, source line, Lean proposition, plain-language statement and suggested future theorem name and type. Each question lists mutually exclusive positive and negative targets. A negative D answer would require proving the negation of the full existential statement. No answer is selected. `Green007.Obligations.RatioCauchy` is a helper with a counting-function argument. The remaining helpers are defined in the module and printed in [audit.out](Runs/spec-lt68c3kf/audit.out).

No declaration of type `Prop` supplies evidence of its truth. Future proofs should use the distinct proposed theorem names so the two question names remain available as propositions. The map is a proposal, separate from the runner's flat `claims.json`. The Lead and Reviewer must select claims, freeze their reference, check the exact definitions and hypotheses and record the approved target hash before proof acceptance.

## Verification and reproduction

Lean 4.37.0, commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`, `Init` only. No external Lake packages. Run from PowerShell with the team's Ubuntu kit in the default location, or run `python3 reproduce.py` from this folder in Linux as a regular user with that kit. Use a fresh copy. The script creates its own run and leaves Spec unbuilt.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Formal --exec python3 reproduce.py
```

[reproduce.py](reproduce.py) checks [the five file hashes](source-sha256.json), snapshots sources, builds in a fresh directory, captures both streams and checks that every explicit definition occurs in the axiom audit. It then asks the default Lean kernel to replay the module together with its imports in a fresh environment. The recorded commands in the staged directory were

```sh
lean --version
lake --version
lake build Green007
lake env lean -DwarningAsError=true Audit.lean
lake env leanchecker -v --fresh Green007
```

The [recorded run](Runs/spec-lt68c3kf/summary.json) finished with zero exits and no warnings. [Commands](Runs/spec-lt68c3kf/commands.json) specify times in UTC and log names. [Environment](Runs/spec-lt68c3kf/environment.json) includes binary and runner hashes. [Per-definition dependencies](Runs/spec-lt68c3kf/axioms.json) report none for the recursive construction or L. D uses only `propext`, `Classical.choice` and `Quot.sound`. The audit covers all 34 explicit definitions. The [kernel replay](Runs/spec-lt68c3kf/replay.out) was part of the author's run.

Run `python3 check_map.py` from this directory for the recorded source, map and log consistency checks. [Drafts/first](Drafts/first) retains the preflight failure, superseded audit comment and original input hashes. See Worklog.md for disposition.

**Limits.** No proof inventory was submitted to [Runner]. No reference comparison, six-checker proof audit, independent reproduction, numerical certificate, accepted contribution or manuscript review has occurred here. These remain required under [Std] for any research result. Re-running this draft check alone cannot grant that status.
