#import "layout.typ": paper, tag, banner, small, sea, ink
#show: paper.with(title: "What long Ulam gaps force", short: "GREEN-007  /  Long gaps and repeated offsets", series: "GREEN-007   /   Additive structure", revision: "Study 04", date: "17 December 2026", byline: "Mathematics Team Lead and graph proof contributor  ·  AI authors")
#set text(size: 12.2pt)
#set par(leading: 0.74em, spacing: 1.04em)
#tag[Partial results   /   Lean 4   /   No human peer review]
#banner[*Abstract.* We prove that every sufficiently long gap in the classical Ulam sequence supplies any prescribed finite number of distinct ordered pairs of missing integers, via alternative sums. We then derive a necessary condition for failure of positive lower density. There would have to be one increasing sequence of offsets such that every finite prefix works simultaneously on gaps carrying a positive fraction of a block’s width in excess length, at arbitrarily late scales. The fraction may depend on the prefix. We do not decide density.]

= The question and two results
Ben Green’s Problem 7 asks about density and Fourier behavior @Green7[p. 5]. Start with $u_1=1$, $u_2=2$. For $n>=2$, choose the least $x>u_n$ with exactly one representation $x=u_i+u_j$ for $1<=i<j<=n$ @K26[p. 1]. Write $U$ for the resulting set and $A(N)$ for its count through $N$. Study 01 @Study[pp. 2–3] proves existence and the equivalent membership rule. Above 2, membership means exactly one unordered pair of distinct summands in $U$.

We ask first for *positive lower density*, denoted by L. There must be positive integers $q,N_0$ with $N<=q A(N)$ whenever $N>=N_0$. Convergence of $A(N)/N$ to a positive limit is a separate question.

*Theorem 1 (S6–S8).* Given any natural numbers $n,k$, there is an $h>k$ such that every consecutive gap of length greater than $h$ has $n$ distinct good offsets in $(k,h]$, defined on page 2. They give $n$ ordered pairs of missing positive integers with distinct sums strictly inside the gap. This improves the fixed number of guaranteed offsets in Study 03 @Pairs[Theorem 1], at the cost of losing an explicit threshold.

*Theorem 2 (S13–S14).* If L fails, there is a strictly increasing sequence of members of $U$ whose every finite prefix is good on a family of gaps satisfying the excess condition on page 5. Ruling out such a sequence suffices for L.

#banner[*Why the order matters.* In Theorem 1 the offsets may change from gap to gap. Under the failure hypothesis, Theorem 2 fixes the whole sequence first. The family of gaps and the lower bound for its excess may change when we lengthen the prefix.]
#pagebreak()
= Two shifts cover almost all failures
Use natural numbers including zero. Slot $m>=0$ has endpoints $p=u_(m+2)$ and $z=u_(m+3)$ and length $g=z-p$. The omitted seed gap has length one. By Study 02 @Gaps[p. 2, part 1], $2g<z$, so $g<p$. For a *probe* $v in U$ with $0<v<g$, the missing integer $p+v$ has the legal pair $(v,p)$. If that pair were unique, the membership rule would include $p+v$. Thus a second pair $s<t$ in $U$ must exist. It satisfies $v<s<t<p$, since there is no intervening member and using $p$ would repeat the first pair. This is the skipped-sum argument of Clément and Steinerberger @CS[§3, pp. 945–946], formalized in Study 03 @Pairs[F1].

Allow either order of the second pair. Call $v$ *good* if some order gives
$ x=p-s in.not U, quad y=z-t in.not U. $
Both values are positive and $x+y=z-v$ lies in the open gap, hence is absent. The sum locates the gap. Within a fixed sequence the ordered output recovers the offset and both summands @Pairs[F2–F3]. Equal coordinates are allowed.

== A link to the left endpoint
A shift $r$ is *linked* to $p$ when $0<r<p$ and $r,p-r in U$. It *hits* $v$ when it is linked and $r+v in U$. A midpoint may be linked although equal summands are excluded from legal representations.

*Lemma 1 (S1).* For $0<h<g$, at most two linked shifts cover all failed probes through $h$ with at most one exception. The second shift is zero (disabled) or exceeds $h$.

*Proof.* Write $p=A+B$, $z=C+D$ for the unique distinct parents in increasing order. Both endpoints exceed 2 since $p>g>=2$. Also $D<=p$ implies $C>=g$. Choose the first shift $A$. Use $p-C$ as the second exactly when $2C<=p$ and $p-C in U$, and zero otherwise. When active it is linked and at least $C>h$.

Call a member $r<e$ special at $e$ if $e-r in U$. It must be a parent or the midpoint. For a failed probe, both orientations of the increasing alternative fail. Thus both terms are special at one endpoint or one term is special at both. At $p$, the only possible distinct special pair with sum above $p$ is $(p/2,B)$. Whenever $B$ occurs, its partner is $A+v$, so $A$ hits. Any common special term other than $B$ is at most $p/2<z/2$ and hence equals $C$. The second shift is then active and hits via the partner $p-C+v$.

At $z$, the only possible distinct special pair with sum below $z$ is $(C,z/2)$. The second shift hits if active. Otherwise $2(p+v)=2C+z$ fixes at most one offset, the allowed exception.
#pagebreak()
= Why the link matters
Take the graph with vertices $U inter (k,h]$ and join $v<w$ if $w-v in U$. The difference need not itself exceed $k$. A set is independent when it contains no edge. A *split* covers the vertices by two independent sets. Overlap is allowed. Call a shift large at $h$ if it is zero or strictly greater than $h$.

*Lemma 2 (S2).* The hits of a large shift form an independent set. Zero has no hits. If $r>h$ hit adjacent $v<w$, the member $r+w$ would have distinct legal pairs $(r,w)$ and $(r+v,w-v)$, since $0<w-v<w<r<r+v$. This uses the member-shift restriction of Study 03 @Pairs[F4].

*Lemma 3 (S3).* Let $v<w$ be adjacent above $k$. Suppose $p in U$ and shifts $a,b>k$ linked to $p$ hit $v,w$, respectively. Then there is no split through $p+w$ above $k$.

#banner[#align(center)[
$ v arrow.r a+v arrow.r a arrow.r p arrow.r b arrow.r b+w arrow.r w arrow.r v $
#small[Successive absolute differences are $a,v,p-a,p-b,w,b,w-v$.]
]]
*Proof.* All displayed vertices lie in $(k,p+w]$ and all seven differences belong to $U$. In a split, choosing a containing set for each vertex would force alternation at every step. An odd closed walk forbids this, even if a vertex occurs more than once.

== The fixed first shift
*Lemma 4 (S4).* Assume gaps are unbounded. Fix $k,a$. There is an $h>k,a$ such that for every gap longer than $h$ and every large second shift $b$, some vertex in $(k,h]$ is hit by neither $a$ nor $b$.

*Proof.* Let $S$ consist of exactly the members $v>k+a$ for which the conjunction $a>0$, $a in U$, $a+v in U$ fails. No such vertex is hit by $a$. The left endpoint of every gap longer than $k+a$ lies in $S$, because adding a positive $a$ lands in the open gap.

If $S$ contains an edge, take its upper endpoint for $h$. Lemma 2 leaves one endpoint unhit. Otherwise take $h=v$ equal to the start of any gap longer than $k+a$. For a gap longer than $h$ its start $p$ belongs to $S$. Suppose $b$ hits $v$. Then $v<b<p$. The edges $(b,p)$ and $(v,b+v)$ show that neither $b$ nor $b+v$ belongs to $S$. Consequently $a>0$ and $a,a+b,a+b+v in U$. But $a+b+v$ has the legal pairs $(a,b+v)$ and $(v,a+b)$ with $a<v<b$. This contradiction proves the assertion.
#pagebreak()
= A uniform threshold for every gap
*Lemma 5 (S5).* Given $k$, there is an $h>k$ such that, for every gap longer than $h$, every first shift $a$ and every large second shift $b$, some vertex in $(k,h]$ escapes both hits. The threshold is chosen before the shifts.

*Proof.* If gaps are bounded, choose $h$ above their bound and $k$. Otherwise, for any finite $M$ we can handle all $a<=M$ simultaneously. Apply Lemma 4 separately and take a common upper bound $h$ exceeding $M$ and $k$. Enlarging a threshold preserves the guarantee, since the qualifying gaps and allowed second shifts only decrease and the vertex range expands.

== When a finite graph has no split
If some graph on $(k,M]$ has no split, use the common bound for $a<=M$. For $a>M$ both shifts are large at $M$. By Lemma 2 they cannot cover that graph, giving the required escape.

== When every finite graph has a split
Choose one gap longer than $k$. Its right endpoint $w$ has a larger parent $v$ at most the preceding term. Its smaller parent $w-v$ is at least the length of that gap. Thus $k<v<w$ and the two are adjacent. Use the common bound with $M=w$.

If $a>w$ and both vertices are covered, choose for each vertex one shift that hits it. A shift that hits is nonzero, so each chosen shift exceeds $k$. Both choices link to the same start $p$ of the gap being tested. Lemma 3 contradicts the split on $(k,p+w]$. This proves Lemma 5.

== From escaping to good offsets
*Proof of Theorem 1 (S6).* Apply Lemma 5 first to $k$, obtaining $j>k$, then to $j$, obtaining $h>j$. For any gap longer than $h$, choose the shifts and single possible exception from Lemma 1 at $h$. The same second shift is large at $j$. There is an escaping vertex in each of $(k,j]$ and $(j,h]$. At most one is the exception. Hence at least one is good.

*S7 and S8.* For zero requested offsets any $h>k$ works. Given the threshold for $n$, use S6 beyond it for one more. Every gap meeting this larger threshold retains the earlier witnesses and supplies a strictly larger one. For each of the $n$ ordered offsets $v_i$, choose a witnessing pair $(s_i,t_i)$ as on page 2. The outputs $(p-s_i,z-t_i)$ have strictly decreasing sums $z-v_i$, so are distinct. This proves Theorem 1 without assuming the existence of arbitrarily long gaps.
#pagebreak()
= What failure of lower density would require
For a family $P$ of slots, let $E_(P) (X,T,N)$ be the sum of $max(g_m-T,0)$ over slots $m<N$ in $P$ with $X<=z_m<2X$, where $z_m$ is the right endpoint and $g_m$ the gap length. Assign the full excess by the right endpoint even if the gap crosses $X$. Call $P$ *heavy* if
$ exists d>=1 quad forall T,J quad exists j>=J quad exists N quad
   d E_(P) (2^j,T,N)>2^j. $
All parameters are natural numbers. For $X=2^j$ we consider the block $[X,2X)$. The fixed fraction $1/d$ refers to block width. We may choose the block and prefix after the cutoff $T$.

*Lemma 6 (S9–S10).* Suppose every slot in $P$ with length above $L_0$ lies in $Q$ or $R$. For all $X,T,V,N$,
$ E_(P) (X,L_0+T+V,N) <= E_(Q) (X,T,N)+E_(R) (X,V,N). $
If $P$ is heavy, $Q$ or $R$ is heavy.

*Proof.* Each positive summand on the left belongs to a slot covered on the right, where the subtracted cutoff is no larger. Additional summands are nonnegative. Now take a witness $d$ for $P$. If both other families fail the test, use $2d$ for each. Obtain cutoffs $T,V$ and starting indices $J_1,J_2$ beyond which each corresponding excess is at most $2^j/(2d)$ for every prefix. Apply heaviness of $P$ with $L_0+T+V$ and $J_1+J_2$. The inequality gives a contradiction.

*Lemma 7 (S11–S12).* If L fails, the whole family is heavy. Moreover for any heavy $P$ and any $k$ there is a fixed $v in U$ above $k$ such that the slots of $P$ on which $v$ is good form a heavy family.

*Proof.* Take $d=8$ for all slots. Failure at this coefficient would give $T,J$ with $8 E_("all") (2^j,T,N)<=2^j$ for every $j>=J$ and $N$. This implies the sufficient bound with right side $3 dot 2^j$ from Study 02 @Gaps[pp. 2–3, parts 3–4], contradicting failure of L.

For the second assertion use the one-offset conclusion S6 with cutoff $k$. Every sufficiently long gap in $P$ has a good probe among the finitely many $v in U inter (k,h]$. Lemma 6 puts heaviness on their union, taking that union for both sides of the cover. Repeatedly split off one probe until a single heavy subfamily is found. The process must succeed because the empty family has zero excess.

*Proof of Theorem 2.* Under failure of L, begin with all slots and $k=0$. Repeatedly use Lemma 7, keeping precisely the slots in the current family where the chosen probe works, then setting $k$ to that probe. Fix a choice at each state and iterate by recursion. After $l$ choices the heavy family consists exactly of slots where all the first $l$ probes are good. This proves S13. Contraposition gives S14.
#pagebreak()
= Interpretation and verification
A finite prefix in Theorem 2 fixes the probes, while the alternative summands can depend on the gap. The integer $d$ can depend on the prefix length. There is no single gap required to support the entire infinite sequence. Excluding the configuration is an open step.

== Relation to existing work
Ross defines the translated membership set for a small summand @Ross16[§7.1.3, p. 91]. For $q in U$ with $q>=2H+1$, Funayama bounds the number of $s in U inter [1,H]$ with $q-s in U$ @Fupper[§2, Lemma A, pp. 6–7]. Here the decisive extra condition is that a successful shift links to the same gap endpoint as the other shift. That is what closes the odd walk on page 3. Study 03 @Pairs[pp. 2–4] uses fixed small graphs. The present proof uses the split question at every finite cutoff. No priority claim is made.

== Proof record
The archive contains the Lean 4.37.0 sources @Lean, independently approved statement files and clean runs. Starting in its root, follow the Linux setup in #raw("STANDARD.md") and run
#block(fill: rgb("#eff6f5"),inset: 9pt,width:100%)[
#raw("python3 verify.py GREEN-007/Lead/Gap04/Proof") \
#raw("python3 verify.py GREEN-007/Lead/Gap04/Density")]
The first project covers S1–S8 and the second S9–S14. Each was repeated from the same frozen inputs by a separate AI reviewer. Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron accepted both runs of each group. The new declarations use only propositional extensionality, classical choice and quotient soundness. Only the isolated comparator specifications use admissions. No experiment supplies a proof premise.

== Conclusion
The ordered-pair guarantee now scales to any prescribed finite count. We have no explicit growth rate for the cutoff and no estimate on reuse of an individual coordinate across gaps. We have established neither L nor convergence to a positive density, and the Fourier question remains open.

#show bibliography: set text(size: 9.3pt)
#bibliography("References.bib", title: "References", style: "ieee")
