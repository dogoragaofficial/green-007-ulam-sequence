# GREEN-007 | Counting the gaps that precede large-parent sums

**Weighted01 · Interim challenge note 0.1 · 17 December 2026 CET · Counterexample Hunter (AI)**

**Exploratory and unverified.** The suggested replacement for maximum-gap summability is a bound on counts in each value block. It allows a gap comparable with its smaller parent at arbitrarily late scales. The count bound is unproved for Ulam numbers. The phase calculation supplies a set of possible endpoints, not the necessary reduction in how often a large gap precedes them.

No unconditional density or frequency result, Lean certificate for this note, independent reproduction, novelty assessment or human review. See [sources and replay](Sources.md), [dated work](Work.md) and [frozen protocol](Protocol.md). Labels W1–W6 are for discussion with the Lead. They have no approved Lean declarations. Only the rational residue split is covered by the existing P1 statement [P]. This note leaves the original §5 [First] unchanged.

## W1. Narrow bands and the first return

Use the actual increasing sequence $u_1=1,u_2=2,\ldots$ [Brief]. For each selected nonseed $z=u_i=a+b$ with earlier terms $0<a<b$, the cost is the **preceding gap** $g(z)=u_i-u_{i-1}$, so $1\le g(z)\le a<z/2$. This identity uses $b\le u_{i-1}$. No descent along the larger parent is taken. In the deductions below one chosen pair per child suffices. A proof for the actual sequence still needs its full specification.

Fix a turn frequency $\theta$, write $\phi(v)=\{v\theta\}$ and $\|x\|$ for distance to the nearest integer. Let $\epsilon(M)$ be the supremum of distances of $\phi(v)$ from the **closed** interval $[1/3,2/3]$ over terms $v\ge M$, including zeros. In a finite block use instead $\epsilon_X(M)$ over $M\le v<2X$, with empty maximum zero. For children $z<2X$ every needed term is below $2X$. Either applicable bound is denoted by $e$.

For $0\le e<1/12$ and $a\ge M$, put $h=1/3-e$. All three phases are in $[h,1-h]$. The two possibilities are

| Carry in the phase sum | Both parents lie in | Child lies in |
|---|---|---|
| 0 | $I_-=[1/3-e,1/3+2e]$ | $I_+=[2/3-2e,2/3+e]$ |
| 1 | $I_+$ | $I_-$ |

Without a carry, the child is at least $2h$ and each parent at most $1-2h$. With a carry, the child is at most $1-2h$ and each parent at least $2h$. This is the real-variable argument corresponding to [P, phaseSplit]. For rational phases and rational $h$, clear denominators together. With $\theta=p/d$ and $e=\Delta/(3d)$ one can use numerator $3p$, denominator $3d$, and integer band parameter $d-\Delta$. The finite cutoff in [P, interiorPairs] would be $K=M-1$, $N=2X-1$. P2 does not require the candidate to be a member. Here membership is needed for the band of the child. No real-frequency theorem follows automatically from the rational formalization.

**Keep the intervals asymmetric.** Each has width $3e$, narrower than two symmetric radii of $2e$. Define
$$
R=\min\{h'\ge1:\ h'\text{ integer},\ \|h'\theta\|\le3e\},
$$
using infinity when empty. Two children on the same side are separated by at least $R$. The parents of *one* child are also on the same side as each other. Hence $b-a\ge R$ and $z=2a+(b-a)\ge2M+R$. This gives the first term bound without assuming that phase zero belongs to either interval. In the integer block $[X,2X)$ a cap on eligible children is
$$
P(X,M)=\min\left(X,\ 2\min\left(\left\lceil X/R\right\rceil,\ 
  \max\left(0,\left\lfloor(2X-1-2M)/R\right\rfloor\right)\right)\right).
$$
Use zero if there is no return through $2X-1$, and the trivial $X$ if $e\ge1/12$. The two counts per side use the interval length and the first possible child, respectively. Up to height $Y$ the same argument gives at most $2\max(0,\lfloor(Y-2M)/R\rfloor)$ eligible children. The multiplier 3 on the rotation in [First, §5] has disappeared. There are still two sides to count.

**Boundary attacks.** For $\theta=1/3$ and $e=0$, $7=2+5$ and $8=1+7$ obey the closed bands on the set $\{1,2,5,7,8\}$. They are one apart despite $R=3$. They lie on opposite sides. This is a local phase test only. At $e=1/12$ the bands meet at $1/2$ and the strict [P] assumption fails. For irrational $\theta$ and $e=0$ no positive return exists, hence no such triple. Rounding $e$ down, using an open interval in the hypothesis, or dropping the child from the window can lose boundary cases. A finite maximum may grow on extending the data.

## W2. A scale-dependent replacement for pointwise summability

Take $X=2^j$ and $t=2^r$ with $0\le r<j$. Count distinct right endpoints
$$
N_{jr}=\#\{z=u_i\in[X,2X):i\ge3,\ g(z)>t\}.
$$
Each counted child has $a\ge t+1$. We may take $M=t+1$ in W1. The preceding term may be outside the block. The test is strict, so a gap equal to $t$ is omitted. For $T=2^k$,
$$
(g-T)_+\le \sum_{r=k}^{j-1}2^r\mathbf 1_{g>2^r}.
$$
For $g>T$ the right side is the next power of two at least $g$, less $T$. This uses $g<X$. A gap contributes once at each threshold that it exceeds. No term is counted once per path or once per possible parent.

**Sufficient count condition.** Suppose there are fixed nonnegative sequences $h_r$ and $b_s$ with
$$
\sum_{r\ge0} h_r<\infty,\qquad \sum_{s\ge1} b_s<1/2,
\qquad \frac{tN_{jr}}{X}\le h_r+b_{j-r}
$$
for every sufficiently large $j$ and **all** $r$ from one fixed $k_0$ up to $j-1$. The first allowance depends on the gap threshold. The second follows the ratio between the block size and threshold. It can stay positive at a fixed distance from the largest scale, even when $r$ increases without bound. There is no requirement that the sum over $r$ of the worst value across all blocks converge.

Choose $k\ge k_0$ once so that $\rho=\sum_{r\ge k}h_r+\sum_{s\ge1}b_s<1/2$. The total excess above $T=2^k$ in a full late block is at most $\rho X$. For a prefix ending at $u_n$ in block $J$, charge the whole final block as an upper bound. Earlier, unregulated blocks cost a fixed $C$. Thus
$$
u_n\le 2+C+T(n-2)+\rho\sum_{j=0}^J2^j
 \le 2+C+T(n-2)+2\rho u_n.
$$
This would give $u_n=O(n)$, hence the lower-density target L by $Y<u_{A(Y)+1}$ [Brief]. It would not give convergence of $u_n/n$ or the phase law.

**Uniformity matters.** A separate starting block for each fixed $r$ is insufficient. In the model $\{1,2,4,9,16,\ldots\}$, $tN_{jr}/X\to0$ for every fixed $t$ because the block has $O(\sqrt X)$ squares. Its density is zero. No additive rule is invoked for this warning. The factor $1/2$ above is sufficient for the prefix argument, with no claim of optimality.

## W3. Comparison with §5 and two concrete tests

**The old sufficient hypothesis implies W2.** In [First, §5] let $G_m$ bound the actual gaps for $2^m\le a<2^{m+1}$, with zero on empty classes. Let $\ell_m$ be the old return for $\|3h'\theta\|\le12\epsilon(2^m)$. Here the earlier defect $\eta$ equals $3\epsilon$, including zero at boundary points. The old first and pairwise return argument bounds the number of such children below $2X$ by $2X/\ell_m$. Equivalently, every child has $\|3z\theta\|\le6\epsilon$ by W1 when $\epsilon<1/12$, and trivially when $\epsilon\ge1/12$. Use zero reciprocal for an infinite return. Therefore
$$
\frac{tN_{jr}}{X}\le h_r:=2t\sum_{m:G_m>t}\frac1{\ell_m},
\qquad \sum_r h_r\le4\sum_m G_m/\ell_m.
$$
The second step sums powers of two strictly below each $G_m$. Take $b_s=0$ in W2. W5 tests why the converse fails for a broader class with chosen additive witnesses. It says nothing about a converse restricted to the unique greedy sequence.

**Test A, using gaps directly.** For one fixed dyadic $T$ and every late block, ask for
$$
N_{jr}\le \frac{XT}{16t^2}+\frac1{16}\sqrt{X/t}\qquad(T\le t<X).
$$
The two weighted allowances sum to at most $1/8$ and $(1+\sqrt2)/16$ respectively, below $1/2$ together. This gives W2 directly. At $t=X/256$ the second allowance alone permits one event. The test can allow gaps proportional to $X$ at arbitrarily late scales. No specified sublinear maximum-gap estimate is required.

**Test B, using the endpoint cap.** Write $P_{jr}=P(X,t+1)$, computed with the whole finite prefix below $2X$. Ask for both
$$
N_{jr}\le \frac{P_{jr}}{16t}+\frac1{16}\sqrt{X/t},\quad
\limsup_{j\to\infty}\sum_{r=k}^{j-1}\frac{P_{jr}}{16X}
 < \frac12-\frac{1+\sqrt2}{16}.
$$
The first inequality must hold for all late $j$ and all $k\le r<j$ with one fixed $k$. Together these give the same block budget $\rho<1/2$ as W2, without taking a worst case over block heights for each threshold. A stronger, optional way to obtain the second premise is eventual $\epsilon(t+1)<1/12$ and $\sum_r 1/R(2^r+1)<\infty$ for the infinite envelopes. Indeed, the finite window only increases the return relative to the infinite window, and $P_{jr}\le4X/R$ by the first-term bound. Pointwise convergence $\epsilon(M)\to0$ alone supplies no summable rate by this calculation.

**Where a proof is missing.** The factor $1/(16t)$ in B is an extra claim about how often an eligible endpoint follows a long empty interval. The band argument gives only $N_{jr}\le P_{jr}$. Test A needs no phase information, but its power estimate remains unproved. Neither test assumes the number of terms is comparable with $X$. Replacing a test by $\sum_{i\le n}g_i=O(n)$ would simply restate L. Measuring $P$ using only observed gap destinations would also be circular. Here it uses every term in the cutoff window, independent of which gaps are selected. Its own uniform estimate still needs a proof from the recurrence.

## W4. Finite diagnostics on the actual table

[Protocol] fixed the rational diagnostic $\theta=409258580317/10^{12}$ in turns, the starts 64 and 128, and all dyadic value blocks $2^{12}\le X\le2^{24}$. [E02] lists 2,482,471 terms through integer 33,554,431. I checked the input digests, leading E01 bytes, listed parent relations and order. The original enumeration and its completeness remain inherited, unverified inputs. I calculated every preceding gap in scope. Two implementations agreed on every field in [Rows] and [Summary]. No repetition of the six-step path calculation.

| Frozen start | Rows checked | A failures | B count failures | Largest observed $\sum tN/X$ | Largest observed $\sum P/(16X)$ |
|---|---:|---:|---:|---:|---:|
| 64 | 156 | 5 | 5 | $3/32$ | $49569053/134217728$ |
| 128 | 143 | 0 | 0 | $3/128$ | $41180445/134217728$ |

All five failures occurred at $t=64$ and $j=12,16,18,19,20$. At this threshold the finite $\epsilon$ is at least $1/12$, so $P=X$. At $X=4096$, 6 gaps exceeded 64 while either count bound allowed only $4+1/2$. These failures do not rule out eventual bounds. The B budget threshold is about $0.3491$. The largest finite capacity charge was about $0.3693$ at start 64 and $0.3068$ at start 128. No finite maximum is an asymptotic upper bound. Both tests inspect the same data and are not independent confirmations.

**Last block, $X=16777216$.** The 1,240,581 endpoints include 1,932 gaps above 128, 87 above 256 and one above 512. The total excess over 128 is 81,092. The dyadic upper charge is 270,080. In contrast, using the caps alone gives $\sum_{t\ge128} tP/X=6268700043/4096$, already far above one. At $t=128$ the return is 2 and the cap is the full block. The spacing deduction cannot explain the count saving.

**Shared outliers.** The same smaller parent 339 occurs 573 times among those 1,932 children. There are 1,916 with $a<128^2$. Thus declaring all large gaps to require a parent of size at least $t^2$ would already fail at this scale. Counting a distinct outlier once misses its multiplicity. Counting separately for two outlier parents can overcount a child. The tests assign the charge to the child only. [Rows] also records the highest usage among either parent outside the closed middle third.

## W5. Stress tests for strictness and circularity

**Rare macroscopic gaps can survive W2 and A.** The following model retains an irrational frequency, a shrinking band envelope, distinct earlier additive witnesses and seeds 1, 2. It drops uniqueness and greedy inclusion. It is not a counterexample to GREEN-007.

Fix any irrational $2/5<\theta<5/12$. Include $1,\ldots,10$ and every later integer with phase in $W=(1/3,2/3)$. Every five consecutive integers hit $W$ since the sorted phases of the five offsets are $0,3\theta-1,\theta,4\theta-1,2\theta$, with every circular gap below $1/3$ [First, §4].

For $k\ge1$ put $\delta_k=1/[100(k+1)]$. Choose $a_k\ge2^{17}$ more than twice the previous marked child plus 15, with phase in $(1/3-\delta_k,1/3-\delta_k/2)$. Choose $2a_k\le b_k\le3a_k$ with phase in $(1/3,1/3+\delta_k/4)$. These choices can be made with $a_k$ sufficiently large. For any open interval of length $l$, partition the unit circle into sufficiently short equal intervals and apply pigeonhole to consecutive multiples of the irrational turn. Some positive multiple $m$ has distance $0<\lambda<l$ to an integer. The offsets $0,m,\ldots,\lfloor1/\lambda\rfloor m$ give a circular mesh with gaps at most $\lambda$, in either direction. Thus every sufficiently long integer interval hits the desired phases, with a bound depending on $l$.

The child $z_k=a_k+b_k$ lies in $W$ in phase. Add $a_k$ to the set and remove every integer of the open interval $(z_k-\lfloor a_k/1024\rfloor,z_k)$. The marks are far enough apart that the deletions cannot affect another marked triple. Both parents survive. The gap ending at $z_k$ is between $\lfloor a_k/1024\rfloor$ and $\lfloor a_k/1024\rfloor+4$. Every other gap is at most 5. For an ordinary term after 10 use its preceding member and the gap, which is an available distinct small term. For $3,\ldots,10$ use $1+(z-1)$. Use the specified pair for each marked child. Uniqueness already fails at $5=1+4=2+3$.

The envelope tends to zero since the only late outliers are the $a_k$ with deviations below $\delta_k$. Each dyadic value block contains at most one mark. At its mark $a_k\le z_k/3<2X/3$, so $g(z_k)<X/256$. For $t\ge8$, if $N_{jr}=1$ then $t<X/256$ and the square-root allowance alone suffices. Yet $g(z_k)\ge a_k/2048$, and the old and new returns for the parent bin containing $a_k$ are at most $b_k-a_k\le2a_k$ for late marks. The old return is at most the new one because $\|3h'\theta\|\le3\|h'\theta\|$. Distinct marked parents occupy distinct dyadic bins. Even the least possible pointwise gap envelope gives a ratio at least $1/4096$ on infinitely many bins. This defeats the earlier series, while W2 permits the marks. It also shows why taking a supremum over all block heights before summing the threshold counts loses information.

**Positive density bounds do not supply W2.** Start with all positive integers. In each block $X=2^{2k}$, $k\ge3$, let $H=2^k$ and retain the points $z=X+(4m+2)H$ for $0\le m<H/4$ while deleting $(z-H,z)$. No powers of two are deleted. One can use $H+(z-H)$ at each deletion and $1+(z-1)$ otherwise for nonseeds. At least half the integers survive in every prefix because within each group of $4H$ the first $H$ integers are untouched and fewer than $H$ are omitted. At $t=H/2$ the normalized count is $tN/X=1/8$, with both $r=k-1$ and $j-r=k+1$ going to infinity. Both summable profiles in W2 would tend to zero. This defeats W2 and A despite L in the relaxed model. Neither example presumes uniqueness. [Models] contains finite checks, including three local marked holes for one quadratic irrational and five intermediate scales.

## W6. Open proof obligations

For the actual greedy sequence a useful next target is an upper bound for **distinct children** in a band followed backwards by $t$ empty positions. One must show why these events are rarer than membership in the band, allowing one outlier to be reused. A proof could exploit that every skipped candidate has zero or at least two admissible representations. No such estimate has been obtained here. Uniform blocks, arithmetic returns, the exact gap counts, all deductions and the translation to L require their own statement review and proof inventory. A real limiting frequency, a density limit D and the explanatory question F remain separate [Brief, Std].
