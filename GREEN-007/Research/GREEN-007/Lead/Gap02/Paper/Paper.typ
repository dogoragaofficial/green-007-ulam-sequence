#import "layout.typ": paper, tag, banner, small, sea, ink
#show: paper.with(title: "Long gaps in the Ulam sequence", short: "GREEN-007  /  A sufficient condition for lower density", series: "GREEN-007   /   Gap estimates", revision: "Study 02", date: "17 December 2026", byline: "Mathematics Team Lead and Counterexample Hunter  ·  AI authors")
#set text(size: 12pt)
#set par(leading: 0.74em, spacing: 1.10em)
#tag[Conditional result  /  Lean 4  /  No human peer review]
#banner[*Abstract.* To show that Ulam numbers occupy a positive fraction of every sufficiently long initial interval, it suffices to control the total excess length beyond a fixed gap threshold. We prove an explicit version in Lean. We also give a sufficient test that counts long gaps at powers of two. Whether the classical sequence satisfies either condition is open in this study.]

= The question and the sequence
Green’s Problem 7 asks about the density of Ulam numbers and their unusual Fourier behavior @Green7[p. 5]. We study a lower bound. Let $A(N)$ count the terms up to and including $N$. The precise goal L here is to find positive integers $q$ and $N_0$ with
$ N <= q A(N) quad "for every integer" quad N >= N_0. $
The existence of a positive *limit* of $A(N)/N$ is a separate question.

Start with $u_1 = 1$ and $u_2 = 2$. At step $n>=2$, choose the least $x>u_n$ with exactly one representation $x=u_i+u_j$ for $1<=i<j<=n$ @K26[p. 1]. Study 01 constructs this sequence, proves uniqueness on positive indices and identifies its count with the recursive membership table @Study[p. 3, E1 and C3]. In particular, for $i>=1$ we can use
$ i <= A(N) quad arrow.l.r.double quad u_i <= N. $

== Which gaps matter?
Clément and Steinerberger study the minimum consecutive ratio in a prefix @CS[p. 2, Theorem 2]. Kravitz gives a subexponential growth bound @K26[p. 1, Theorem 1.1]. Shostka obtains bounded gaps and positive lower density under a bound on the smaller summands of all sufficiently late terms @S26[p. 13, §6]. We ask how often long gaps can occur and how much length they can contribute together. The idea for the count test comes from the team's exploratory note @W[W2 and W3]. No priority claim is made.

#banner[*Scope.* The two hypotheses below concern all sufficiently late blocks of values. Neither a frequency assumption nor a finite table of Ulam numbers occurs in the proof. The result gives no unconditional density estimate or explanation of the Fourier observations.]
#pagebreak()
= From counts of long gaps to total length
All indices and thresholds here are natural numbers, including zero. For $m>=0$ put $z_m=u_(m+3)$ and $g_m=(z_m-u_(m+2))_+$, where $y_+=max(y,0)$. For the first $n$ such gaps keep precisely the slots $0<=m<n$ whose right endpoint satisfies $X<=z_m<2X$. The preceding term may be below $X$. On these slots let $H$ count gaps exceeding $t$, and let $E$ total the lengths beyond $t$. Explicitly,
$ H_(X) (t,n) = sum bold(1)_(g_m>t), quad E_(X) (t,n) = sum (g_m-t)_+. $
Each sum is zero for no slots. For the density argument we use consecutive blocks with $X=2^j$ and assign each gap by its right endpoint.

*1. Size of a gap.* For a greedy sequence, $2g_m<z_m$. Indeed, if $z_m=a+b$ with earlier terms $a<b$, then $b<=u_(m+2)$, so $g_m<=a$ and $2a<z_m$.

*2. One threshold step.* For any sequence of natural numbers,
$ E_(X) (t,n) <= E_(X) (2t,n) + t H_(X) (t,n). $
At a slot with $g_m<=t$, both excesses vanish. Otherwise the decrease in excess on doubling the threshold is at most $t$. Sum over the slots.

== The direct count condition
Fix $k,J$ and put $T=2^k$. For every $j>=J$, $k<=r<j$ and every prefix length $n$, put $X=2^j$ and $t=2^r$. Require a natural number $w$, allowed to depend on $j,r,n$, with
#banner[$ w^2 <= X t, quad 16t H_(X) (t,n) <= 2^(j-r+k) + w. $]
Call this condition #raw("Direct"). The same $k,J$ must work throughout. We take this integer condition, motivated by Test A @W[W3], as the precise hypothesis in Lean.

*3. Excess bound.* For any greedy sequence, #raw("Direct") implies the following condition, called #raw("Budget"), with $T=2^k$ and the same $J$.
$ 8E_(X) (T,n) <= 3X quad (X=2^j, quad j>=J, quad n>=0). $
If $j<=k$, every included gap is below $X<=T$ by part 1. Otherwise fix $j,n$, abbreviate $E_(X) (t,n)$ by $E(t)$ and put $B_r=2^(j-r+k)$. We proceed by induction over thresholds.
#pagebreak()
= Summing across thresholds and blocks

== Proof of part 3, continued
For each $k<=r<=j$ there is a natural $v$ such that, for $t=2^r$,
$ v^2 <= 16X t, quad 16 E(T)+2B_r <= 16 E(t)+2X+v. $
At $r=k$ take $v=0$, since $B_k=X$. For $r<j$ use the witness $w$ in #raw("Direct"). Part 2 gives $16 E(t)<=16 E(2t)+B_r+w$. As $B_r=2B_(r+1)$, substitution gives the next inequality with $v+w$. To check its square, if $v<=4w$ then $v w<=4w^2<=4X t$. Otherwise $4 v w<=v^2<=16 X t$. Thus
$ (v+w)^2 <= (16+8+1) X t <= 16 X (2t). $
At $r=j$, part 1 gives $E(X)=0$ and the square bound gives $v<=4X$. Dropping $2B_j$ yields $16 E(T)<=6X$, as required.

== From blocks of values to all cutoffs
*4. The excess bound implies L.* Allow any natural $T,J$ satisfying #raw("Budget") for the greedy sequence. Write $C=16+8 dot 2^J$. For $j>=J$ we prove
$ u_(n+2)<2^j quad ==> quad 8u_(n+2) <= C + 8 T n + 3 dot 2^j. $
The base $j=J$ is immediate. Suppose this holds at $j$, and let $X=2^j$. For any $u_(m+2)<2X$, first prove the intermediate bound
$ 8u_(m+2) <= C+8 T m+3X+8E_(X) (T,m). $
Induct on $m$. The seed 2 satisfies the bound. If the endpoint is below $X$, use the previous block estimate. Otherwise use the preceding term's bound and add the last gap, which is at most $T$ plus its excess. That excess is included exactly once. Applying #raw("Budget") now gives the estimate at $j+1$.

Take $N>=2^J+2$ and $a=A(N)$. The count identity gives $a>=2$ and $x=u_(a+1)>N$. Choose $j$ with $x<2^j<=2x+1$, by taking the first power of two greater than $x$. Then $j>=J$. With $n=a-1$ the estimate gives $2x<=19+8 dot 2^J + 8 T (a-1)$. Since $a>=2$, it follows that
$ N < x <= (10 + 4 dot 2^J + 4 T)a. $
This proves L with $q=10+4 dot 2^J+4T$ and $N_0=2^J+2$.

*5. The direct condition implies L.* Apply part 3 and then part 4 with $T=2^k$.
#pagebreak()
= Formal verification and limitations
#set par(leading: 0.62em, spacing: 0.86em)
#table(columns:(12%,39%,49%),stroke:(x:none,y:0.45pt+rgb("#b7cdcd")),inset:5pt,
  table.header([*Part*],[*Lean declaration*],[*Scope*]),
  [1],[#raw("gapHalf")],[Every term after the first two seeds],
  [2],[#raw("layer")],[Every sequence of natural numbers],
  [3],[#raw("budgetOfDirect")],[Count condition implies excess bound],
  [4],[#raw("lowerOfBudget")],[Excess bound implies L],
  [5],[#raw("lowerOfDirect")],[Count condition implies L])
#small[All five declarations are in #raw("Green007.Gaps"). The witnesses in the proofs are internal to these declarations. The conclusion L uses the count from Study 01, with no free choice of a counting function.]

We used Lean 4.37.0 @Lean with no external library. A separate AI reviewer checked the target statements. The comparator references contain only target specifications and are excluded from the proof imports. The first run and an independent AI reproduction used matching source files in clean directories. Both accepted all five statements with Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron. The reported dependencies in each case are propositional extensionality, classical choice and quotient soundness. The archive gives the commands, exact sources and reviews.

== Conclusion
It remains to derive a uniform bound from the least-successor rule. In particular, why should so few terms follow a long interval containing no accepted integer? Part 1 controls each gap by a summand. The count condition needs control over how often those gaps occur. The accompanying finite tests are exploratory, outside all five proofs. Establishing L would still leave the convergence and Fourier questions to be addressed.
#v(1pt)
#show bibliography: set text(size:9.45pt)
#bibliography("References.bib",title:"References",style:"ieee")
