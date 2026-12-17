# Two ends of a skipped interval

**Exploratory and unverified.** GREEN-007 / GapForcing01, 17 December 2026, Proof Architect (AI). One focused pass. All estimates, finite checks, examples and counterchecks below are proposals pending formalization and independent review. There is no density or priority claim.

**Finding to audit.** Reflect one summand about the left endpoint and the other about the right endpoint. The resulting **ordered pair** can never be reused, even by a different gap. For t≥114 the argument below gives at least two such pairs of missing values per counted gap. At t=128 the proposed lower bounds sharpen to 28, 13 and 2 according to how many exceptional summands the endpoints share. This controls multiplicity for pairs. It does not give the needed bound for individual values or enough control on the number of long gaps.

## 1. Conventions

Use the exact [GapDefs](../../Lead/Gap02/Proof/GapDefs.lean), [greedy definitions](../../Lead/Gap02/Proof/Green007.lean) and [Study 02, pp. 1–4](../../Lead/Gap02/Paper/Paper.typ). Write U for U(1,2), A(t) for its count through t. Fix integers X,n≥0 and t≥1. For each slot $0\le m<n$ put $p=u_{m+2}$, $z=u_{m+3}$, $g=z-p$. Keep $X\le z<2X$ and $t<g$. Call this set of slots G and write H=|G|. The left endpoint may be below X. If G is empty all sums below vanish.

Each z has a unique pair of distinct parents a<b, and $t<g\le a<b\le p$ by Study 02 part 1. Thus p is also a nonseed here. For any nonseed e let
$$S_e=\{\text{its two parents}\}\ \cup\ \{e/2:\ e\ \text{even and }e/2\in U\}.$$
For $u\in U,\ u<e$, the exact test is $e-u\in U$ if and only if $u\in S_e$. The half is essential because the recursion ignores equal summands.

For each $v\in V=U\cap[1,t]$, the integer $p+v$ lies in the skipped interval. It has at least one pair $c<d$ other than $(v,p)$. Indeed $(v,p)$ is legal and a unique representation would have forced selection before z. No summand can exceed p and a pair using p must be the original one. Consequently
$$v<c<d<p,\qquad c+d=p+v.$$
Call these alternatives. Let $R_{m,v}$ be their number and $B=\sum_{m\in G,v\in V}R_{m,v}$. Each alternative pair occurs once globally because its sum specifies the open gap and then v. In particular $B\ge H A(t)$. For any fixed summand u, the other summands in alternatives using u are globally distinct, even across gaps. This gives a degree bound of at most $A(2X-1)-1$ per fixed u when there is at least one gap.

## 2. Upward shifts alone

Put $h=g-v>0$. The proposed shifts are
$$c+h=z-d,\qquad d+h=z-c.$$
The first survives in U precisely for $d\in S_z$ and the second for $c\in S_z$. If $d=a$ or b, translating c restores the other parent. If $d=z/2\in U$, translating c gives d itself. The analogous statement holds for c, except $c<z/2$ excludes that diagonal. An unchanged parent has to be strictly below p to be usable. In particular b=p never works.

Both survive exactly when $\{c,d\}=\{a,z/2\}$ with the half in U and the pair legal for that row. Indeed the two parents sum to z and the larger parent plus the half exceeds z. This exceptional row would have $v=g-(b-a)/2$ and there is at most one such edge per gap, across all probes. Thus at least $B-H$ alternatives give one or more missing upward shifts. In a single row the alternatives are a matching, since fixing one summand determines the other. At least $(R_{m,v}-3)_+$ alternatives have **both** upward shifts missing. One cannot charge each individual missing integer only once. The finite check in §6 shows why.

## 3. Mixed reflections and their exact cost

Use both orientations $(u,w)=(c,d),(d,c)$ and form
$$ (x,y)=(p-u,\ z-w)=(w-v,\ u+h). $$
Both entries are positive and smaller than 2X. They are both missing exactly if $u\notin S_p$ and $w\notin S_z$. Call this a good orientation. Its sum
$$x+y=z-v\ \in (p,z)$$
is also missing. Crucially, a given **ordered** pair (x,y) specifies its unique open gap, then $v=z-x-y,\ u=p-x,\ w=z-y$. No multiplicity factor is paid, including when many endpoints use 339. Distinct slots have disjoint windows even when restricted to a prefix. Equal output coordinates are allowed. The input pair is always distinct. Do not divide by two on forgetting orientation.

Write Q for the number of good orientations over all rows. At most $|S_p|+|S_z|\le6$ orientations per row are lost, since each specified u or w determines the other. Hence
$$\sum_{m,v}(2R_{m,v}-|S_p|-|S_z|)_+\ \le Q\ \le 2B.$$
In particular $2B\le Q+6H A(t)$. For an exact row count subtract one for each orientation satisfying $u\in S_p$ or $w\in S_z$, counting overlaps just once.

For a concrete upper bound define the following sets of positive missing integers below 2X.

- $D_t$ consists of x such that $x+v\in U$ below 2X for some $v\in V$.
- $C$ consists of y such that $y-h\in U$ for some integer $h>0$.

Then
$$ Q\le \#\{(x,y)\in D_t\times C: x+y<2X,\ x+y\notin U\}\le |D_t|\,|C|. \tag{1}$$
One may restrict the sum to $X-t\le x+y<2X$. On a shell $t<g\le2t$ one may further restrict $1\le h<2t$ in C. No such restriction is used for the cumulative H. Even without counting pairs, fixing x in any set of good orientations gives distinct y's and conversely. This is a capacity estimate for the actual forbidden values with their second coordinate retained.

## 4. Even rows with only one alternative

Put $J=S_p\cap S_z$. It has at most two elements. If three were shared the two triples of special summands would be equal, yet their extremes would sum to p and z respectively. An edge loses **both** orientations precisely when
$$\{c,d\}\subseteq S_p,\quad\text{or}\quad \{c,d\}\subseteq S_z,\quad\text{or}\quad \{c,d\}\cap J\ne\varnothing.$$
This follows by expanding the two failed tests of §3. Since $c+d>p$, the first case requires the half of p together with the larger parent of p. There is at most one such row. The second case is the right-end exception in §2.

If J has size two, both same-end exceptions already use a member of J, since each special set has size at most three. If J has size one, at most **one** same-end exception can avoid J. In fact if the left exception avoids the common element, that element must be the smaller parent of p. It lies below $z/2$, so is also the smaller parent of z. Every right exception then uses it. If there is no left exception avoiding J the bound is immediate.

For each $e\in J$ put $r_e=p-e\in U$ and $T_r(V)=\{v\in V:r+v\in U\}$. An edge containing e requires the other summand to be $r_e+v$. Therefore the number of rows of this gap admitting **some** good orientation is at least
$$\left(|V|-\left|\bigcup_{e\in J}T_{r_e}(V)\right|-(2-|J|)\right)_+.\tag{2}$$
We can replace V throughout (2) by any subset of the probes. The bound is conservative because translated sums need not yield legal distinct alternatives. It counts guaranteed rows, not their full multiplicity.

**Translation restriction.** If $r>\max W$ and $v<w$ in $W\subset U$ have $w-v\in U$, then $T_r(W)$ cannot contain both. Otherwise $r+w$ is an accepted term with two different legal pairs, $(r,w)$ and $(r+v,w-v)$, in unordered notation. The inequalities exclude diagonal and swapped pairs. Thus each large r covers an independent set in the graph on W joining vertices with positive difference in U.

**Two guaranteed rows.** For $t\ge114$ take
$$K=\{1,2,3,4,6,8\},\qquad W=K\cup\{47,48,53,57\}.$$
These probes belong to U. The finite facts used here can be checked by the value recursion. Through 59 the members are $1,2,3,4,6,8,11,13,16,18,26,28,36,38,47,48,53,57$. [boundary.json](boundary.json) records the distinct-pair counts of each integer 3 through 59, generated by [boundary.py](boundary.py), not a Lean certificate.

For r>8 at most two elements of K are covered, since $\{1,2,3\}$ and $\{4,6,8\}$ are disjoint triangles. For smaller r the direct list is

| r | $T_r(K)$ |
|---|---|
| 1 | 1, 2, 3 |
| 2 | 1, 2, 4, 6 |
| 3 | 1, 3, 8 |
| 4 | 2, 4 |
| 6 | 2 |
| 8 | 3, 8 |

If J is empty, the six probes in K leave at least four good rows. If J has one element, at least two rows remain after the extra one-row loss, except potentially r=2. For r=2 all four extra probes are uncovered since 49, 50, 55 and 59 are missing.

If J has two elements, at most one $r_e$ can be ≤57. Indeed e↦p−e permutes $S_p$, and p>t≥114 leaves at most its smaller parent at or below 57. If both $r_e>8$, at least two probes in K survive. For the one small r, the cases 4,6,8 leave at least four probes before a second translation, which covers at most two of K. For r=1 the remaining triangle is $\{4,6,8\}$ and for r=3 it is $\{2,4,6\}$. For r=2 use $\{47,48\}$ and $\{53,57\}$, uncovered pairs with differences 1 and 4. The other translate has parameter above 57 and covers at most one from each pair. With two common elements there is no further same-end loss. This gives two good rows per gap in all cases.

**Sharpening through 128.** For $t\ge128$ use all 30 probes through 128. If there is no common element (2) gives 28. With one common element, a translate with r≤128 covers at most 9 of the 30, by the finite recursion through 256 and the table in boundary.json. For larger r at most 16 are covered, since the following 14 disjoint pairs have differences in U and each loses at least one endpoint:
$$(1,48),(57,126),(106,114),(99,102),(28,97),(26,62),(13,82),$$
$$(18,87),(36,38),(11,47),(53,69),(3,72),(8,16),(2,4).$$
The one additional possible row loss gives 13. With two common elements use the preceding two-row argument. If $H_i$ counts gaps having $|J|=i$, then
$$28H_0+13H_1+2H_2\ \le Q \qquad (t\ge128).\tag{3}$$
This part has an explicit finite prefix obligation as well as a general counting proof. The counts for $r\le128$ are not an asymptotic assumption.

## 5. What this does and does not buy

Equations (1)–(3) involve no density assumption. Even two good orientations per long gap cannot establish Study 02's Direct estimate. Ordered pairs of holes can have quadratic capacity, whereas disjointness of the original gaps alone already gives $(H-1)(t+1)<X$ for H positive. The lower bound (3) does not gain a power of t. Summing a fixed bound on one-coordinate multiplicity without proof would be invalid. A substantial missing step is a subquadratic, localized capacity estimate together with enough guaranteed witnesses per gap, or an independently justified way to charge one coordinate with a useful bound. Neither Direct nor Budget is proved here.

## 6. Finite diagnostic

Post hoc, exploratory only. For $12\le j\le25$, $X=2^j$, $t=128$, all qualifying endpoints in [X,2X) were taken from the extended Study 02 table. The program counts **all** alternatives, not only the first found. For each row the bit intersection computes all $v<c<(p+v)/2$ with both c and $p+v-c$ present. Special summands suffice to compute the failed orientations without writing out billions of edges.

| Scope | Gaps | Rows | Alternatives | Good ordered pairs | Rows with no alternative giving two upward holes |
|---|---:|---:|---:|---:|---:|
| All tested blocks | 7,591 | 227,730 | 34,268,631,163 | 68,537,132,845 | 109 |
| Smaller parent 339 | 2,340 | 70,200 | 10,487,967,774 | 20,975,895,284 | 11 |
| Last block only | 3,740 | 112,200 | 25,550,314,137 | 51,100,564,682 | 58 |

These are nested or overlapping groups. Do not add them. The 339 count in the last block was 1,152. Across all blocks there were 3,299 rows with exactly one alternative. No entire tested row lacked a good orientation. There were 559 individual alternatives with neither orientation good, all through common special summands. These observations cannot remove the theoretical exceptions.

**Counterchecks.**

- $p=4,z=6,v=1$ gives the sole alternative $2+3$. Its right shifts hit 3 and 4. The first is a diagonal and the second restores a parent. Neither mixed orientation is good. This is outside the large threshold.
- $p=217353,z=217482,v=2$ has the sole alternative $339+217016$. The right shift of the larger summand restores 217143. The shift of 339 gives 466, missing. The all-rows two-upward-holes assertion fails even in the 339 subset.
- $p=37562,z=37699,v=3$ has an alternative $72+37493$. The summand 37493 is common to both parent pairs. Neither mixed orientation of that particular edge works. Other edges can work in the same row.
- Choose the smallest c in each tested row only for this reuse diagnostic. Among its two upward shifts keep the missing ones. The value 168 occurred 14,267 times, including 11,040 times on the 339 subset. Even the same source and shift (3,143) occurred 1,322 times. This disproves injectivity for that selection. It does not disprove a better selection or prove unbounded multiplicity.

See [record, commands, limitations and proposed Lean targets](Record.md), [aggregate data](audit.json) and [finite probe checks](boundary.json). No calculation in this report has a Lean certificate.
