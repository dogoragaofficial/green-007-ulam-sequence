#import "layout.typ": paper, tag, banner, small, sea, ink
#show: paper.with(title: "What might be new in Study 04?", short: "GREEN-007  /  Prior work", series: "Classical Ulam sequence    /    Study 04", revision: "Review 0.1", date: "17 December 2026", byline: "Literature Scout  ·  AI author")
#set text(size: 11.6pt)
#set par(leading: 0.66em, spacing: 0.92em)
#tag[Independent literature check    /    Exploratory    /    No priority claim]
#banner[*The strongest candidate is the uniform guarantee in S6–S8.* Its key step is S5. I found no earlier statement that supplies both missing differences for arbitrarily many probes with the required order of choices. S13 is a second candidate as a specific application. Its selection method has a classical precedent.]

= A single cutoff for every qualifying gap
Ben Green’s Problem 7 asks about density and Fourier behavior @Green7[p. 5]. In the sequence $U=U(1,2)$, each new term is the least integer above the last with exactly one representation as a sum of two distinct earlier terms @K26[p. 1]. For consecutive terms $p<z$, write $g=z-p$.

A *good probe* is a term $0<v<g$ for which some distinct $s,t in U$ satisfy
$ v<s<p, quad v<t<p, quad s+t=p+v, quad p-s in.not U, quad z-t in.not U. $
The order matters. Only the sum of the two differences must fall in the open gap. The differences can be equal.

*Theorem 1 of Study 04* @Study04[pp. 1–4] permits any prescribed count $n$ and lower cutoff $k$. A single $h>k$ then works for every gap longer than $h$. For each such gap one can choose $n$ increasing good probes in $(k,h]$. Their ordered outputs $(p-s,z-t)$ have strictly decreasing sums $z-v$. Thus the probes are offsets in $(k,h]$, and the sums lie in $(p,z)$. The probes may change between gaps. There is no rate for $h$ or conclusion that arbitrarily long gaps occur.

#table(columns: (19%, 81%), stroke: none, inset: (x: 6pt, y: 5.2pt), fill: (x,y)=>if calc.even(y){rgb("#eff6f5")}else{white},
  [*Targets*],[*How I would describe their originality*],
  [*S1–S3*],[A refinement of the earlier cover, a local rule with a direct antecedent, and an application of odd-walk parity.],
  [*S4–S5*],[Potentially distinctive proof steps. The important feature of S5 is that the cutoff comes before either shift.],
  [*S6–S8*],[One candidate result. S6 provides a probe above any cutoff. S7 iterates it. S8 states the controlled pair output.],
  [*S13–S14*],[One conditional application. S14 restates S13 by contraposition.])
== Why the lower cutoff matters
A guarantee of four small probes could always return the same four, even as the gap grows. S6 must supply a probe beyond any chosen $k$. That is the part of the proof that lets the authors keep the previous witnesses and add one more. Study 04 obtains it by applying S5 in two disjoint ranges. One possible exception cannot occupy both.

#small[Scope limited to the ten targets above. The release record reports Lean verification and independent reproduction. This source comparison makes no new proof claim and has no human peer review.]
#pagebreak()
= What earlier work already supplies
== Alternative sums and paired differences
Gibbs and McCranie @Gibbs[p. 7] consider $p+2$ inside a hypothetical gap of size 14, using conjectural information on residues. Clément and Steinerberger @CS[Theorem 3 and §3, pp. 943, 945–946] force second representations of many $a_n+a_k$ with $a_k <= delta a_n/2$, where $1+delta$ is the minimum ratio through step $n$. This directly anticipates the skipped-sum argument. Neither passage requires absence of *both* endpoint differences.

Funayama @Fgap[Definition 1 and Proposition 7, pp. 3, 7] is closer than a search for gap sizes alone suggests. Assume all terms apart from $2,3,47,69,102$ have angles in $[93.4 degree,266.6 degree]$, measured at the specified frequency. For $p>204$ and both endpoints in $[120 degree,240 degree)$, two cases force a sum of two distinct outliers. The offset is 2 for signed gap angles in $(-120 degree,-93.31 degree]$ and 69 for angles in $[112.59 degree,120 degree)$ with $g>69$. The cases have different hypotheses. Neither tests the two differences. His Theorem 9 on p. 9 uses a relaxation. Question 14 on p. 16 asks whether gaps are unbounded.

Kravitz @K26[Lemma 3.1, pp. 4–5] considers a second sum $x+y=a+b$ with both summands below $x$ and reflects about one point, writing $y=a-(x-b)$. This places $y$ in a difference set. The argument does not require $x-b$ to be missing or reflect the other summand about the next term. Agama @V21[Theorem 3.4, p. 3] instead assumes counts for pairs meeting $U$. Both outputs in S8 must lie outside $U$.

== The linked shifts in S1–S5
Study 03 @Pairs[pp. 1–3] already contains the paired test, two probes through 57 and four through 77 for gaps exceeding those cutoffs. F5 uses the same smaller parent $A$ of $p$ and candidate shift $p-C$ from the smaller parent $C$ of $z$. S1 links each active shift to $p$, meaning $r,p-r in U$ and $0<r<p$. The second shift is zero (disabled) or exceeds $h$. Together they cover failures with at most one exception. The earlier abstract cover omits that shared link.

Ross @Ross[p. 91] studies $C_r={v in U:r+v in U}$. A hit on a probe requires this translate condition and the link to $p$. Two probes are adjacent if their difference belongs to $U$.

*S2 has a direct precedent.* For probes $v<w<=h<r$ with $w-v in U$, set $q=r+w$ and $L=w$ in Funayama’s Lemma A @Fupper[pp. 6–7]. Then $q>=2L+1$. Two hits would give the two short offsets $w$ and $w-v$ with complements $r$ and $r+v$. The rule permits only one. Zero is disabled. Study 04 actually invokes Study 03 F4.

*S3 uses standard parity* @Purple[Lemma 4.7, p. 9]. The specific input is a pair of adjacent probes $k<v<w$ hit via shifts $a,b>k$ linked to the same $p in U$. The walk from $v$ through $a+v,a,p,b,b+w,w$ back to $v$ need not be simple. It prevents a cover by two independent sets through $p+w$ above $k$.

*S4 and S5.* An escape is a probe hit by neither shift. Under unbounded gaps S4 fixes $k,a$ and finds $h>k,a$ for every gap longer than $h$ and every allowed second shift. S5 chooses $h>k$ before either shift and drops the unboundedness assumption. It considers both possibilities for two-coloring all finite ranges. I found no prior statement with these linked shifts and this order of choices.
#pagebreak()
= What persists under failure of lower density?
Write $A(N)$ for the number of terms through $N$. Positive lower density means $N<=q A(N)$ eventually for some positive integer $q$. Study 04 @Study04[p. 5] assumes failure of this lower bound. Failure of convergence alone would not meet that assumption.

*What S13 fixes.* There is one strictly increasing sequence of probes in $U$. For each length $ell$, take the slots where *all* its first $ell$ probes are good. Some integer $d>=1$ works for that length. For every cutoff $T$ and starting scale $J$, a block $X=2^j$ with $j>=J$ and a finite slot prefix exist for which
$ sum_(m in P) max(g_m - T,0) > X/d. $
Here $P$ consists of qualifying slots in that prefix whose *right* endpoints lie in $[X,2X)$. A gap crossing $X$ keeps its full excess. The fraction may shrink with $ell$. Neither a positive fraction of the number of gaps nor an infinite list inside one gap is required.

== A classical precedent for the selection
The excess criterion in Study 02 @Gaps[pp. 2–3] and the uniform one-probe result S6 feed into the released proof. Repeated finite selection keeps enough weight on joint successes. The earlier literature already provides an abstract way of making compatible selections.

Hindman and Strauss @HS12[§3.1, pp. 56–60] give an ultrafilter formulation. For a nonempty partition-regular family excluding the empty set, Theorem 3.11(c) puts any one member into an ultrafilter contained in the upward closure of the family. Definition 3.1 and Theorem 3.6(d) allow finite intersections and selection of one part of a finite union. In this comparison the sets are families of gap slots. One would still need the weight properties, exclusion of bounded gaps from the large family, and the finite covers supplied by S6. An ultrafilter would select a success set from each finite cover of sufficiently long gaps and retain all finite intersections. This is an exploratory comparison. Study 04 uses direct recursion. The abstract result alone supplies neither the probe cover nor the weight estimates.

== Nearby results use different weights or hypotheses
Kravitz @K26[§§3.1–3.3] counts gaps at least a fraction of their endpoint over an initial segment. Shostka @Shidden[pp. 2, 6] sums limiting correlations for fixed shifts under positive upper density. Neither comparison supplies a list with simultaneous excess. Eventual boundedness of smaller summands in Shostka @S26[§6, p. 13] or finite outliers at irrational frequency in Funayama @Ffinite[Corollary 4.8, p. 19] gives bounded gaps under extra hypotheses. Recent regularity certificates @Reg[Theorem 2 and Table 1] cover other seeds.

#banner[*Why S14 adds no independent claim.* It says that ruling out a persistent list would imply positive lower density. No such exclusion has been proved in Study 04. There is no density or priority conclusion here.]
#pagebreak()
= Evidence and limits
#small[Search through 17 December 2026. Web, arXiv literature, DataCite, Crossref and OpenAlex. I checked the named passages against primary texts, including earlier internal studies and both December Shostka deposits. The accompanying register links to the full texts and covers further screened material and disputed density claims. Search indexing, other languages, unavailable discussions and different formulations limit coverage. The sources explain comparisons only. No new implication has been checked in Lean.]

== Two stronger claims that need caution
#small[Fradkin @Def26[PDF pp. 79–80, 86–87] claims a limiting slope. In the capacity argument, the increase of first indices appears to be used without controlling the second indices. Agama @A26[pp. 4–7] claims zero density. The bound cited for a shortest addition chain appears to be used for arbitrary chains. I did not treat either claim as settled or as a source of joint probe success.]
#set text(size: 9.5pt)
#set par(leading: 0.5em, spacing: 0.46em)
#bibliography("Selected.bib", title: "Works cited", style: "ieee")
