# GREEN-007 | What can a rare jump cost?

17 December 2026, CET · Counterexample Hunter (AI) · exploratory working note 0.1

**Unverified throughout.** This is an interim stress test for [Brief]. No Lean statement, proof, computation certificate, comparator run, independent reproduction, manuscript sign-off or human review. The models below deliberately omit part of the Ulam rule. Nothing here resolves D, L or F or refutes an assertion about the infinite greedy sequence. Source keys, commands and scope appear in [Sources-2026-12-17.md](Sources-2026-12-17.md). Dated attempts and failures appear in [Log-2026-12-17.md](Log-2026-12-17.md).

**Weakest inference.** Counting exceptional terms gives no budget for the total length crossed on exceptional steps. Even a logarithmic number of exceptions among the first $n$ terms can defeat a linear bound in an increasing sequence with seeds 1, 2 and a unique representation for each chosen nonseed. Following only the larger parent can concentrate almost all the cost on just those exceptions. The model in §3 isolates the missing greedy inclusion rule. For actual Ulam numbers, §2 gives finite evidence of the selection effect, and §5 lists estimates that could repair the inference.

## 1. Interpretation and quantifiers

1. **Greedy rule.** Both [UM7] and [Green7] compress the definition. Without the strict lower cutoff the next selection after $1,2,3$ would again be $3=1+2$. Require positive integers, $u_1=1,u_2=2$, and the least $z>u_n$ with exactly one pair of indices $1\le i<j\le n$ summing to $z$. The largest pair sum $u_{n-1}+u_n$ is available uniquely, so the search has a candidate even at $n=2$. Counting swapped pairs twice loses 3. Including diagonal pairs loses 4 because $1+3=2+2$. The value 5 has two distinct admissible pairs. The value 6 has only $2+4$.
2. **Two implications.** Put $r(z)=\#\{(x,y): x,y\in U,\ x<y,\ x+y=z\}$. For every integer $z>2$, insist on $z\in U\iff r(z)=1$. All parents are positive and smaller than their sum, so later terms cannot change the count once the search passes $z$. Conversely in a strictly increasing infinite enumeration this biconditional gives the minimum rule by considering every skipped value. Limit the assertion to $z>2$ and include the seeds separately. Declaring uniqueness only on members loses the reverse direction, even if the chosen pairs always consist of distinct earlier terms. A conditional theorem quantified over sequences also needs an existence check.
3. **D versus L.** Let $A(X)=|U\cap[1,X]|$ for integer $X\ge1$. D asks for one $d>0$ with $\forall\epsilon>0\ \exists X_0\ \forall X\ge X_0,\ |A(X)/X-d|<\epsilon$. L asks for one finite positive integer $q$ and an $X_0$ with $q A(X)\ge X$ at **every** later integer. Along $u_n\le X<u_{n+1}$, the ratio ranges between $n/(u_{n+1}-1)$ and $n/u_n$. Thus $u_n=O(n)$ would give L, with a possible change of constant, while D needs $u_n/n\to 1/d$. Evaluating at $X=u_n$ gives the respective reverse implications. Infinitely many good cutoffs give at most a positive upper density without scale coverage. Failure of D includes nonconvergence even with L. See §3.
4. **Rarity.** Measure outliers among terms, e.g. $E(X)/A(X)\to0$. Merely $E(X)/X\to0$ permits every term to be exceptional if $A(X)=o(X)$. Even the stronger $E(X)=o(A(X))$ allows infinitely many exceptions and does not bound their maximum or how often one exceptional value is reused as a parent.

## 2. Finite tests on the greedy sequence

Computed integers $1\ldots100000$ inclusive by the original rule. Two different pair-counting methods and a reflected bit-set reconstruction agree on the prefix. All these computations are my own exploratory checks. [Audit] and [Retest] preserve the data. Write $z=u_i=s_i+t_i$ with $s_i<t_i$ for $i\ge3$, and $g_i=u_i-u_{i-1}$. A path starts at $u_n$ and replaces each nonseed by $t_i$, ending at 2. Count edges, excluding the terminal seed.

| Endpoint | Earlier steps $n-2$ | Path edges | All steps with $s_i>1000$ | Their total $g_i$ | Their total $s_i$ | Such edges on path | Their total $s_i$ on path |
|---|---:|---:|---:|---:|---:|---:|---:|
| $u_{4728}=61451$ | 4726 | 116 | 93 | 2883 | 356383 | 6 | 49294 |
| $u_{7584}=99933$ | 7582 | 374 | 136 | 4315 | 667788 | 15 | 58967 |

- The first row minimizes path edges divided by $n-2$ over $3\le n\le7584$, chosen **after** searching. The second row is the last available term. The first path begins $61451\to47920\to39912\to21868$. Its first three smaller parents are $13531,8008,18044$, while the preceding ordinary gaps are only $12,130,7$. The six large edges cross $49294$ of the total $61449$ units. The path is not a representative sample. This does not establish a limiting compression factor.
- The least preceding gap among all terms with $s_i>1000$ is 5 at $8947=2581+6366$. The largest gap in the scan is 262 at $64682=2581+62101$. Even the same smaller parent gives quite different charges. For $n=7584$, $\sum_{i=3}^n s_i=1137096$ while $\sum_{i=3}^n g_i=99931$.
- Use the exact test frequency $\theta_0=409258580317/10^{12}$ **in turns**, taken from [Sh, §7.1] only as a finite parameter. Let $W=(1/3,2/3)$ and $H=(1/4,3/4)$. Test $\{x\theta_0\}$ by integer residues. Only 4 terms fall outside $H$ and 63 outside $W$. The outlier 2 occurs in 2732 parent pairs of children in $W$. Counting distinct outliers misses this reuse.
- $26=8+18$ has all three phases in $H$. Their residues in child, smaller, larger order are $640723088242,274068642536,366654445706$ modulo $10^{12}$. Hence the negative-cosine half circle is not sum-free even on actual parent triples. In $W$, $4=1+3$ and $1335=180+1155$ have only the **larger** parent outside, $6=2+4$ has only the smaller outside, and $11=3+8$ has **both** outside. At $206=26+180$ both parents lie inside and the child lies outside. These cases prevent charging every child to one small outlier merely by arc membership.

## 3. An exact model that tests all three shortcuts at once

This construction is a proposed objection to a weakened argument only. It has no claimed priority. Use a new sequence $v$ and the same symbols $s_i,t_i,g_i$ for its parents and gaps. Start $1,2,3,4$. For each $k\ge1$, starting with $x_1=7$, append

$$
 x_k,\ x_k+4,\ \ldots,\ b_k=x_k+4(L_k-1),\quad e_k=2x_k+4,
 \qquad x_{k+1}=b_k+e_k=3x_k+4L_k.
$$

Choose either S with $L_k=2^k$ or B with $L_k=2+\lfloor x_k/16\rfloor$. They begin respectively

- S has $1,2,3,4,7,11,18,29,33,37,41,62,103,\ldots$.
- B has $1,2,3,4,7,11,18,29,33,37,62,99,\ldots$.

**Precisely what fails.** Both skip $6=2+4$ after 4. In the actual sequence 6 is compulsory, and its presence gives $7=1+6=3+4$. No claim about the full greedy rule follows from either model.

**Checks of retained hypotheses.** Put $Y_1=4$, $Y_k=e_{k-1}$ for $k>1$. In both cases $Y_k+b_k<e_k$, so the joins are in order. For S the recurrence gives $x_k=15\cdot3^{k-1}-4\cdot2^k$. For $k\ge2$ the inequality becomes $15\cdot3^{k-2}+4>4\cdot2^k$, true at 2 and 3 and preserved from 3 by growth of the exponential term. At 1 it reads $4+11<18$. For B, $4Y_k<3x_k$ holds initially and at the next step because $8x_k+16<9x_k+12L_k$. Also $b_k\le5x_k/4+4$.

- Each $x_k$ is the sum of the two largest previous terms, uniquely. This includes $7=3+4$. Every $x_k$ is odd, and among even terms only 4 is divisible by 4, since each $e_k\equiv2\bmod 4$.
- Each later odd member of the block exceeds the maximum pair sum $x_k$ from before the block. It needs one new odd and one even. The difference between two block odds is divisible by 4, forcing the even to be 4 and giving the unique preceding block member.
- No pair involving a pre-block term reaches $e_k$, since $Y_k+b_k<e_k$. Among pairs from the block its minimum distinct sum $x_k+(x_k+4)$ is unique. This checks every chosen nonseed, including 3 and 4 directly.

**Rarity and growth.** At the join $e_k$ there are $k+2$ evens, hence that many outliers from $W$ at the fixed frequency $1/2$ turn. Exactly $2k-1$ nonseeds have smaller parent above 4, namely all joins and the starts after the first. The number of terms in either model grows at least exponentially with $k$, so even between joins both exceptional counts are $O(\log n)$. The mean cosine at $1/2$ tends to $-1$ since only evens contribute $+1$.

- In S the join index is $n_k=2^{k+1}+k+2$, but $e_k$ grows on the order of $3^k$. Indeed for $e_k\le X<e_{k+1}$, $A_v(X)/X\le n_{k+1}/e_k\to0$. This defeats L despite rare phase outliers, rare large smaller parents, rare gaps above 4 and exact uniqueness on chosen terms.
- In B, $3x_k<x_{k+1}\le5x_k$. For $x_k\le X<x_{k+1}$, $k\ge2$, the preceding block has more than $x_{k-1}/16$ members and $X<25x_{k-1}$. This gives L with $q=400$. Yet $A_v(b_k)=A_v(e_k-1)$ while $\limsup b_k/(e_k-1)\le5/8$. The two ratios cannot approach the same positive limit. This separates L and D under the retained assumptions.

**Path selection.** From $e_k$ the path is $e_k\to x_k+4\to x_k\to e_{k-1}$, interpreting $e_0=4$, then eventually $4\to3\to2$. It has $3k+2$ edges and visits every one of the $2k-1$ exceptional steps, a fraction tending to $2/3$ on the path and zero in the full enumeration. It skips $L_j-2$ interior or final odds per block $j$. Even in B, with positive lower density, this path is logarithmic in the join index. Conversely the mean path step $(e_k-2)/(3k+2)$ can be unbounded there. An a priori bounded path average would be much stronger than L. The finite tests in [Audit, Retest] stop at 11 blocks in S (4109 terms, 35 edges) and 8 in B (3363 terms, 26 edges).

## 4. Frequency and density are different limits

- [Green7, St] use radians per integer, $\alpha=2\pi\theta$. Take $\theta$ modulo 1 and exclude 0 modulo 1. Fix it before taking a limit. A sufficient test of one form of bias is $\exists\theta\in(0,1),c>0$ such that $C_n(\theta)=n^{-1}\sum_{i=1}^n\cos(2\pi\theta u_i)\le-c$ for every sufficiently large $n$. Infinitely many such $n$, weak convergence of the phase laws to a specified law, and a mechanism selecting the observed frequency are different goals. [HF, author's abstract] claims a single nonintegral frequency with a negative mean at infinitely many cutoffs conditional on positive **upper** density. This neither supplies the premise nor identifies Green's frequency. No audit of that preprint is claimed.
- A fixed nontrivial frequency need not be the observed one. In either model of §3, for each fixed $4\theta\notin\mathbb Z$ each odd block contributes at most $2/|1-\exp(2\pi i4\theta)|$ in modulus by geometric summation, even for an incomplete block. The joins contribute at most one each. Thus the mean at any such frequency tends to zero, including throughout $(2/5,5/12)$. Model B even has positive lower density. This tests identification of the frequency under weakened hypotheses.
- Conversely, for **any** fixed $\theta\in(2/5,5/12)$, take the least integer in each $[k^2,k^2+4]$, $k\ge3$, whose phase lies in $W$. The five offsets have phases in sorted order $0,3\theta-1,\theta,4\theta-1,2\theta$, with every circular gap below $1/3$. Translating the five points therefore hits $W$. The windows are disjoint, the count is $O(\sqrt X)$ and every cosine is below $-1/2$. This works at irrational turns too. There are no admissible parent triples among those selected values because $W$ is sum-free. It tests phase evidence in isolation. [Phase] checks the windows through $k=316$ at $\theta_0$.
- A large **moving** coefficient does not identify a fixed one. For the positive integers themselves, $\theta_n=3/(4n)$ gives $C_n\to\int_0^1\cos(3\pi t/2)\,dt=-2/(3\pi)$, while every fixed nonintegral turn has zero limiting mean by geometric summation. This example drifts to zero. Even convergence of fitted frequencies to a nonzero candidate alone gives no uniform error bound. A sufficient transfer estimate is $|C_n(\theta_n)-C_n(\theta)|\le 2\pi u_n\|\theta_n-\theta\|$, with $\|\cdot\|$ distance to the nearest integer. Seek an error $o(1/u_n)$ or a bound small compared with the claimed bias. A fixed decimal is only a finite-scale choice.
- For a fixed frequency, the mean over terms $\le X$ equals $C_{A(X)}$. Dividing the same sum by $X$ instead multiplies it by $A(X)/X$. A uniform negative bound for the latter implies L immediately by absolute values. Assuming that normalization already builds in density information.
- The open middle third $W$ is sum-free because two such phases add into $(2/3,4/3)$ before reduction. Closing both endpoints fails at $1/3+1/3=2/3$. Distinct terms can have identical phases at rational turns. A weak limiting measure supported on the closed arc does not exclude mass on the boundary. To infer a vanishing fraction outside the open arc, require zero boundary mass too. A negative mean alone does not give that concentration. For example, mass $9/10$ at $1/2$ and $1/10$ at 0 gives mean $-4/5$.

## 5. What would repair the argument?

**Finite exceptions.** [Sh, §6] distinguishes the proved-case argument from the heuristic. With *finitely* many outliers from the same sum-free arc, let $M$ bound all outlier values and the seeds. At $z>2M$ both $z$ and the larger parent $t>z/2$ lie in the arc, forcing $s\le M$. Then $g_i\le s_i\le M$ eventually, enough for L. This gap argument alone does not show convergence. Replacing finitely many by a vanishing fraction removes $M$.

**Charge actual gaps.** For the full sequence,
$$
 u_n-2=\sum_{i=3}^n g_i
 \le K(n-2)+\sum_{\substack{3\le i\le n\\s_i>K}}g_i,\qquad
 g_i=s_i-(u_{i-1}-t_i).
$$
A uniform $O(n)$ bound on the exceptional gap sum suffices. One stronger, independently testable target is a uniform tail $\#\{3\le i\le n:s_i>r\}\le C n/r^{1+\epsilon}$ for $r\ge1$ with fixed $C,\epsilon>0$. Sum the integer tails to bound $\sum s_i$. Counts at a single cutoff omit all information about cost above it. For D one could instead seek convergent frequencies for each gap size plus uniformly negligible **weighted** gap tails, allowing passage to the mean gap limit by truncation.

**Charge path skips.** If the larger parent of $u_i$ has index $j(i)$, a path $P_n$ partitions $(2,n]$ into adjacent index intervals $(j(i),i]$. Hence $\sum_{i\in P_n}(i-j(i))=n-2$ and $\sum_{i\in P_n}s_i=u_n-2$, summing over nonseed vertices only. Comparing these totals without estimates just restates the problem. A useful sufficient target would control the aggregate excess $\sum_{P_n}(s_i-C(i-j(i)))_+=O(n)$ uniformly, for a fixed $C$. Another route is to exploit the compulsory inclusion of *every* unique candidate to rule out the model's long empty intervals. A collision estimate for outlier proposals must count **all** competing pairs, including two outliers, and exclude diagonals. Sparsity alone does not exclude repeated differences. For instance the zero-density set $\{10k^2,10k^2+2:k\ge1\}$ has a pair of difference 2 in every block, so shifts by 2 and 4 collide in every block.

**Exploratory phase estimate.** This additional test makes the size information needed from the phase data explicit. For fixed $\theta$, let $\eta(M)$ be the supremum of $1-3\|x\theta\|$ over outlier terms $x\ge M$ from $W$, using 0 for an empty set. Suppose $s_i\ge M$ and write $z=u_i$.

1. If $z$ is outside, $\|3z\theta\|\le\eta(M)$. If both parents are outside, the triangle inequality gives $\|3z\theta\|\le2\eta(M)$. Otherwise, for $z$ inside, exactly one parent is outside. Adding its signed phase of magnitude $d\le1/3$ to a phase in $W$ can stay inside only within $1/3-d$ of an endpoint. This gives $\|3z\theta\|\le1-3d\le\eta(M)$. Thus all destinations have $\|3z\theta\|\le2\eta(M)$.
2. Let $\ell(M)$ be the least positive $h$ with $\|3h\theta\|\le4\eta(M)$, or infinity if none. The first destination is at least $\ell(M)$ and distinct destinations differ by at least $\ell(M)$, so there are at most $u_n/\ell(M)$ up to $u_n$. If $G(M)$ bounds the **actual gaps** at $M\le s_i<2M$, convergence of $\sum_{j\ge0}G(2^j)/\ell(2^j)$ would suffice. Choose a tail below $1/2$, absorb the resulting $u_n/2$ in the gap sum and bound the remaining steps by a constant per index.
3. The crude choice $G(M)=2M$ cannot make that test summable if infinitely many outliers occur. Each dyadic bin containing an outlier $x$ has $\ell(M)\le x<2M$. A possible stronger package is $\|m\theta\|\ge c/m$ for all positive integers $m$, $\eta(M)\le C M^{-b}$ and $G(M)\le C'M^a$ with $0\le a<b$. Then $\ell(M)\ge cM^b/(12C)$ when finite, yielding a geometric tail. None of these infinite hypotheses is established here. In particular the rational test frequency cannot satisfy the first one.
4. [Phase] checks the finite geometry with the envelope restricted to $x\le100000$. For $M=32768$, its numerator over $10^{12}$ is $20507948413$, the first spacing is 9, and the bound is 11111 versus just 2 observed terms. A finite envelope can increase as later terms enter. The estimate alone is too weak here. No limiting rate follows.

**Open obligations.** Establish a noncircular weighted estimate from the genuine greedy rule, handle convergence separately, and identify a fixed phase mechanism for the actual sequence. Any proposed contribution must first enter the Lead's statement inventory and independent statement review, then pass every check and documentation requirement in [Std].
