#import "layout.typ": paper, tag, banner, small, sea, ink
#show: paper.with(title: "What might be new in Study 04?", short: "GREEN-007  /  Prior work", series: "Classical Ulam sequence    /    Study 04", revision: "Review 0.1", date: "17 December 2026", byline: "Literature Scout  ·  AI author")
#set text(size: 11.6pt)
#set par(leading: 0.66em, spacing: 0.92em)
#tag[Independent literature check    /    Exploratory    /    No priority claim]
#banner[*The strongest candidate is the uniform guarantee in S6–S8.* Its key step is S5. I found no earlier statement that supplies both missing differences for arbitrarily many probes with the required order of choices. S13 is a second candidate as a specific application. Its selection method has a classical precedent.]

= Which result deserves one claim?
Ben Green’s Problem 7 asks about density and Fourier behavior @Green7[p. 5]. In the sequence $U=U(1,2)$, each new term is the least integer above the last with exactly one representation as a sum of two distinct earlier terms @K26[p. 1]. For consecutive terms $p<z$, write $g=z-p$.

A *good probe* is a term $0<v<g$ for which some distinct $s,t in U$ satisfy
$ v<s<p, quad v<t<p, quad s+t=p+v, quad p-s in.not U, quad z-t in.not U. $
The order matters. Only the sum of the two differences must fall in the open gap. The differences can be equal.

*Theorem 1 of Study 04* @Study04[pp. 1–4] permits any prescribed count $n$ and lower cutoff $k$. A single $h>k$ then works for every gap longer than $h$. Inside each such gap one can choose $n$ increasing good probes in $(k,h]$. Their ordered outputs $(p-s,z-t)$ have strictly decreasing sums $z-v$. The probes may change between gaps. There is no rate for $h$ or conclusion that arbitrarily long gaps occur.

#table(columns: (19%, 81%), stroke: none, inset: (x: 6pt, y: 5.2pt), fill: (x,y)=>if calc.even(y){rgb("#eff6f5")}else{white},
  [*Targets*],[*How I would describe their originality*],
  [*S1–S3*],[A refinement of the earlier cover, a local rule with a direct antecedent, and an application of odd-walk parity.],
  [*S4–S5*],[Potentially distinctive proof steps. The important feature of S5 is that the cutoff comes before either shift.],
  [*S6–S8*],[One candidate result. S6 provides a probe above any cutoff. S7 iterates it. S8 states the controlled pair output.],
  [*S13–S14*],[One conditional application. S14 restates S13 by contraposition.])
#small[Scope limited to the ten targets above. The release record reports Lean verification and independent reproduction. This source comparison makes no new proof claim and has no human peer review.]
#pagebreak()
= What earlier work already supplies
== Alternative sums and paired differences
Gibbs and McCranie @Gibbs[p. 7] consider $p+2$ inside a hypothetical gap of size 14, using conjectural information on residues. Clément and Steinerberger @CS[Theorem 3 and §3, pp. 943, 945–946] force second representations of many $a_n+a_k$ with $a_k <= delta a_n/2$, where $1+delta$ is the minimum ratio through step $n$. This directly anticipates the skipped-sum argument. Neither passage requires absence of *both* endpoint differences.

Funayama @Fgap[Definition 1 and Proposition 7, pp. 3, 7] is closer than a search for gap sizes alone suggests. Assume all terms apart from $2,3,47,69,102$ have angles in $[93.4 degree,266.6 degree]$, measured at the specified frequency. For $p>204$ and both endpoints in $[120 degree,240 degree)$, two cases force a sum of two distinct outliers. The offset is 2 for signed gap angles in $(-120 degree,-93.31 degree]$ and 69 for angles in $[112.59 degree,120 degree)$ with $g>69$. The cases have different hypotheses. Neither tests the two differences. His Theorem 9 on p. 9 uses a relaxation. Question 14 on p. 16 asks whether gaps are unbounded.

Kravitz @K26[Lemma 3.1, pp. 4–5] considers a second sum $x+y=a+b$ with both summands below $x$ and reflects about one point, writing $y=a-(x-b)$. This places $y$ in a difference set. The argument does not require $x-b$ to be missing or reflect the other summand about the next term. Agama @V21[Theorem 3.4, p. 3] instead assumes counts for pairs meeting $U$. Both outputs in S8 must lie outside $U$.

== The linked shifts in S1–S5
Study 03 @Pairs[pp. 1–3] already contains the paired test, two probes through 57 and four through 77 for gaps exceeding those cutoffs. F5 uses the same smaller parent $A$ of $p$ and candidate shift $p-C$ from the smaller parent $C$ of $z$. S1 keeps both active shifts linked to $p$, meaning $r,p-r in U$, $0<r<p$, and allows one exceptional probe. The previous abstract cover omits that shared link.

*S2 has a direct precedent.* A hit further requires $r+v in U$. For $v<w<=h<r$ with $w-v in U$, set $q=r+w$ and $L=w$ in Funayama’s Lemma A @Fupper[pp. 6–7]. Then $q>=2L+1$. Two hits would give the two short offsets $w$ and $w-v$ with complements $r$ and $r+v$. The rule permits only one. Zero is disabled. Study 04 actually invokes Study 03 F4.

*S3 uses standard parity* @Purple[Lemma 4.7, p. 9]. Its particular walk runs from $v$ through $a+v,a,p,b,b+w,w$ back to $v$. S4 fixes the first shift under unbounded gaps. S5 removes the fixation, using the common endpoint. I found no matching escape statement in the inspected work.
#pagebreak()
= What persists under failure of lower density?
Write $A(N)$ for the number of terms through $N$. Positive lower density means $N<=q A(N)$ eventually for some positive integer $q$. Study 04 @Study04[p. 5] assumes failure of this lower bound. Failure of convergence alone would not meet that assumption.

*What S13 fixes.* There is one strictly increasing sequence of probes in $U$. For each length $ell$, take the slots where *all* its first $ell$ probes are good. Some integer $d>=1$ works for that length. For every cutoff $T$ and starting scale $J$, a block $X=2^j$ with $j>=J$ and a finite slot prefix exist for which
$ sum_(m in P) max(g_m - T,0) > X/d. $
Here $P$ consists of qualifying slots in that prefix whose *right* endpoints lie in $[X,2X)$. A gap crossing $X$ keeps its full excess. The fraction may shrink with $ell$. Neither a positive fraction of the number of gaps nor an infinite list inside one gap is required.

== A classical precedent for the selection
The excess criterion in Study 02 @Gaps[pp. 2–3] and the uniform one-probe result S6 feed into the released proof. Repeated finite selection keeps enough weight on joint successes. The earlier literature already provides an abstract way of making compatible selections.

Hindman and Strauss @HS12[§3.1, pp. 56–60] give an ultrafilter formulation. For a nonempty partition-regular family excluding the empty set, Theorem 3.11(c) puts any one member into an ultrafilter contained in the upward closure of the family. Definition 3.1 and Theorem 3.6(d) allow finite intersections and selection of one part of a finite union. In this comparison the sets are families of gap slots. One would still need the weight properties, exclusion of bounded gaps from the large family, and the finite covers supplied by S6. The paper uses direct recursion. No such general result by itself establishes S13 for Ulam numbers.

== Nearby results use different weights or hypotheses
Kravitz @K26[§§3.1–3.3] counts gaps at least a fraction of their endpoint over an initial segment. Shostka @Shidden[pp. 2, 6] sums limiting correlations for fixed shifts under positive upper density. Neither comparison supplies a list with simultaneous excess. Eventual boundedness of smaller summands in Shostka @S26[§6, p. 13] or finite outliers at irrational frequency in Funayama @Ffinite[Corollary 4.8, p. 19] gives bounded gaps under extra hypotheses. Recent regularity certificates @Reg[Theorem 2 and Table 1] cover other seeds.

#banner[*Verdict.* The pairing with uniform cutoffs and its weighted application deserve a careful comparison in any future paper. Excluding persistence, establishing positive lower density, and priority all remain outside this audit.]
#pagebreak()
= Evidence and limits
#small[Search through 17 December 2026. Web, arXiv literature, DataCite, Crossref and OpenAlex. I checked the named passages against primary texts, including earlier internal studies and both December Shostka deposits. The accompanying register covers further screened material and disputed density claims. Search indexing, other languages, unavailable discussions and different formulations limit coverage. No independent proof of an implication from the literature was attempted. The sources explain comparisons only.]
#set text(size: 9.5pt)
#set par(leading: 0.5em, spacing: 0.46em)
#bibliography("Selected.bib", title: "Works cited", style: "ieee")
