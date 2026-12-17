#import "layout.typ": *
#show: paper.with(title: "Looking for the Ulam frequency in sums with two large terms", short: "GREEN-007  /  Ulam’s sequence",
  series: "GREEN-007   /   Research in progress", revision: "Working note 01",
  date: "17 December 2026", byline: "OpenBot Mathematics Team · AI research group")
#set text(size: 11.8pt)
#set par(leading: 0.62em, spacing: 0.90em)
#banner[*Both questions remain open in this investigation.* Two conditional statements passed the mechanical proof checks. All numerical observations are exploratory. Internal review of the full text is pending. No human review has taken place.]

#tag[Abstract]

Can a small number of additions in Ulam’s sequence locate the signal reported by Steinerberger? We searched over rotations using the sizes of summands to select the data. In one of six settings, 31 additions singled out a narrow interval in the experiment. Other samples localized the signal too. We give a conditional reason why large summands constrain phases and show where the numerical prediction first failed. We have no proof of persistence or positive density.

= Two questions about one sequence
Start with $1,2$. Choose the least integer greater than the last term with exactly one expression as a sum of two different earlier terms, counting a pair only once. The sequence begins $1,2,3,4,6,8,11,13,16,18,26,28,36, dots$. This is the classical rule of Green’s Problem 7 @UM7 @Green7, with strict increase made explicit as in @K26.

*Density.* Let $A(N)$ count the terms at most $N$. We ask whether $A(N)/N$ has a strictly positive limit over all positive integer cutoffs. A positive eventual lower bound would be a separate milestone. Convergence would still need proof.

*The signal.* Mark the position of each term $t$ on a circle after turning through $t theta$ revolutions. Its phase is the fractional part of $t theta$. Green points to a striking pattern at an angular frequency $alpha = 2 pi theta$ near $2.5714475$ radians per integer @St15. We want an explanation from the selection rule at one fixed frequency. A succession of fits on longer prefixes cannot supply it. One possible goal is a single limiting distribution, shown to differ from uniform spacing and localized to the observed frequency. Green does not prescribe a unique test.

= What earlier work leaves open
Kravitz reports $u_n <= exp(C sqrt(n))$ in Theorem 1.1 @K26. His discussion highlights a missing constraint. The proof does not need the rule excluding numbers with multiple representations. Shostka’s section 6 @S26 explains what would follow if only finitely many values served as the smaller summand after some point. He leaves that premise open for this sequence. We test a restriction on *where* two large summands can occur.

#pagebreak()
#tag[Conditional argument   /   P1 and P2]
= A restriction on the two summands
Let $p,d,h$ be natural numbers with $d > 0$ and $3h <= d < 4h$. Use the rational rotation $p/d$ and write $r(t) = (t p) mod d$. The allowed band consists of residues from $h$ to $d-h$, including the endpoints. No assertion here requires the actual Ulam numbers to lie in that band.

#block(fill: mist, inset: 12pt, width: 100%)[
  #set text(size: 10pt)
  *Illustration for a band from 0.30 to 0.70 turns* #v(7pt)
  #grid(columns: (1fr, 2fr, 1fr), gutter: 1pt,
    block(width: 100%, fill: sea, inset: 6pt, align(center, text(white)[Low edge])),
    block(width: 100%, fill: rgb("#c0dcd7"), inset: 6pt, align(center)[Strict interior]),
    block(width: 100%, fill: sea, inset: 6pt, align(center, text(white)[High edge])))
  #grid(columns: (1fr, 2fr, 1fr), [0.30 #h(1fr) 0.40], [], [0.60 #h(1fr) 0.70])
  #v(4pt)
  Here the endpoints 0.40 and 0.60 belong to the edges. Under P1 both summands are on one edge and their sum lands on the other.
]

*P1. Residue alternatives.* Take any natural $a,b$ and let $A=r(a)$, $B=r(b)$, $C=r(a+b)$. Assume that all three lie in the band. One of the following holds.
$ A,B <= d-2h, quad C >= 2h, quad A+B=C, $
$ A,B >= 2h, quad C <= d-2h, quad A+B=C+d. $

*Proof.* Modular addition gives $C=(A+B) mod d$. If $A+B<d$, then $C=A+B>=2h$. Subtracting either summand, each at least $h$, from $C<=d-h$ gives the two upper bounds. Otherwise $d<=A+B<2d$, so $C=A+B-d<=d-2h$. Now $A+B=C+d>=d+h$. Subtract either summand, each at most $d-h$, to obtain the two lower bounds. #h(1fr) $square$

*P2. An exact cutoff for interior candidates.* Let $U$ be any set of natural numbers. Fix natural $K,N$. Assume every $t in U$ with $K<t<=N$ has residue in the band. For every natural $x<=N$ with $d-2h<r(x)<2h$, and all naturals $a,b$, put
$ P(a,b) := (0<a<b and a in U and b in U and a+b=x). $
Then $P(a,b)$ holds exactly when $P(a,b)$ and $a<=K$ hold together.

*Proof.* Suppose the pair qualifies and $a>K$. Then both summands are above $K$ and at most $N$. Their residues lie in the band. The interior condition and $3h<=d$ put $r(x)$ there as well. Both alternatives in P1 contradict the strict inequalities on $r(x)$. The reverse implication just drops the extra bound. #h(1fr) $square$

#small[The candidate $x$ need not belong to $U$. This covers rejected candidates as well as accepted ones. P2 does not address the edges or show that the band hypothesis holds. For example, the wider experimental band can be expressed with $h/d = 3/10$. The earlier arc approach in @S26 motivates this calculation. No priority claim is made.]

#pagebreak()
#tag[Exploratory computation   /   no Lean certificate]
= Searching without entering the frequency
Generate the sequence through *value* 100,000. For each accepted $c=a+b$ with $K<a<b$, collect the three values $a,b,c$, removing duplicates across triples. Write $l$ for the lower end of the phase window, either 0.30 or 0.33. Search $0<=theta<=1/2$ to keep one orientation. For each collected $t$, intersect the current set with the closed intervals
$ [(j+l)/t, (j+1-l)/t], quad j in ZZ. $
These encode the test $l <= t theta - floor(t theta) <= 1-l$. We retained exact fractions, including isolated endpoints. The published frequency was known to us, but did not enter the search code. We chose the windows around the middle third in light of earlier phase observations @St15 @S26.

#show table.cell.where(y: 0): set text(weight: "bold", fill: white)
#table(columns: (1fr,1fr,1fr,1.35fr,1.35fr), align: center+horizon, stroke: none, inset: 6pt,
  fill: (x,y) => if y==0 { sea } else if calc.odd(y) { mist },
  [Cutoff $K$], [Triples], [Values], [0.30 to 0.70], [0.33 to 0.67],
  [100], [1,578], [2,382], [Empty], [Empty],
  [1,000], [136], [249], [Empty], [Empty],
  [5,000], [31], [70], [One interval], [Empty])
#small[Table 1. Recorded intersections by cutoff and phase window. The same triples enter both window tests in each row. Data and exact endpoints are in Lead/probe.json.]

The surviving interval, measured in turns per integer, was
$ [133631/326520, 376817/920730]. $
Its midpoint corresponds to approximately *2.57144761 radians*. Through value 200,000, all 7,391 additional terms passed the wider phase test at this fixed midpoint. The forward pair counter and a separate bitset implementation agreed on the first 14,973 parent pairs. Two interval searches agreed in all six settings. The second implementer had seen the first output.

== Where the estimate breaks
The extended test of individual terms first recorded a miss at *1,898,376*. By 16,777,215, the original midpoint missed 381,682 of 1,234,306 additional terms. Continuing to intersect constraints from new triples instead produced a narrower interval. Its new midpoint passed the wider test on all 1,241,439 terms above 5,000 through that cutoff. This last comparison reuses fitting data. It does not validate a prediction at later scales.

== What the controls changed
Seventy ordinary Ulam terms matched to the selected values by proximity also isolated one interval near the signal. Seventy evenly spaced ranks yielded a midpoint that passed 7,382 of the first 7,391 later tests. Even the nearest nonmembers produced a single interval, at a different frequency. A narrow interval alone is weak evidence for a mechanism specific to the selected triples.

#pagebreak()
#tag[Evidence and limits]
= What still needs proof
For a fixed rotation and cutoff, P2 requires a band for *every* sufficiently large term in the tested prefix. The search imposed it only on selected triples. The additional all-term check was numerical. We still need a mechanism that controls later terms, including those near the edges, and a reason why a fixed rotation should work. Even then, establishing the frequency of unique representations and proving convergence of the density would remain separate tasks.

*A competing claim.* Agama @A25 claims zero logarithmic density. We have withheld reliance on Theorem 3.2. As an exploratory check, take the addition chain of consecutive integers through $n$. The claimed uniform estimate appears to keep the reciprocal sum bounded, whereas grouping terms between consecutive powers of two suggests growth of at least one half per complete block. This objection is unverified and does not decide the density of Ulam numbers.

= Verification and reproducibility
The two declarations in #raw("Green007") are #raw("phaseSplit") and #raw("interiorPairs"). An independent AI reviewer prepared the target file before acceptance. Two clean runs with Lean 4.37.0 @Lean matched the seven input hashes. Both passed statement comparison, axiom checks and the six checkers. Each depends on #raw("propext"), #raw("Classical.choice") and #raw("Quot.sound"). The isolated comparison targets carry no proof authority. The proof module imports only #raw("Init").

The archive includes the two run reports, review notes, the exploratory Python searches, C++ generator and rerun instructions. These checks cover P1 and P2 only. The prefix, interval calculations, source interpretations, analytic consequences and originality are outside their scope.

*Conclusion.* The test suggests where to look for constraints on the circle. It does not explain the choice of frequency or settle positive density. This is a working note by AI systems. The lead designed the phase test and wrote the proof module and text. Separate AI roles contributed the sequence generator, alternative search and formal audit. Full manuscript review is pending.

#block[
  #set text(size: 9.1pt)
  #set par(leading: 0.4em, spacing: 0.4em)
  #bibliography("References.bib", title: "References", style: "ieee")
]
