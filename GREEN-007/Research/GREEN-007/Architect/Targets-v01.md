# Potential Lean inventory for Growth-v02

17 December 2026. **Exploratory and unverified.** Proposals for the Lead and independent statement reviewer. These are specifications in mathematical notation with suggested Lean names, not Lean source, accepted claims, or proof dependencies imported from papers. Use the prefix **Green007.Architect.** on every declaration below.

## Definitions and target boundaries

Use the project's independently checked recursion and prove the derived facts about its set U. If the project represents U by a function on naturals, specify the shift to one-based indexing in the bridge. All term, index and cutoff variables are natural numbers unless specified. In particular 0 is not a term. Let V(t) be the filter of {1,...,t} by U, count(t)=|V(t)|. For positive z in U define gap(1)=0 and gap(z)=z−max V(z−1) for z>1. A pair(a,b,z) means U a ∧ U b ∧ a<b ∧ a+b=z. Alt(x,y,a,b) means pair(a,b,x+y) ∧ (a,b)≠(y,x) for x>y. No swapped copies. No diagonal. Use ℤ for signed differences in covers, or use exact rationals for scales and prove coercion lemmas. Every use of ℕ subtraction below is guarded by order or positivity.

In §§2 and 5 of [the note](Growth-v02.md), define H_i,B_i,I_i,R_i literally there. Define a witness to B as an index set J ⊆ {0,...,m−1} with |J|=q and a function T from indices to finite sets of natural numbers. For i in J require T_i⊆R_i, 8|T_i|≥r, and for all z in T_i a unique parent pair with both parents in I_i. For all j,i in J with j<i, x in T_i, y in T_j impose §2 B.1–3, including existence **and universal quantification over all alternatives**. Include injectivity of (x,y)↦x+y on the union of T_i × T_j over those indices as a separate consequence. Define E(X) as the exact cardinality of the set in §6, with x,y≤X and representations in all of U. In the proposed combinatorial target only, all summands through 2X suffice by positivity. Prove that restriction before using a bounded counter.

## Candidate statements, each under the indicated prefix

| Name | Proposed statement and note section | Immediate dependencies |
|---|---|---|
| greedyRules | §3.1. Split into strictly increasing, positive, unbounded, consecutive ratio ≤2, 1 and 2 have no distinct pair, and for each z>2 the equivalence U z ↔ ∃! p : ℕ×ℕ, pair(p.1,p.2,z). | Project recursion, max pair and positivity. Use separate declarations for each fact. |
| gapParents | §3.3. If z>2 belongs to U and gap z>H then each parent is >H. | greedyRules, predecessor order. |
| startsApprox | §3.3. For 1≤H and 2≤B, every v in V(B) has f≤v with f=1 or f in R(H,B), v−f≤count(B)H. Here R(H,B)={u∈V(B): u>2, gap u>H}. | greedyRules, induction on sorted prefix. |
| coverMerge | §3.2. For D nonempty finite, 0<s<T, a minimum greedy s-cover, and any simple graph satisfying the indicated edge-span bound, number of incident vertices ≤3(P(s)−P(T)). | Greedy optimality, ordered components, consecutive pairing. |
| coverTelescope | §3.2. Sum of P(2^j)−P(2^(j+b)) over any finite set of signed indices is ≤b(card(D)−1), for b≥1. Equality if it contains all nonzero terms. | Monotonicity, endpoints, telescoping along each residue class. |
| oldSumCover | §3.3 second case. For δ=2^(−k), k≥1, the subfamily below δx with both summands below x has cardinal ≤9(k+5)δ^(−1/2)card(F_x), with W,S,F_x exactly as defined there and k≤ceil(log₂ n). | startsApprox, coverMerge, coverTelescope, spacing and pair packing. |
| gapLayer | §3.3. For the same S, card(S)≤10(k+5)δ^(−3/4)√R. | oldSumCover, greedyRules, both cases for x+y, double counting. |
| intervalStarts | Equation (1) for 1≤H<B≤X and n=count(2X). Use ℝ with logarithms to base 2. | gapLayer, dyadic decomposition, geometric sums. |
| bandStarts | §3.4. Under the finite parameters of §2 and n≤L³, every i<m has card(R_i)≥r. | intervalStarts, integer exponent bounds. |
| degreeExact | §4. For X≥1, sum d(z) over V(2X) equals 2(count(2X)−2). | greedyRules, bijection with ordered parent pairs. |
| distanceBudget | §4. For X≥1, sum f(z) over V(2X) ≤12(count(2X)−1), with j≥0 and c<gap z strictly. | coverMerge, coverTelescope, gap spacing. |
| partitionBudget | §5. For K as in §2, sum over k in K of m N_m ≤1792 q count(2X), using N_m defined there. | degreeExact, distanceBudget, geometric sum. |
| selectBands | §5. Given m≥16q, q≥2, r divisible by 8, m disjoint bands with r choices each and >mr/2 low, each low point marking <m/(64q) other bands, obtain q bands retaining ≥r/8 low points apiece marking none of the other chosen bands. | Double count 2q-subsets and rejections, no probabilistic assumption. |
| forceInternal | §5. Given x∈R_i, y∈R_j, j<i and §2 B.1, conclude B.2 and B.3. | greedyRules, gapParents, positive differences. |
| sumsInjective | §5. For any admissible T_i⊆R_i, the map (x,y)↦x+y on their ordered cross products is injective. | Gap definition, endpoint inequalities. |
| sparseAlternative | §2. For all ℓ≥32, q≥2 and admissible nonempty finite K, either $2^{38}q\,count(2X) ≥ \mathrm{card}(K)L²$ or there exists k∈K with the stated witness B. | bandStarts, partitionBudget, selectBands, forceInternal, sumsInjective. |
| exceptionalCount | §§2,6. For a witness B at k, $64 E(X) ≥ \binom q2 r²$. | sumsInjective, forceInternal, products and disjointness. |
| sparseSubsequence | §6. For each C>0 and q≥2, there exist c,c'>0 and ℓ₀ such that for every ℓ≥ℓ₀ with count(2X)≤C L², B holds with sizes ≥cL² and E(X)≥c'L⁴. | sparseAlternative, exceptionalCount, initial segment K. |
| littleOImplication | §6. If E(2^L)/L⁴ tends to zero as ℓ tends to infinity, then count(N)/(log₂ N)² tends to infinity for N→∞. | sparseSubsequence, monotonicity and interpolation. |
| powerSavingImplication | §6. For each 0<η≤1, if E(2^L)=O(L^(4−η)) as ℓ→∞, there exists c>0 so for all sufficiently large N, count(N)≥c(log₂ N)² log₂(log₂ N). | sparseAlternative, exceptionalCount, K in §6 and interpolation. |
| growthInversion | §6. The preceding counting conclusion implies $u_n\le 2^{C\sqrt{n/\log_2 n}}$ for some C>0 and all sufficiently large n. | Strict indexing, elementary logarithms. |
| twoBitStarts | §6. For v≥0,w≥1 at most w members of the two-bit model in (2^v,2^(v+w)] have preceding gap >2^v and exactly one distinct restricted representation in that model. | Binary expansion, two displayed pairs, count powers. |

All rows require individual elaboration, definition matching, dependency and axiom audit, the prescribed checker suite, reproduction, and review. Split rows with several logical assertions in the lead's approved register before proving. The conditional estimates on E have **no proposed unconditional proof** here. Bibliographic assertions concerning published bounds are background, not imported proof steps.
