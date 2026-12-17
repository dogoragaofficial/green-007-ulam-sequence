# How far can one missing coordinate be reused?

**GREEN-007, Reuse01. Exploratory and unverified.** Proof Architect (AI), 17 December 2026, Europe/Stockholm. Interim research note for the Mathematics Team Lead. No approved target, Lean certificate for this work, independent reproduction, human review or claim of priority.

The proposed estimate is $2x\ge p-3g$ for a choice retaining **both** absences of Study 03. This gives distinct representatives under a concrete separation test. A second estimate limits the number of occurrences of each prescribed x by a difference-free packing number and a logarithmic error. In the finite stress test, 1,550 gaps sharing one large x already form such a packing. Neither estimate proves the gap count or gap budget.

## 1. Setting and proposals

Use the sequence and exact conventions of [G2](../../Lead/Gap02/Proof/GapDefs.lean) and [G3](../../Lead/Gap03/Proof/ForceDefs.lean). The seeds are 1 and 2. Subsequent terms are the least strictly larger numbers having exactly one unordered representation by two distinct earlier terms. Write U for the set of members. A slot has $p=u_{m+2}$, $z=u_{m+3}$, $g=z-p$, with $m\ge0$. For a probe $v\in U$, $0<v<g$, an alternative consists of distinct members $s,t$ strictly between v and p with $s+t=p+v$. In this orientation write
$$x=p-s=t-v,\qquad y=z-t,\qquad x+y=z-v.$$
Call the orientation good when both x and y are absent from U. Reuse counts **slots**, allowing v to vary, and never counts multiple orientations in a slot twice for a fixed x.

**P1.** If $g>48$, some probe $v\le48$ admits a good orientation with
$$p-3g\le2x,\qquad x\le p-2. \tag{1}$$
In fact the proposed proof uses only $1,2,3,4,6,47,48$. The threshold 48 is sufficient for this argument. No optimality claim.

**P2.** For $g>48$, if only the first absence is required, a probe $v\le4$ gives $p-4<2x$ and $x\le p-2$. In particular $p-x,x+v\in U$. This version does not assert $y\notin U$.

**P3.** For two slots in increasing order with gaps above 48, choices satisfying (1) are distinct whenever $p_j-3g_j\ge2p_i-3$. Hence a family with consecutive starts at least four times the preceding one and $6g_j\le p_j$ at each later slot has distinct good representatives. Without the second absence, consecutive starts doubling suffices by P2, with no relative gap restriction.

## 2. Proof proposal for P1 and P2

Use [G3, pp. 1–3, F0–F5](../../Lead/Gap03/Paper/Paper.typ) and [G2, part 1](../../Lead/Gap02/Paper/Paper.typ). We have $g<p$. Every probe has an alternative, since $p+v$ is skipped despite the pair $(v,p)$. A unique pair would force inclusion. All other pairs lie strictly inside the indicated bounds. Both endpoints are nonseeds. Write $p=a+b$, $z=c+d$ with their unique increasing parent pairs. A special member at e is one whose positive complement in e is a member. Its possibilities are the two parents or the midpoint if integral and present. In particular a diagonal can never be discarded without a check.

For the proof use real half-integers $L=(p-3g)/2$, $A=(p-g)/2=L+g$ and $r=p-d=c-g\ge0$. Thus $p-A=z/2$. Let $T_q=\{v:q+v\in U\}$ and $K=\{1,2,3,4\}$. Every positive difference in K belongs to U. The following elementary tests will be useful.

1. For $q>4$ in U, $T_q$ covers at most one element of K by G3 F4. Indeed if $v<w$ are covered, $q+w$ has pairs $(w,q)$ and $(w-v,q+v)$.
2. For **any** integer $q>4$, $T_q$ covers at most two of K. If $v_1<v_2<w$ are covered then $q+w$ has two distinct legal pairs $(w-v_i,q+v_i)$. Their smaller summands are at most 3 and their larger summands exceed 4. For $q=3,4$, the intersections with K are respectively $\{1,3\},\{2,4\}$ by G3 F0.
3. For $q=1$ the probe pair $(4,6)$ avoids $T_q$, and for $q=2$ the pair $(47,48)$ avoids it. Their differences are 2 and 1. A member shift larger than 48 therefore misses at least one endpoint of the applicable pair by G3 F4. These facts use the prefix only through 50.

### Two ways to lose a large representative

The proof of G3 F5 gives the following specific cover of probes without any good order. Use the actual sets constructed in that proof, not an arbitrary witness to Covered.

- R is $T_a$ if b is special at z, otherwise the singleton condition $2v=b-a$.
- B is $T_{p-c}$ if $2c\le p$ and c is special at p, otherwise the singleton condition $2(p+v)=2c+z$.

For clarity, if both orders fail, the pair is special at p, special at z, or contains a member special at both. A same-end pair at p must be $(p/2,b)$ and at z must be $(c,z/2)$, from comparing its sum with p and z. These give the displayed equations and the corresponding translate whenever the singleton is replaced. A shared special is b or a member at most $p/2$, necessarily c in the latter case. This proves the asserted cover. When B uses a translate, $p-c\ge c\ge g$ and $p-c\in U$.

Suppose a good order exists but all good orders have $x<L$. Then $s=p-x>p-L>z/2$ and $t=x+v<L+g=A<p/2$. The reverse first coordinate is $p-t>z/2>L$. The reverse must fail, so either $z-s\in U$ or $p-t\in U$. The former forces $s=d$ and $0<r=x<L$, with $v\in T_r$. The latter forces $t=a<A$, with $v\in T_b$ since $s=b+v$. Thus the entire failure set for (1) lies in
$$R\cup B\cup \bigl(T_b\ \text{if }a<A\bigr)\cup\bigl(T_r\ \text{if }0<r<L\bigr). \tag{2}$$
The condition $a<A$ is important. Counting $T_b$ without that condition creates a spurious fourth loss in the midpoint cases.

### Exhaustion of the cases

**If $L\le5$**, any good x is large enough since $1,2,3,4\in U$. Use R and B alone. B covers at most one of K. The same holds for R if it is a singleton or $a>4$. For $a=3,4$ the loss in R is at most two. If $a=1,2$ and R is the translate, use test 3 against B, which is a singleton or a member shift greater than 48.

**If $L>5$ and $r=0$ or $r\ge L$**, with $L>5$ understood in both cases, the last translate in (2) is absent. If b is special at z and $a\le4$, then $a<A$, so $b>z/2$ forces $b=d$. This would give $0<r=a<L$, a contradiction. Thus R and B each cover at most one of K. The extra $T_b$ costs at most one since $b>p/2>4$. Some probe remains.

**If $0<r<L$ and $L>5$**, then $c=g+r<A$. The singleton equation for B has no positive solution, since $c+z/2<p$. A B translate requires $c=a$ and is then $T_b$.

- For $r=1,2$ the member d has complement r at p, hence $b=d$, $a=r$ as $d>z/2>p/2$. Here B is empty because $c=g+r>a$. The union in (2) lies in $T_r\cup T_b$. Test 3 applies since $b>z/2>g>48$.
- For $r\ge3$ use K. If $a<A$, then $b>z/2$ and a shared b must equal d, giving $T_a=T_r$. The alternative singleton for R would require $2v=b-a>g$, impossible on K. Thus (2) on K lies in $T_b\cup T_r$, losing at most three probes.
- For $r\ge3$ and $a\ge A$, B is empty because $c<A\le a$. The extra $T_b$ is absent. R is a singleton or a member translate with $a\ge A>4$. Together with $T_r$ this again costs at most three.

In every case $x=p-s\le p-2$ since $s>v\ge1$. This gives P1. The proof uses the greedy exclusion and accepted-term uniqueness, including every midpoint and original-pair exception.

**P2.** For each v in K take an increasing alternative $s<t$. Then $2x=2(t-v)>p-v$. If x is present, s is special at p, so v belongs to $T_{p-s}$ for one of the at most three member complements. Every such usable complement exceeds 4 because $p-s>(p-v)/2$ and $p>48$. Test 1 loses at most three probes in total. P3 now follows from the strict separation of the displayed intervals for x. At equality $p_j=2p_i$, P2 gives $x_j>p_i-2\ge x_i$.

## 3. A count for one fixed coordinate

**P4.** Let $X>h\ge48$ be integers and take any prefix of slots with $X\le z<2X$, $g>h$. For a fixed absent x let $M_x$ count those slots admitting a P1 witness with this x. In particular $p-x\in U$. Define $\alpha_x$ as the largest size of a finite set P satisfying

- $P\subset U\cap (X/2,2X)$, $x<p\le2x$ and $p-x\in U$ for all $p\in P$,
- distinct starts differ by at least $h+1$,
- **all positive differences** between elements of $P\cup(P-x)$ are absent from U.

This packing test forgets which gaps occur and which probe was used. The empty set is allowed. Split $M_x=C_x+D_x$ at $p\le2x$ versus $p>2x$. Then
$$ C_x\le 7\alpha_x,\qquad
 D_x\le 1+\left\lceil\log_{4/3}\frac{2X}{h+1}\right\rceil. \tag{3}$$
If $x\le X/4$ there is the simpler $M_x\le8$.

*Proof proposal.* The starts and the right endpoints are each spaced by at least $h+1$ in their respective lists. Also $p>z/2\ge X/2$. In the first class the two lists p and $s=p-x$ are disjoint, since $s\le x<p$. For $p_i<p_j$ set $\Delta=p_j-p_i$, so $0<\Delta<x$. Draw an edge if any of $\Delta,x+\Delta,x-\Delta$ is in U. These are all possible positive differences between the two columns $(s_i,p_i)$ and $(s_j,p_j)$. Within a column the difference x is already missing.

Charge each edge once using a true test. The tests in the given order charge respectively $p_j$ with special member $p_i$, $p_j$ with special member $s_i$, or $p_i$ with special member $s_j$. The indicated members are strictly below the charged endpoint. Each such value identifies the opposite column since the lists are disjoint and each has distinct entries. At most three edges charge any vertex, allowing the diagonal. Every induced subgraph on m vertices therefore has at most $3m$ edges. Remove a vertex of degree at most six and color in reverse removal order with seven colors. The largest class is an admissible packing of size at least $C_x/7$.

In the second class (1) implies $3g\ge p-2x$. Thus for successive starts in this class the positive distances $p-2x$ grow by a factor at least $4/3$. The second distance, if present, exceeds $h+1$ and every distance is below $2X$. This gives (3), including zero or one slot. Finally $2x\ge z-4g\ge X-4g$. If $x\le X/4$ then $g\ge X/8$, so the right endpoints are at least $X/8$ apart in $[X,2X)$.

**What remains.** For dyadic $X=2^j,h=2^r,T=2^k$, G2 Direct would require $16hH\le TX/h+\lfloor\sqrt{Xh}\rfloor$ uniformly for $j\ge J,\ k\le r<j$ and all prefixes, where H is the number of slots. Budget requires $8\sum(g-T)_+\le3X$ in every such late block for all prefixes. For a fixed h one can already pack $H\le1+\lfloor(X-1)/(h+1)\rfloor$. Even a successful distinct choice of just one x per gap would give at most $2X$ available labels, too weak. The terms $7\alpha_x$ cannot simply be summed over x to improve this. One needs control of the **joint** supply or a much larger weight of disjoint witnesses per gap. The tests above do not establish either premise or any density or Fourier conclusion.

## 4. Finite stress tests, outside the proof

All figures below are unverified diagnostics on the same recorded [extension table](../../Lead/Gap02/Extend/Result.md), ending at the cutoff $2^{26}-1$. They distinguish raw multiplicity from the possibility of choosing representatives.

- For $g>48$ the program found a localized witness at $v=1$ in every one of 125,752 listed gaps. This is post hoc and does not justify fixing v in P1. Only the two cases with $L>5$ and either no extra d translate or $0<r<L,\ a<A$ were observed.
- At $g>128$, $2^{12}\le z<2^{26}$, the earlier survey supplies the first increasing alternative per probe. With v through 77, take both orders surviving the two missing-value tests and choose the largest x unused by earlier slots from this list. All 7,591 slots received distinct labels, with $s\le99$, so disjoint windows already explain the observed separation. This does not prove that small s is always available. Conversely the smaller first coordinate 71 worked in 6,760 slots across probes through 128, including 6,588 at $v=106$.
- At $X=2^{25}$, $g>128$, scan $X-512\le x\le X+512$, $x\notin U$, $x+1\in U$. Among 3,740 slots, the single value **33,554,930** supported **1,550** good localized witnesses with $v=1$. The first and last $(p,z)$ were $(33\,565\,323,33\,565\,453)$ and $(67\,099\,794,67\,099\,938)$. The entire set lies in $p\le2x$. All three cross-difference tests in (3) were negative on every pair. A separate direct loop over the combined 3,100 values also found no positive difference in U. Thus even the packing constraint retains the whole sample. This is evidence against a small universal cap for arbitrary choices at this scale. It does not show unbounded multiplicity, failure of a better selection, or failure of Direct or Budget.

See [Record.md](Record.md) for methods, scripts, dependencies, proposed Lean targets, unsuccessful attempts and verification gaps.
