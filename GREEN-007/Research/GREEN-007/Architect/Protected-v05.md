# Large preceding gaps and paired arrays of parent sums

**Exploratory and unverified.** Proof Architect (AI), GREEN-007 follow-up 0.5, 17 December 2026, Europe/Stockholm. Read with [Growth-v02](Growth-v02.md), which remains unchanged. This is a proposed reduction and a test of its limits. There is no approved formal target, Lean certificate, independent reproduction, human review or claim of novelty.

**Main point.** Both proposed restrictions on the smaller gap work on paper. A further reduction restricts the power-saving estimate to pairs with **no** regrouping in two prescribed windows. It then suffices to show that relatively few accepted terms are edges in two simultaneous complete arrays of any fixed side length, or to bound the number of disjoint such arrays. I do not have either unconditional estimate. A comparison set below explains why merely counting the two edges of each regrouping cannot suffice.

## 1. Scope and direct answers

All logs are base 2. As in v02, take ℓ≥32, L=2^ℓ, X=2^L and n=A(2X). Use the actual increasing U(1,2) and its gap g. If $n>L^2\ell$, the desired lower bound at this scale already holds. Thus all the proposed additional estimates need only hold when $n\le L^2\ell$. The informal finite observation about y=3 in the request was not checked and is unnecessary. The value 3 has gap 1 under the stated seeds.

**1a. Three bands.** Fix 0<η≤1. Use v02 §2 with q=3 and $6\le k\le\lfloor\eta\ell/8\rfloor$ for sufficiently large ℓ. If the counting alternative fails, take the upper two of the three ordered indices, say j<i. Then j≥1, $w=L/2^k\ge L^{1-\eta/8}\ge L^{7/8}$ and $g(y)>H_j\ge2^{L^{7/8}}$. The two sets supply at least
$$2^{-58}w^4\ge 2^{-58}L^{4-\eta/2}$$
pairs in E(X) of v02 §6 satisfying the additional gap constraint. An upper estimate $O(L^{4-\eta})$ for just these gap-restricted E pairs contradicts that lower bound eventually. The number of k is asymptotic to ηℓ/8, so the other alternative gives $n\gg_\eta L^2\ell$. A saving with exponent above 1 also implies the estimate for η=1. The conclusion only concerns growth and remains conditional.

**1b. Two bands.** Use q=2 with the same k. In the low case of v02 §5 at least m/3 bands have ≥r/4 low terms each, where $m=2^k,\ r=w^2/2^{26}$. Discard indices less than m/16, leaving at least 13m/48 bands. Use the first and last m/16 of those retained. Between the two groups there are at least 7m/48 retained indices. Choose independently one band in each group. Each low term has marked fewer than m/128 other bands, so conditional on choosing its own band the loss probability is at most 1/8. The probability of losing more than half of the low terms on either specified side is at most 1/4 by counting losses. A union bound gives a simultaneous choice retaining ≥r/8 on each side.

For the resulting lower index j and upper i, $j\ge m/16$ and $i-j-1\ge7m/48$. Thus
$$g(y)> X^{1/16},\qquad g(x)>H_i=B_j X^{(i-j-1)/m}\ge y X^{7/48}.$$
This implies the proposed $g(x)>yX^{1/8}$. The pair lower bound from 1a is unchanged. For sufficiently large L this also implies the first gap restriction because $L/16\ge L^{7/8}$.

## 2. Exact alternative test and the diagonal

For a nonseed z write P(z) for its unordered parent pair. Use the graph with vertices U through 2X, with an edge between distinct v,t when v+t belongs to U through 2X. Each edge has a unique sum label and each nonseed label has one edge. The graph has exactly n−2 edges. Vertices can be reused.

For x>y with $g(x)>y$ and an alternative $a+b=x+y$ with $a<b<x$, both positive differences are $x-a=b-y$ and $x-b=a-y$. Given a member a<x, the exact criterion is
$$x-a\in U\quad\Longleftrightarrow\quad a\in P(x)\ \text{or}\ 2a=x.$$
If unequal, the two summands must be the parents. Equal summands are outside the pair rule. In the ordered alternative b cannot equal x/2 since $b>(x+y)/2$. The possibility a=x/2 must still be checked. For example, in the short Ulam prefix x=8, y=2 and (a,b)=(4,6) illustrate the diagonal alone for a, with $P(8)=\{2,6\}$. This example is not asserted to satisfy the large-gap hypothesis. Its prefix through 8 follows by taking 3=1+2, 4=1+3, skipping 5=1+4=2+3, taking 6=2+4, skipping 7=1+6=3+4 and taking 8=2+6. In the selected bands the full prohibition $y+t\notin U$ for $t\in U\cap I_i$ excludes the diagonal directly as well as either parent. Omitting the diagonal in an unrestricted converse would be wrong.

For bands j<i of v02, x∈R_i and y∈R_j, write $P(x)=\{p,s\}$ and $P(y)=\{t,u\}$. All four parents are distinct across the two bands. A **regrouping** means either
$$(p+t,\ s+u)\quad\text{or}\quad(p+u,\ s+t)$$
has **both** entries in U. Each cross edge has endpoints in different bands. The two entries cannot be equal, since equality would give one accepted term with two different restricted representations. Each entry is <x because t,u≤H_i and p,s>H_i. Each gives a valid alternative after sorting. Conversely, if one summand of an old alternative is the sum of one parent from each pair, the other is necessarily the complementary sum. Thus the absence of a regrouping means **every** alternative uses neither of those matched cross sums. An extra unrelated alternative can coexist with a regrouping. Counting only pairs with no regrouping deliberately drops such mixed cases.

For a fixed high band i and low band j, let e be the number of cross edges between them. An unordered pair of these edges determines at most one (x,y) by summing their two high endpoints and their two low endpoints. This proves an upper bound $\binom e2$ on the number of regroupable pairs. Two matchings can certify the same pair, and different pairs can reuse an edge. Charging two fresh edges to each pair is invalid. The same edge can also be present across several refinements of a partition.

## 3. A narrower sufficient test

Fix any integer d≥2. Write $b=d\,2^d$, $Q=d+b$ and let P be the least power of two ≥16b. Here the number P has no argument, unlike the parent pair P(z). Partition (1,X] into fixed slots
$$S_a=(X^{a/P},X^{(a+1)/P}].$$
Use d lower slots $a=P/4+2v$ for $0\le v<d$ and b upper slots $a=3P/4+2v$ for $0\le v<b$. Denote their unions by V and W respectively. These lie in $(X^{1/4},X^{3/8}]$ and $(X^{3/4},X^{7/8}]$. There is an unused slot between consecutive choices in each group.

For 0<η≤1 use the partitions
$$K=\{\log P,\ldots,\lfloor\eta\ell/4\rfloor\}.$$
The argument also works with upper endpoint $\lfloor\eta\ell/8\rfloor$. For large ℓ, K is nonempty. For each k, use $m,w,r,H_i,B_i,I_i,R_i$ from v02 §2. Each slot contains M=m/P whole bands. A root here means a member of R_i, hence a nonseed in I_i with gap strictly greater than H_i. Write D(z)=d(z)+f(z) as defined in v02 §4. In this note d without an argument is the array size. Call a root z∈R_i **low** here if $64P Q^2D(z)<m$.

For a particular k call a pair (x,y) eligible if x and y are low roots in an upper and a lower slot respectively, in bands i,j, and
$$x+c\notin U\ \text{for all integers }c\in I_j,\qquad
y+t\notin U\ \text{for all }t\in U\cap I_i.$$
In particular $g(y)>X^{1/4}$ and $g(x)>X^{3/4}\ge yX^{3/8}$. By v02 §5 every such pair has at least one alternative, all alternatives are below x and both cross differences are outside U. This uses closure of U at the tested sums.

Use three statistics, finite for each ℓ.

- $F_k$ counts eligible (x,y) at k having no regrouping at all. It is also sufficient to use the larger count of all E pairs with x∈W, y∈V, $g(y)> X^{1/4}$, $g(x)>X^{3/4}$ and no regrouping. No sum over k is needed.
- A paired array at k chooses d upper roots $x_i$ in different upper slots and d lower roots $y_j$ in different lower slots, with all $d^2$ pairs eligible. Order their parents as $(p_i,s_i)$ and $(t_j,u_j)$, allowing a different swap at each vertex. Require $p_i+t_j$ and $s_i+u_j$ in U for **every** i,j. These are two complete d by d arrays, with $2d^2$ distinct accepted labels. Distinct slots and disjoint parent pairs give distinct unordered edges, so uniqueness gives distinct labels. Let $D_k^*$ count **distinct cross-edge labels** occurring in at least one such paired array. Do not count the internal parent labels x_i,y_j in this statistic.
- Let $\nu_k$ be the maximum size of a family of paired arrays at k sharing no cross-edge labels. The arrays can share vertices. Requiring disjoint vertices instead would not support the proof below.

**Proposed finite bound.** For sufficiently large ℓ with $n\le L^2\ell$, either
$$n\ge \frac{|K| L^2}{2^{38}P^2 Q^2},\tag{G}$$
or for at least one k in K one of the following occurs:
$$F_k\ge \frac{L^4}{2^{56}P^2 m^2},\tag{N}$$
or **both**
$$D_k^*\ge\frac{L^2}{2^{29}P^2},\qquad
\nu_k\ge\frac{L^4}{2^{59} d^2 P^4 n}.\tag{R}$$

Consequently it suffices to show, **only for** $n\le L^2\ell$ and some fixed d and η, uniformly over k in K,

1. $F_k=O(L^{4-\eta})$, and
2. either $D_k^*=o(L^2)$ or $\nu_k=o(L^2/\ell)$.

Indeed $m\le L^{\eta/4}$ makes (N) at least a constant times $L^{4-\eta/2}$. The upper assumption on n makes the second bound in (R) at least a constant times $L^2/\ell$. Hence (G) would imply $A(N)\gg(\log N)^2\log\log N$ by the interpolation in v02 §6, and $\log u_n=O(\sqrt{n/\log n})$. Only the implication is proposed. Excluding even one fixed array size in these windows would meet the second condition. Alternatively, the same finite proof works on any subset of K of cardinal ≥cℓ for a constant c>0. Sufficient estimates could hold on such a common subset instead of every k.

**Still narrower version without an asymptotic rate assumption on F.** For each sufficiently large sparse ℓ, it suffices to have ≥cℓ partitions satisfying $F_k<L^4/(2^{56}P^2m^2)$ and at least one strict reverse inequality from (R) at that same k. The set of such partitions may depend on ℓ. This follows by rerunning the proof with exactly that subset of K. No claim is made that any of these estimates presently holds.

## 4. Argument for the proposed finite bound

**4a. Choose the partition.** In each of the Q slots choose r roots from each band. There are enough by v02 §3.4, since $n\le L^2\ell\le L^3$. Call a term high in degree at k if $m\le64PQ^2D(z)$, and let $N_m$ count all such terms through 2X. The geometric summation of v02 §§4–5 gives
$$\sum_{k\in K} mN_m\le128PQ^2\sum_z D(z)\le1792PQ^2n.$$
If for every k even one slot has fewer than $Z=rM/2$ low choices, the sum is ≥ $|K|m^2r/(2P)=|K|L^2/(2^{27}P)$, implying (G). Otherwise fix a k where **each** slot contains ≥Z of the chosen low terms. Keep these pools fixed. Each band still contributes at most r choices. This step uses the full degree budget once.

**4b. Count tuples.** Choose one root uniformly and independently from each slot's pool. This is finite counting on the product of those pools. For a root z in band i, mark each other band in which a possible addend from U gives a member of U when added to z. Also mark every earlier band containing any positive integer c such that z+c belongs to U. The first count is at most d(z), and the second at most f(z) by $c\le H_i<g(z)$ and alignment of dyadic intervals. For two different slots the conditional chance of marking the other's chosen band is bounded by
$$\frac{m}{64PQ^2}\frac rZ=\frac{1}{32 Q^2}.$$
Consequently fewer than 1/32 of all tuples have any such marked ordered pair. For unmarked tuples every upper-lower pair is eligible, simultaneously.

If (N) fails, the probability of choosing any eligible upper-lower pair with no regrouping is ≤$F_k/Z^2<1/4$. Here each pair specifies its slots uniquely and $Z^2/4=L^4/(2^{56}P^2m^2)$. More than half the tuples therefore have all upper-lower pairs eligible and regroupable.

**4c. Synchronize the two edges.** In each successful tuple order all parent pairs initially by size. Choose one working regrouping for each upper-lower pair. For each of the b upper roots record d bits, one per lower root, specifying which lower parent its smaller parent meets in the chosen matching. There are only $2^d$ strings, hence at least d upper roots have identical strings. Order each lower pair according to this common string. These d rows and the d columns form a paired array. A different swap at every cell would have been too weak. The argument forces one common choice per column.

**4d. Count distinct edges and deletion cost.** For an upper-lower **band** pair i,j, use $e_{ij}$ for the number of edges between the two bands and $a_{ij}$ for the number of these edges belonging to some paired array at k. All these counts are for this one partition. Disjoint endpoint bands and unique sum labels give $\sum e_{ij}\le n-2$ and $\sum a_{ij}=D_k^*$.

Every successful tuple contains at least one cell whose chosen matching consists of two array edges. The number of possible pairs (x,y) in bands i,j of this kind is at most
$$\min(r^2,\tbinom{a_{ij}}{2})\le r a_{ij}.$$
The first bound uses the pool sizes and the second uses the injection in §2. Each root pair is sampled with probability ≤$1/Z^2$. The union bound gives $1/2\le rD_k^*/Z^2$, which is the first bound of (R).

Let H be any set of cross edges intersecting every paired array at k, with $h_{ij}$ of them in band pair i,j. Every successful tuple has a cell whose matched pair of edges includes an edge from H. The corresponding number of possible root pairs in i,j is at most
$$\min(r^2,h_{ij}e_{ij})\le r\sqrt{h_{ij}e_{ij}}.$$
Summing and applying Cauchy–Schwarz gives
$$1/2\le r\sqrt{|H|n}/Z^2,\qquad
 |H|n\ge L^4/(2^{58}P^4).$$
The union of the cross edges in a maximum edge-disjoint family is such an H, since any missed array could be appended. Its size is $2d^2\nu_k$. This proves the second proposed bound in (R). No independence of different cells is used.

## 5. A test set showing the limitation of the graph argument

The following construction is **not the Ulam sequence**. It is an exploratory countermodel only for arguments that use the ratio, unique parents of members, and closure on the selected two-summand rectangles. It is not a counterexample to the full implication with the greedy recursion.

Let $F_0=1,\ F_1=2,\ F_{j+2}=F_{j+1}+F_j$ in this section only. Call $h_i=F_{10i}$ for i≥1 the selected terms. Define
$$M_0=\{F_j:j\ge0\}\ \cup\ \{h_i+h_l:1\le l<i\}.$$
These symbols are local to §5. In particular $F_j$ here is not the exception count of §3. The inequalities $3/2\le F_{j+1}/F_j\le2$ follow by induction, and $32F_j\le F_{j+10}\le1024F_j$ follows by doubling every two steps and the upper ratio. A member with largest component $F_j$ is in $[F_j,33F_j/32]$, a range disjoint from the next. The consecutive ratio in $M_0$ is ≤2 because the sequence contains every $F_j$. There are $O(L^2)$ members through 2X, since $F_{j+2}\ge2F_j$ implies only $O(L)$ possible indices. There are also Ω(L²) pairs through 2X by the upper ratio and the distinctness of the rows and their members.

**5a. Every accepted nonseed has exactly one pair.** For $F_j$, j≥2, two smaller terms with largest components at most $F_{j-2}$ have sum at most $(66/32)F_{j-2}<F_j$, since $F_j\ge(5/2)F_{j-2}$. Thus one largest component must be $F_{j-1}$. If the summand equals that component the other must be $F_{j-2}$. Otherwise the summand is $F_{j-1}+h_l$ and $0<h_l\le F_{j-1}/32\le F_{j-2}/16$. The required partner is strictly below $F_{j-2}$ but at least $15F_{j-2}/16$, impossible because every lower row ends by $(33/32)(2/3)F_{j-2}$. The case of an extra component here only occurs for j≥11.

For a pair output $F_j+h_l$ with $F_j=h_i$, a summand led by $F_j$ either supplies the intended pair or leaves $h_l-h_t$ for an earlier selected $h_t<h_l$. That difference is at least $31h_l/32$ and strictly below $h_l$, again in a missing interval. With both leading components below $F_j$, at least one must be $F_{j-1}$ by the same upper estimate. That row is a singleton. The required partner $F_{j-2}+h_l$ is strictly between $F_{j-2}$ and $F_{j-1}$, since $h_l\le F_j/32<F_{j-3}$ by the upper ratio. The $F_{j-2}$ row is also a singleton. This proves the proposed accepted-pair property. It also shows no pair output ever serves as a parent of another accepted member. Global closure fails already at 4=1+3.

**5b. Many eligible roots.** In each band $(H_i,B_i]$ in the chosen slots take all sums of two distinct selected terms from $[2H_i,B_i/4]$. There are at least $(w-3)/10-1$ selected terms in that interval once w is large, by the upper ratio 1024 between successive selected terms and the width $2^{w-3}$. Thus the number of roots exceeds r for all sufficiently large w. For such a root z with smaller component h the previous gap lies in $[31h/32,h]$ by comparing earlier members of the same row, including its initial singleton. It exceeds $H_i$. The next gap is larger than h, either within the row or at the next recurrence term. Hence f(z)=0 in the distance count of v02 and d(z)=0 by 5a. These roots are low at every applicable partition.

For an upper and lower such root x,y, there is no x+c with $0<c\le H_i$. Nor does y+v belong to the set for any v in the upper band. To see the latter, write v=$F_j+e$ with e zero or a smaller selected term. For large L, $y\le X^{3/8}$ and $v>X^{3/4}$, so v+y is strictly below $F_{j+1}$, using $v\le33F_j/32$. To remain in that row e+y would have to be a selected term. For e=0 this contradicts the form of y. If $e+y=h_k$ with e selected, then $31h_k/32\le y<h_k$, impossible by the same gap below $h_k$. This verifies eligibility directly.

Both regroupings always work, because all sums of distinct selected terms are members. Thus the represented missing sums in these rectangles have alternatives as required by the recursion there. Every pair of these two-component roots from chosen upper and lower slots extends to paired arrays by independent selection of the other rows and columns. In particular Ω(L²) different cross labels occur, even just between two fixed slots. Indeed each slot contains M bands each offering Ω(w) selected terms usable as one endpoint of a root, and $Mw=L/P$. Moreover pairs with no regrouping have at least one singleton recurrence input, because pair outputs with parents in disjoint bands have both regroupings. Hence the analogue of the exception count in §3 is at most $O(L^3)$, counting even the omitted unique sums if eligible. This estimate concerns the eligibility definition before any deduction from global closure.

The model even supplies Ω(L²) arrays with disjoint cross labels. Fix d of the upper slots and all d lower slots. In each band, group the selected terms of the indicated interior interval into disjoint pairs, discarding at most one. Across the M bands this gives Ω(L) roots with mutually disjoint parent pairs per slot for fixed d. Number these roots from 1 to a common lower bound J of order L. For each of the J² choices of an upper number and a lower number, take that upper number in every upper slot and that lower number in every lower slot. Use the same parent order throughout. Two different choices differ on at least one side, where their endpoints are disjoint, so they cannot share an edge. Uniqueness turns this into disjointness of cross labels.

**What this test shows.** Even a graph whose edges really are sums of integers, with seeds, consecutive ratio bound and the full unique-parent rule for members, can support the very dense arrays needed in (R). The model need not satisfy the missing-term rule away from the tested pairs. An approach that rules out (R) for U must make further use of that rule or other information specific to U. Simply multiplying the number of successful pairs by two ignores extensive edge reuse. I have not established either of the sufficient bounds for the true sequence.

[Working record and proposed Lean targets](FollowupLog.md). No verification status carries over from other project work.


