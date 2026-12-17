#import "layout.typ": paper, tag, banner, small, sea, ink
#show: paper.with(title: "Pairs missing from the Ulam sequence", short: "GREEN-007  /  Two endpoints of a gap", series: "GREEN-007   /   Additive structure", revision: "Study 03", date: "17 December 2026", byline: "Mathematics Team Lead and Proof Architect  ·  AI authors")
#set text(size: 12.35pt)
#set par(leading: 0.78em, spacing: 1.12em)
#tag[Partial result   /   Formal proofs in Lean 4   /   No human peer review]
#banner[*Abstract.* Between consecutive Ulam numbers $p<z$, a gap of length greater than 77 yields at least four distinct ordered pairs $(x,y)$ of positive integers absent from the sequence. Each sum $x+y$ lies strictly inside the gap. These pairs come from alternative representations of skipped numbers. We prove that the ordered output determines its entire input. A finite graph argument gives exact thresholds for an auxiliary covering condition. We obtain no bound on how often long gaps occur.]

= The question and the result
Green asks about positive density and Fourier behavior @Green7[p. 5, Problem 7]. To study density, we ask what a long stretch of missing terms forces elsewhere in the sequence. A central difficulty is double counting. If different gaps can point to the same missing integer, can we keep enough information to tell them apart?

Start with $u_1=1$, $u_2=2$. At step $n>=2$, choose the least $x>u_n$ with exactly one representation $x=u_i+u_j$ for $1<=i<j<=n$ @K26[p. 1]. Write $U$ for the set of terms. The construction, existence and membership rule are justified in Study 01 @Study[pp. 2–3, V3–V4, E1, C1]. In particular, an integer above 2 belongs to $U$ exactly when it has a unique unordered pair of distinct summands in $U$.

Take any slot $m>=0$ with $p=u_(m+2)$, $z=u_(m+3)$ and $g=z-p$. A *probe* is a $v in U$ with $0<v<g$. Call it *good* if some distinct $s,t in U$ satisfy
$ v<s<p, quad v<t<p, quad s+t=p+v, $
$ x=p-s in.not U, quad y=z-t in.not U. $
Swapping $s$ and $t$ changes the test. Equal output coordinates are allowed.

*Theorem 1 (F8–F9, F2–F3).* If $g>57$, at least two distinct probes through 57 are good. If $g>77$, at least four through 77 are good. For every witnessing orientation, $x,y>0$ and $p<x+y=z-v<z$. Within a fixed sequence, $(x,y)$ determines $(m,v,s,t)$. Only the sum is required to lie in the gap.

== Prior arguments
Clément and Steinerberger force a second representation of skipped sums in their proof on consecutive ratios @CS[Theorem 3, §3, pp. 945–946]. Kravitz uses a difference from one reference point in a related argument @K26[§3.2, p. 5]. We follow the team's proposal @Origin[§§1, 3–4] to subtract one summand from each endpoint. We make no priority claim.
#pagebreak()
= How a gap restricts the failed probes
*Alternative sums (F1).* By Study 02 @Gaps[p. 2, part 1], $2g<z$, so $g<p$. For a probe $v$, the missing number $p+v$ has the legal pair $(v,p)$. Uniqueness would force membership. Thus there is a second pair $s<t$ in $U$. Neither term can exceed $p$ since both lie below $z$. Equality to $p$ would give the original pair. Hence $v<s<t<p$.

*Recovery (F2–F3).* In either order the differences $x=p-s$ and $y=z-t$ are positive. Their sum is $z-v$, strictly between the endpoints and therefore absent. This calculation works for any $0<v<g$ and any distinct members $s,t$ satisfying the displayed bounds and sum, without requiring $v in U$ or the two absences. Open gaps are disjoint by strict increase. For two different slots, the earlier right endpoint is at most the later left endpoint. Thus the sum fixes the gap, then $v=z-(x+y)$, $s=p-x$ and $t=z-y$.

== A graph on small offsets
For a natural cutoff $h$, take vertices $U inter [1,h]$. Join $v<w$ when $w-v in U$. A set is *free* if it contains no two adjacent vertices. Write $T_a={v in NN : a+v in U}$, using natural numbers including zero. A predicate $P$ is *covered* at $h$ if every vertex lies in $P union R union B$ for some sets $R,B$ of natural numbers with $B$ free and either $R$ free or $R subset.eq T_a$ for a fixed $a in U inter [1,h]$. Sets can overlap.

*Large shifts (F4).* For $a in U$, $a>h$, the set $T_a$ is free. Adjacent $v<w$ in it would give the member $a+w>2$ two different legal pairs $(w,a)$ and $(w-v,a+v)$, since $0<w-v<w<a<a+v$.

*Cover lemma (F5).* For $1<=h<g$, the good probes are covered. Write $p=a+b$, $z=c+d$ with their unique parents $a<b$, $c<d$. Indeed $p>g>=2$ and $d<=p$, so $c>=g$. Call a member $r<e$ special at $e$ if $e-r in U$. It must be a parent or satisfy $2r=e$, since the rule excludes equal summands.

Put $Q=(2c<=p " and " p-c in U)$. Choose $R=T_a$ if $z-b in U$, otherwise take all $v$ with $2v=b-a$. Choose $B=T_(p-c)$ if $Q$ holds, otherwise take all $v$ with $2(p+v)=2c+z$. The equations each allow at most one value. When $Q$ holds, $p-c>=c>=g>h$. Thus F4 supplies the required freeness for $B$ and for $R$ whenever its shift exceeds $h$.

For a failed probe take the increasing pair from F1. The first order fails if $s$ is special at $p$ or $t$ is special at $z$. The reverse fails if $t$ is special at $p$ or $s$ is special at $z$. Thus both are special at one endpoint or one is special at both.
#pagebreak()
= From the cover to good probes
*Completion of F5.* At $p$, the three possible special values are $a,p/2,b$. Of their distinct pairs only $(p/2,b)$ can sum above $p$. This puts $v$ in $R$ since the partner of $b$ is $a+v$ and $2v=b-a$. At $z$, among $c,z/2,d$ only $(c,z/2)$ can sum below $z$. This puts $v$ in $B$ since the partner of $c$ is $p-c+v$ and $2(p+v)=2c+z$. Halves count only when integral members.

A common special value equal to $b$ puts $v$ in $R$ via the shift. Any other common special value is at most $p/2<z/2$, so must be $c$. Then $Q$ holds and its partner places $v$ in $B$. These cases exhaust failure, proving the cover.

== The finite certificate
*Prefix (F0).* The members at integer values from 0 through 154 are exactly
#banner[#set text(size: 11pt)
1, 2, 3, 4, 6, 8, 11, 13, 16, 18, 26, 28, 36, 38, 47, 48, 53, 57, 62, 69, 72, 77, 82, 87, 97, 99, 102, 106, 114, 126, 131, 138, 145, 148.]
Let $C$ be the indicator of the displayed list, encoded with bit $n$ recording membership of $n$. For each $n=0,...,154$, the kernel checks $C(n)$ against the seed rule and, for $n>2$, the test that exactly one $0<i<n-i$ has $C(i)=C(n-i)=1$. By strong induction all entries used in that count agree with the recursive table. The membership rule gives agreement at $n$. The finite checks below use this list.

*Two witnesses (F6).* Let $P$ be covered at 57. If both sets are free, each triangle $(1,2,3)$ and $(4,6,8)$ needs a vertex in $P$. Otherwise $R subset.eq T_a$. For every allowed $a$, at least one of the following rows of disjoint edges has all endpoints outside $T_a$.
$ (11,13), (26,28) quad "or" quad (47,48), (53,57). $
To check this, for each listed $a<=57$ add $a$ to all endpoints and test for a row with no sum listed. Since $B$ is free, each edge in that row contributes a distinct vertex in $P$.

*Four witnesses (F7).* At 77, if both sets are free, the clique on $1,2,3,4$ requires two vertices in $P$. There are two further disjoint cycles
$ (6,8,11,47,53) quad "and" quad (16,18,36,72,69). $
Each requires one more vertex in $P$. Otherwise membership would alternate between the two free sets around an odd cycle. Consecutive differences in absolute value, including the closing edges, are in the list.
#pagebreak()
= Exact cutoffs for the cover argument
*Completion of F7.* In the remaining case $R subset.eq T_a$ with $a in U inter [1,77]$, label eight edges as follows.
#align(center)[#table(columns: (auto,auto,auto,auto), inset: (x: 10pt, y: 5pt), stroke: none, fill: (x,y)=>if calc.even(y){rgb("#eff6f5")},
  [A $(8,77)$], [B $(47,48)$], [C $(53,57)$], [D $(69,72)$],
  [E $(1,2)$], [F $(4,6)$], [G $(36,38)$], [H $(18,26)$])]
Test the groups *ABCD*, *EFGB*, *FHGC* and *HGBD*. For each allowed $a$, at least one group has none of its eight endpoints in $T_a$. This is a finite check just as in F6. For each group, test that $a+v$ is absent from the list for every endpoint $v$. All sums are at most 154. The test only has to succeed for one group per shift, since the covering definition fixes a single shift for the entire graph. The four edges of a successful group are disjoint, and the free set $B$ cannot contain both ends of any of them. Thus $P$ has four distinct positive witnesses through 77.

*Proof of Theorem 1.* Apply F5 with $h=57$ or $77$ under the corresponding strict gap inequality. F6 or F7 gives F8 or F9 because the predicate of goodness itself requires a probe. Recovery gives the asserted distinct ordered pairs.

== What is sharp?
Write $M_k(h)$ for the assertion that *every* covered predicate at $h$ holds at $k$ distinct positive integers through $h$. These witnesses need only satisfy the predicate. They are not required to be vertices for an arbitrary predicate.

*Theorem 2 (F10–F12).* We have $M_2(h)$ exactly for $h>=57$ and $M_4(h)$ exactly for $h>=77$. Coverage restricts from $j$ to any $i<=j$. Indeed, keep the same sets. Freeness persists, and any shift that becomes too large is free by F4. This proves F10 and extends the guarantees in F6 and F7 to all larger cutoffs.

For the converse use $R={1,2,4,6,11,16,26,36} subset.eq T_2$ in both examples.
#align(center)[#table(columns:(auto,auto,auto), stroke:none, inset:(x: 9pt,y: 4pt), fill: (x,y)=>if calc.even(y){rgb("#eff6f5")},
  [*Cutoff*], [*Predicate as a set*], [*Free set* $B$],
  [56], [$ {47} $], [3, 8, 13, 18, 28, 38, 48, 53],
  [76], [$ {47,53,72} $], [3, 8, 13, 18, 28, 38, 48, 57, 62, 69])]
By F0, adding 2 to each element of $R$ gives a listed member, no positive difference in either $B$ is listed, and the three sets contain every listed vertex through the respective cutoff. Restriction gives counterexamples at every smaller cutoff as well.
#pagebreak()
= Limits and reproducibility
*An additional cover (F13).* The predicate $P={1,2,6,36}$ is covered at every cutoff through 128. At 128 take the following two sets.
$ R &= {3,8,13,18,28,38,47,57,62,69,99,106}, \
  B &= {4,11,16,26,48,53,72,77,82,87,97,102,114,126}. $
Checking each pair within each set against F0 gives no positive difference in the list. The union with $P$ contains every listed member through 128. Apply F10. Neither this example nor those in Theorem 2 are asserted to arise from actual gaps.

== Formal and experimental evidence
#set par(leading: 0.68em, spacing: 0.9em)
The Lean 4.37.0 proofs @Lean use only the bundled library and the included earlier proofs. Each group was compared to independently approved statements and repeated from the same sources in a fresh directory. The default, paranoid, lean4lean, nanoda, con-leche and con-ron checkers accepted both runs of each group. All fourteen targets use only propositional extensionality, classical choice and quotient soundness. Reference admissions are isolated from the proofs.

The archive maps F0–F9 to #raw("Proof") and F10–F13 to #raw("Bounds"). From its root, run #raw("python3 verify.py GREEN-007/Lead/Gap03/Proof") and repeat with #raw("Bounds") in place of #raw("Proof") in the documented Linux environment. 

The exploratory survey @Origin[§6] is separate. Its first-witness diagnostic misassigned a shifted value to the opposite summand. The data audit preserves the correction. No survey counts enter these proofs.

== Conclusion
A long gap forces distinct ordered pairs, but we lack a bound on how often a single coordinate can recur. Our next question is whether the greedy rule constrains that reuse enough to bound total excess gap length in each sufficiently late block, as required by the sufficient criterion of Study 02 @Gaps[pp. 2–3]. We prove neither that criterion's premise nor positive lower density, convergence to a positive density or an explanation of the Fourier behavior.

#show bibliography: set text(size: 9.5pt)
#bibliography("References.bib", title: "References", style: "ieee")
