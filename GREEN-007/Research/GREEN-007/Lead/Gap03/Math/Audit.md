# Independent reading of the architect’s two-end argument

17 December 2026, 12:30–12:41 CET. AI reviewer force_math. **Exploratory and unverified.** This reviews the mathematical proposal in [GapForcing.md](../../../Architect/GapForcing01/GapForcing.md) §§1–5, input SHA-256 9c29bb5320e9e16610039deae9b89baa318aeaabfac8db02e7b786ad0d1bd531. The conventions checked are those in [Study 02](../../Gap02/Proof/GapDefs.lean) and [the new definitions](../Proof/ForceDefs.lean). Numeric files from the large experiment are outside this review. No external sources were used. I later wrote the F7 candidate proof, so this is not independent review of F7.

## Audit

I found no mathematical counterexample to §§1–5.

1. For a qualified gap, the larger parent is at most p, so the smaller parent is at least g. Thus p exceeds g and the tested v is strictly below p. Because t is positive, p is a nonseed. Any other distinct representation of p+v avoids p and uses summands strictly between v and p. The open gaps for different slots are disjoint, even if they share an endpoint in their closures. A fixed summand across distinct unordered alternatives has distinct partners, each different from it.
2. Summand exceptions at either endpoint consist of its parents and possibly its half, which must be tested separately. Both upward translates survive only when the two original summands are the smaller parent and midpoint of z, because the two parents sum to z and the larger parent plus the midpoint exceeds z. The claimed exceptional probe is obtained by subtracting p from that sum. Each alternative in a row is disjoint from all other alternatives there, so at most three have either upward shift surviving.
3. For an oriented alternative (u,w), the output coordinates p−u and z−w have sum z−v in the open gap. Equality of ordered outputs determines the slot, v, and both inputs, even when the outputs coincide. Both coordinates are strictly positive. A fixed row can lose at most six orientations by the forbidden choices of u and w. Overlaps must be subtracted only once for an exact count. The first coordinate plus v equals w, while subtracting g−v from the second yields u. This verifies the stated product bound. No doubling factor can be inferred by treating outputs as unordered.
4. An edge losing both orientations must have both summands special at one end or a summand special at both. When two special summands are shared, forbidding the shared summands leaves at most one special summand at either end. With a single shared value, a simultaneous loss at both endpoints avoiding it would force the shared value to be the smaller parent of p and hence also the smaller parent of z. The latter must occur in every right exception, contradiction. This proves the claimed one-row residual allowance. In the absence of shared summands, each end has at most one exceptional row. If a pair uses shared e, its other entry is p−e+v. For a translate by r>h, adjacent probes v<w≤h cannot both survive. In that case r+w has the two different legal pairs (r,w) and (r+v,w−v), since r+v>r>w>w−v>0. This verifies the covering argument. The finite prefix checks in the proposal agreed with the independent arithmetic in search.py.
5. The positive-count packing statement follows from successive counted right endpoints being at least t+1 apart. The product estimate alone is too large to yield the proposed count target. The argument does not give a single-coordinate multiplicity bound. This is a limitation of that estimate, not a proof that a stronger theorem is impossible.

## Sharpening candidates

For two shared summands e<f, since e≤p/2 and every special summand at z is at least g, the translate by p−e has p−e≥e≥g. Thus at least one translate is large for every probe cutoff h<g. In particular the previous six-vertex and two-extra-pair argument applies already when g>57. If there are fewer shared summands, a singleton row exception can be treated as a free set. The earlier threshold 114 is unnecessary.

At g>77 one can always find four good probes through 77. See [F7 development](../FourWork/Record.md) for the disjoint four-clique, two odd cycles and exact short-translate packings. Conversely at 56 a translation by 2 and a free set can leave only the probe 47. At 76 they can leave only 47,53,72. Two free sets at 128 can leave only 1,2,6,36. Explicit partitions are in search.log. These are exploratory abstract countermodels to stronger conclusions from Covered alone. No such partition is asserted to arise from an actual gap.

The one-shared-summand count can potentially be raised from 13 to 14. For r>114 the clique (2,3,4,6) forces three uncovered vertices, and the 12 disjoint edges listed as E2 in search.py force another 12. For r≤114 at most nine of 29 probes are covered by the translate by direct enumeration. Both cases leave at least 14 after deducting a possible single exceptional row. This proposed sharpening and its aggregate use are outside the F7 target.

## Work and replay

12:30–12:33. Read §§1–5, checked special endpoint cases, enumerated triangles, odd cycles, independent sets and disjoint edge matchings of the finite difference graph. The original two disjoint triangles alone do not exploit the four-clique and longer odd cycles. 12:33–12:35. Searched for ordered disjoint edges avoiding each small translation, allowing the exceptional nested group required by the translate 2. 12:38–12:40. Examined deletion of four vertices yielding a bipartite graph at cutoff 128 and two shorter examples. Retained the resulting candidate certificates, rather than relying on any optimization output.

Recheck the chosen witnesses in this folder with CPython 3.13.14 using the following command and compare to [search.log](search.log). The script builds all members up to 256 by exact pair counts, independent of the supplied table. No randomness or packages. This script does not check the infinite claims and is not an input to Lean.

~~~powershell
rtk proxy python -B -X utf8 search.py
~~~

Source SHA-256 f30ecf4644064f17a06a2634854fa82143173c936e0a5dd6ab8c49b5aa208856. Log SHA-256 45a750d3a473f635ed33b8ba05a747c6263d45f13632912c9ae8c6c26c6edf9d. Exit status zero.
