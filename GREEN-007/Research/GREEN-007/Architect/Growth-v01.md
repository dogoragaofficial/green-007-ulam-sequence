# A necessary pattern for sparse growth in U(1,2)

**Exploratory, unverified.** GREEN-007, Proof Architect (AI), working note 0.1, 17 December 2026, Europe/Stockholm. Prepared for the Mathematics Team Lead. No approved target, Lean check, reproduction, human review or claim of priority. All mathematical assertions below are proposals for audit. This is an interim report, not a finished contribution.

**Takeaway.** If the counting function stays within a constant times the square of the logarithm along a subsequence, I get arbitrarily many ordered intervals, each containing quadratically many separated terms on the logarithmic scale. For every choice of one marked term in each of two intervals, their sum must have a second representation entirely inside the higher interval, below the larger term. Neither parent of the larger term can be reused. All four differences across the two representations must lie outside U. The same constraint holds simultaneously across large Cartesian products of terms. I do not have a contradiction to this pattern.

## 1. Scope and prior work

Use the strictly increasing reading of [Green7, p. 5, Problem 7] recorded in [the brief](../Research.md). Let U be U(1,2), with seeds 1,2 and A(X) its count through X inclusive. An unordered pair is always two **distinct** positive elements. The pair a < b with a+b=z for z in U above 2 is called its parent pair. Write g(z) for z minus its immediate predecessor, or set g(1)=0. All logarithms in the argument are base 2.

[CS25, Theorem 1] gave an exponential upper estimate for the nth term. [K26, Theorem 1.1] gives exp(O(sqrt n)), hence A(X) ≫ log² X. Its two inputs are the ratio bound 2 and closure under uniquely represented sums. The two-bit example on p. 1 explains why those two inputs alone cannot change that order. [S26, abstract and §1] distinguishes the original density problem from experimental growth regimes in other initial sets. This note uses no phase model.

The count of separated terms in §3 adapts [K26, Proposition 2.1 and §3] to a prescribed minimum additive gap. The other ingredient counts the shifts u+t in U with t in U exactly, using the **upper** bound on representations of members. Existence of a parent pair for every nonseed matters for the interpretation of the excluded parents, and gives equality in that count. Section 5 also needs the **lower** bound of two representations for excluded sums already represented once. The result sought is about a necessary pattern beyond the two-input example. It does not improve the order of growth unconditionally. See [Sources](Sources-v01.md).

## 2. Proposed finite alternative

Let ℓ≥32 be an integer, L=2^ℓ, X=2^L and n=A(2X). Choose an integer q≥2. Let K be any **nonempty** subset of integer k with 16q≤2^k and 2k≤ℓ, and put h=|K|. For a chosen k set

- m=2^k, w=L/m, r=w²/2^26, all integers,
- H_i=2^(iw), B_i=2^((i+1)w), I_i=(H_i,B_i] for 0≤i<m,
- R_i={z in U∩I_i with z>2 and g(z)>H_i}.

The following alternatives are inclusive.

**A.** n ≥ h L² /(2^38 q).

**B.** For some k in K there are q distinct indices i, each with a subset T_i of R_i of size ≥ r/8. For any two chosen indices j<i, x in T_i and y in T_j, all of the following hold.

1. For every t in U∩I_i, y+t is absent from U. For every t in U∩I_j, x+t is absent from U. In fact x+c is absent for **every integer** c in I_j, whether or not c belongs to U.
2. x+y is absent. It has at least one representation a+b other than y+x. **Every** such alternative satisfies
   $$H_i<a<b<x,\qquad x-a=x+y-a-y=b-y\notin U,\quad x-b=a-y\notin U.$$
   Thus both positive cross differences are outside U. The four absolute differences give these two values twice.
3. If x=p+s is the unique parent pair, then p and s are in I_i and neither is in {a,b}. Both parents of y are in I_j as well.
4. Across all pairs of distinct chosen bands with the upper argument listed first, the values x+y are pairwise distinct. Consequently at least $\binom q2(r/8)^2$ different alternative unordered pairs are needed.

Quantifiers matter. The chosen sets work for **all** the listed pairs at once. There is no assumption of independence, small energy, bounded gaps or periodic behavior.

## 3. Counting large gaps inside a prescribed interval

**3.1 Basic rules.** After a prefix of at least two terms the largest two give the unique largest restricted sum. Thus the next term exists, is at most twice the last, and the increasing sequence is unbounded. For any z>2, all summands of z are below z. When the recursion passes z, the representations of z are therefore final. The greedy rule yields membership if and only if there is exactly one unordered representation. In particular a represented missing positive integer has a second pair. These observations need a formal proof for the actual recursive definition.

**3.2 Cover accounting.** For a nonempty finite set D of reals let P(t) be the least number of half-open intervals of length t covering D. Use a minimum cover by intervals starting at the first uncovered point, from left to right. This is optimal by moving the first interval's left endpoint to the least point and inducting on the remainder. For integers b≥1,

$$\sum_{j\in\mathbb Z} (P(2^j)-P(2^{j+b})) = b(|D|-1).$$

At sufficiently small scales each point needs its own interval, and at sufficiently large scales one suffices. The sum is finite after removing zero terms.

Use a graph on the P(s) intervals. When every edge joins two intervals whose left endpoints differ by at most T−s, the number of incident vertices is ≤3(P(s)−P(T)) for T>s. In a component of size v≥2, consecutive left endpoints in sorted order have separation ≤T−s, since a larger gap would disconnect the component. Cover its intervals in consecutive pairs with at most ceil(v/2) intervals of length T. This saves floor(v/2)≥v/3. Isolated vertices still take one each. This is the merging argument in [K26, §2.2].

**3.3 Interval estimate.** Suppose 1≤H<B≤X are integers. Write R for the number of z≤B in U above 2 with g(z)>H. I get

$$\log(B/H)\ \le\ 10+3\log n+4096\sqrt R. \tag{1}$$

Such z automatically exceed H. Split the prefix through B into consecutive components, beginning a new one after each gap >H. Every term v has a component start f(v) with 0≤v−f(v)≤nH. Apart from the first start 1 all starts are counted by R, since g(2)=1≤H. Also both parents of each counted start exceed H, since the larger parent is at most its predecessor.

Put W=64 n³ H. If B<2W the inequality follows directly. Otherwise the last term through B is >B/2 by the ratio bound. Set d=ceil(log n). For k=1,...,d let δ=2^(−k) and let S consist of ends z of gaps in [W,B] with g(z)≥δz, meaning that z itself is in that interval. Here δ≥1/(2n). They belong to the starts counted by R. Consecutive members have ratio ≥1/(1−δ), so an interval of multiplicative width 2^v contains at most 1+v/δ members for v≥0, using −log(1−δ)≥δ.

Fix x in S except its last element. Then (1+δ)x≤B. Count y in S below x. At most (k+1)/δ have y≥δx. For y<δx consider x+y.

- If x+y belongs to U take c=y. If there is a second pair with a summand above x write it as (x+c)+(y−c). In either case δy≤c≤y and x+c belongs to U. The start u=f(x+c) satisfies δy/2≤u−x≤y because nH≤δy/2. For each such u the possible y lie in [u−x,2(u−x)/δ], giving at most (k+2)/δ choices. These starts lie in (x,(1+δ)x), disjoint for the different x.
- Otherwise there is a second pair a+b=x+y with both below x. Since they are at most (1−δ)x, both exceed δx. Set F_x equal to the starts counted by R in (δx/2,x), and D=F_x ∪ {x−u : u in F_x}. Both f(a),f(b) are in F_x. Each such y has an approximation from D−D,
  $$y-2nH\le f(a)+f(b)-x\le y.$$
  If F_x is empty this case contributes zero.

For the second case bin y in [J,2J), J=2^j. Use s=δJ/8 and T=4J. For occupied bins J>W/2, so 2nH≤δJ/8. In the minimum cover of D by intervals of length s the two points f(a), x−f(b) are in distinct intervals. Join those intervals. Their left endpoints differ by ≤2J+s≤T−s. A fixed unordered edge accommodates at most one y since its positive differences vary by at most 2s and 2s+2nH<δJ, the minimum spacing of the y's. For e_j such y the incident vertex count is ≥sqrt(e_j), while e_j≤2/δ. Thus

$$e_j\le 3\sqrt{2/\delta}\,(P(s)-P(T)).$$

Sum over j using §3.2 with b=k+5, since T/s=2^(k+5). This gives ≤9(k+5)δ^(−1/2)|F_x|. Each start u appears in at most (k+2)/δ sets F_x, by counting x in (u,2u/δ).

Now let M=|S|. Summing over x except the last, using M≤R for the y≥δx contribution, gives for M≥2

$$\binom{M-1}{2}\le\left((2k+3)/\delta+9(k+5)(k+2)\delta^{-3/2}\right)R
\le12(k+5)^2\delta^{-3/2}R.$$

For M≥4 the left side is ≥M²/8. For M≤3 use M≤R and handle R=0 separately. In all cases M≤10(k+5)δ^(−3/4) sqrt R.

Finally sum the base-two log ratios of consecutive terms ending at z≥W through B. They telescope to at least log(B/W)−1. For t=g(z)/z≤1/2 the log ratio is ≤3t. Terms with t<2^(−d) contribute at most 3 in total, and δ≤t<2δ contributes at most 6δ per term. Hence

$$\log(B/W)-1\le 3+60\sqrt R\sum_{k\ge1}(k+5)2^{-k/4}\le3+4096\sqrt R.$$

For the last estimate replace 2^(−1/4) by 17/20 and sum the two geometric series. This proves the proposed (1) on paper.

**3.4 Application.** If n>L³, A in §2 already holds since h≤ℓ≤L. Otherwise log n≤3ℓ. In each band w≥2^(ℓ/2)≥20+18ℓ for ℓ≥32 (check the base and multiply by sqrt 2 at each increment). Equation (1) therefore gives |R_i|≥(w/8192)²=r. The threshold H_i is fixed by the band, not by guessing a typical gap.

## 4. Two counts for the same term at all partitions

Use V=U∩[1,2X], of size n. For z in V define

- d(z) equal to the number of t in V different from z with z+t in V,
- f(z) equal to the number of integers j≥0 admitting a c with $2^j<c\le2^{j+1}$, $c<g(z)$ and $z+c\in V$,
- D(z)=d(z)+f(z). This capital D is a degree count, separate from the cover set in §3 and the project density question.

Counting ordered parent pairs gives **exactly** $\sum_{z\in V}d(z)=2(n-2)$. This is the use of unique representation for accepted terms. Without the upper bound on representations this identity is unavailable. The proof below would also work with a uniform linear bound for this sum after changing constants, provided that the unique-parent conclusions are removed or separately guaranteed.

For f, take a fixed J=2^j and one witness c for each eligible z. If z<z' are eligible then z'−z≥g(z')>J. Cover V with P(J/4) intervals as in §3.2 and join the intervals of z and z+c. The z's occupy distinct incident intervals, and each edge has left-endpoint distance ≤2J+J/4≤4J−J/4. The number of eligible z is at most 3(P(J/4)−P(4J)). Sum these differences with shift 4 to obtain $\sum f(z)\le12(n-1)$. In particular

$$\sum_{z\in V} D(z)\le14n. \tag{2}$$

## 5. Selecting the bands and forcing the old representations

For each k in K take any r elements of R_i in every band, independently for that partition. Call a selected z high if $64 q D(z)\ge m$, low otherwise. Let $N_m$ be the count of **all** high elements of V at this threshold. For fixed z the sum of all eligible powers m≤64q D(z) is at most 128q D(z). Thus

$$\sum_{k\in K} m N_m\le128q\sum D(z)\le1792qn.$$

If at least mr/2 of the chosen terms are high for every partition then the left side is ≥ h L²/2^27, proving A since 1792≤2^11. Reuse of the same high term at many partitions is already included.

Otherwise fix a partition with more than mr/2 low terms. There are b≥m/3 bands containing at least r/4 low terms each, because otherwise the total would be at most br+(m−b)r/4≤mr/2. For a low z in band i mark the following **other** bands j.

- Mark j if z+t belongs to U for any t belonging to U∩I_j. The sum is ≤2X and the arguments differ, so at most d(z) such bands occur.
- For j<i also mark j if z+c belongs to U for any integer c in I_j. Here c≤H_i<g(z). Since each band is a union of disjoint dyadic intervals of the form used for f, this adds at most f(z) bands.

The total is <m/(64q). Choose uniformly 2q of the b bands. Conditional on the inclusion of i, the proportion of choices also including a band marked by z is at most

$$\frac{(2q-1)m}{64q(b-1)}\le1/8,$$

since b−1≥m/4. This is just counting subsets containing two given indices, followed by a union bound. Reject z if any marked band is included. Conditional on including i the mean number rejected in that band is ≤1/8 of its low terms, so at most 1/4 of these choices lose more than half the low terms in i. The expected number of included bands retaining at least half is at least 3(2q)/4≥q. Keep q such bands from a qualifying choice. Their surviving sets T_i have at least r/8 elements and satisfy §2 B.1.

For x in T_i, y in T_j, j<i, we have y≤H_i<g(x), and x+y is represented and missing. An alternative cannot use x by cancellation. If it has a term x+c above x the other is y−c in U, so c≥g(y)>H_j and c<y≤B_j. This contradicts B.1. Both terms a<b are below x and hence at most x−g(x). Consequently a=x+y−b≥y+g(x)>H_i. Both x−a and x−b also belong to I_i as integers. If either belonged to U, adding y would produce b or a in U, contrary to B.1. As x has exactly one parent pair, reusing either parent would make one of those differences the other parent. This proves B.2–3. Finally x<x' for two upper terms implies x+y≤x<x'+y' **only if y=0**, so the required comparison must instead use the gap at x'. In fact x'−x≥g(x')>H_{i'} and H_{i'}≥H_i≥y. Thus x+y<x'<x'+y'. Equal upper terms give distinct sums for distinct lower terms. This proves B.4.

## 6. Consequences to test and the missing step

Put E(X) equal to the number of pairs of nonseed U terms x>y through X such that g(x)>y, x+y is missing, it has at least one alternative unordered pair a<b, and **every** alternative satisfies b<x and x−a,x−b outside U. The definition of alternative excludes the original pair. It does not impose a new empirical hypothesis on U.

- For any fixed C>0 and q≥2, along any unbounded sequence of the specified X with n≤C L², take K to consist of the first $\lfloor 2^{38}q C\rfloor+1$ admissible k, once ℓ is large enough. A is impossible. The largest k is bounded in terms of C,q alone. B therefore gives q bands with sets of size ≥c(C,q)L² and E(X)≥c'(C,q)L⁴, where one may take $c=2^{-29-2\max K}$ and $c'=\binom q2 c^2$.
- Thus an estimate E(X)=o(L⁴) would imply A(2X)/L² tends to infinity along these X. More quantitatively, suppose E(X)=O(L^(4−η)) for fixed 0<η≤1. Set q=2 and take k from 5 through floor(ηℓ/8). For large ℓ alternative B gives $E(X)\ge2^{-58}L^{4-\eta/2}$, impossible under that hypothesis. Hence $A(2X)\gg_\eta L^2\log L$. Monotonicity passes both conclusions to all large N by taking $2X\le N<2X^2$ at consecutive ℓ. For the power saving case inversion gives $\log u_n=O_\eta(\sqrt{n/\log n})$ for sufficiently large n, since $t^2\log t$ is increasing for t≥1 and its value at $t=C'\sqrt{n/\log n}$ exceeds any prescribed constant times n for C' large and n sufficiently large. Constants and onset may depend on the assumed bound. **These growth improvements are conditional.**
- A weaker target suffices. Exclude B for one fixed q uniformly in all sufficiently large admissible partitions. Then A with the full K gives the same log-log improvement. Even an exclusion for q and a band-size fraction depending on C that works for the first $\lfloor 2^{38}q C\rfloor+1$ admissible k with the sizes in B would rule out that C. Any such exclusion needs proof.

**Why the count stops.** The new pattern is a constraint on positions and unique parents. It does not by itself give many *different terms* from the many different pairs. A band with s terms has up to s(s−1)/2 unordered pairs. If x=p+s and y=t+u, the regrouping (p+t)+(s+u) may still supply a pair in the higher interval even when neither p+y nor s+y is present. The selection argument does not rule out such regroupings or unrelated coincidences. No upper estimate on E(X) of the stated strength has been obtained.

**Check against the two-bit model.** In the set of positive integers with at most two nonzero binary digits [K26, p. 1], a term $2^a+2^b$ with $a>b\ge1$ has two distinct representations, one by the powers, the other by $2^{b-1}$ and $2^a+2^{b-1}$. For b=0 there is a gap of at most 1 just before the term. In a band (2^v,2^(v+w)] with v≥0 this leaves at most w powers as candidates for *uniquely represented* starts. This cannot supply the required quadratic-size sets when w>2^29. This comparison concerns B **including uniqueness**. No assertion is made that the unadorned exception count E is small in that example.

## 7. Other routes screened

- Trying to charge one new translate x+y per pair of gap ends reproduces a quadratic count. A single translated parent can already block many sums. Ignoring excluded sums with two old representations invalidates that argument.
- Translating a term and its two parents by a common small addend would create competing representations of the translated term. This gives neighborhood exclusions but allows concentration at a few parents. The degree thresholds in §5 avoid counting the same popular summand independently at every partition.
- Reflecting a prefix about a term p before a jump to z converts the absence of terms in (p,z) to the absence of unique restricted sums of deficits p−u in (2p−z,p). The zero deficit then supplies a trivial pair for each nonzero deficit in that interval. This did not control the old-pair case in §5.
- The first version of the band argument counted only d(z), leaving competing pairs above x with shifts outside U. Adding the distinct occupied distance scales f(z) removes that entire case. No random model or numerical experiment was used. The selection in §5 is finite double counting.

See [proposed declaration map](Targets-v01.md) for precise obligations. All proof steps and constants remain subject to independent check, including the translation of the original recursion. No density or Fourier question is settled.
