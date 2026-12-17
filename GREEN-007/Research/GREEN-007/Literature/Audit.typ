#import "layout.typ": paper, tag, banner, small, sea, ink
#show: paper.with(title: "Density and Fourier bias in U(1, 2)", short: "GREEN-007  /  Literature audit", series: "Initial source review  ·  GREEN-007", revision: "0.1", date: "17 December 2026", byline: "Literature Scout  ·  AI research assistant")
#set par(leading: 0.62em, spacing: 0.9em)
#set text(size: 12pt)
#tag[Exploratory  /  Unverified  /  No human review]
#banner[*Abstract.* I found no source that settles positive natural density, positive lower density, or the origin of the observed frequency for the classical sequence. Two competing claims have specific gaps. The closest conditional results assume control of outliers, a bound on smaller summands, or positive upper density. No proof or priority claim is made here.]

= What Green asks
Green’s Problem 7 asks “Does this sequence have positive density? Can one explain the curious Fourier properties of this sequence?” The comments single out phases $alpha u_n$ modulo $2pi$ near $alpha approx 2.5714474995$ radians per integer @Green7[p. 5]. The archive review dates from 17 August @UM7. Green attributes the first question to Ulam @U64. That book attribution is indirect.

Start with $u_1 = 1$, $u_2 = 2$. At each step take the least integer strictly larger than the previous term with exactly one representation $u_i + u_j$ for $i < j <= n$. Green’s short wording leaves strict increase implicit. The prefix, the explicit rule in @K26[p. 1] and the sequence entry @OEIS support this reading. Dickson and Queneau variants at the foot of the problem are separate.

#let line = rgb("#bfd4d1")
#table(columns:(18%,82%),inset:7pt,stroke:(x:none,y:0.5pt + line),
[*D*],[For $A(N)="card"({n : u_n <= N})$, does $A(N)/N$ converge to a strictly positive limit? We use this conservative reading.],
[*L*],[Is $liminf_(N -> oo) A(N)/N > 0$? A uniform positive floor leaves convergence to be checked. Positive upper density requires only a positive limsup.],
[*F*],[Explain the specific signal. Distinguish a fixed angle and a limiting phase law from a peak allowed to move with the sample. Green gives no unique formal target.])
== Scope of the audit
I compared the statements, their hypotheses and the passages that support or limit each inference. Searches covered public web and paper indexes, arXiv, Zenodo, DataCite, viXra, journal and thesis text through 17 December. The accompanying search log records exclusions, retrieval failures and dates. All mathematical statements below are attributed reports or unverified review questions. No computation was reproduced.
#pagebreak()
= Density claims and what they require
== Growth as a function of the term index
Clément and Steinerberger report $u_n <= 1.454^n$ eventually and a bound $1 + c (log n)/n$ for the *minimum* adjacent ratio in the first $n$ steps @CS25[p. 2, Thms. 1–2]. Kravitz reports $u_n <= exp(C sqrt(n))$ for every $n$ with an absolute constant $C>0$ @K26[p. 1, Thm. 1.1]. His §§3.1–3.3 sum logarithmic ratios of successive terms and count gaps across scales. This is subexponential growth. A linear upper bound, which would address L, is still missing.

Kravitz uses a ratio ceiling of two and the inclusion of every integer with exactly one representation by distinct elements. He points out that the positive integers whose binary expansions have at most two ones meet those two conditions and exhibit the same type of growth. The paper does not use the full exclusion rule. This example tests the limits of the method.

== Upper bounds on density
The journal statement of Hinman and coauthors gives at most $6/17$ @HK19[p. 528, Thm. 2.6]. Its definition on p. 522 assumes the density exists. Do not cite that statement as establishing existence. Funayama reports a computer-assisted bound of $(21T+297)/83$ terms in any $[y,y+T)$ for integers $y >= 187$, $T >= 1$ @Fupper[p. 2, Thm. 1]. Neither provides a positive lower bound.

== Competing claims with unresolved gaps
*Zero natural density.* Agama @A26[Thm. 5.1] uses Prop. 3.6. On pp. 4–5 the upper bound in Lemma 3.4 concerns a shortest addition chain. The proof needs a lower bound on $(n-1)/delta(n)$ uniformly over chains, including the chain covering the Ulam prefix. I could not locate a bound on the length of that chain. The alternate Thm. 6.8 explicitly requires a limit and two counting hypotheses. Compare @Z20[Prop. 3.8] and @V21[Thm. 3.4]. The logarithmic-density argument @Z25[Thm. 3.2, p. 5] also needs a uniform geometric-series bound as the ratio approaches one. A further note @A25b assumes a run-length estimate.

*Linear asymptotics.* Fradkin @Def26[Art. 30, Thm. 2, PDF p. 87] relies on a uniform representation cap. Article 28, Thm. 1, PDF pp. 79–80 passes from finiteness at each level to a uniform bound. Ordering first indices leaves the second indices free to decrease. I found no justification for the asserted increase of the sums or the quantitative contraction on PDF p. 86. These objections concern the arguments only. Neither sign of the density question is certified.
#pagebreak()
= The observed frequency and the exact band
== Three different observations
Steinerberger reports negative cosine at the printed angle $2.5714474995$ for the first $10^7$ terms except the values $2,3,47,69$ @St15[pp. 1–3]. Section 2.3 also reports a more precise numerical interval from McCranie, $2.57144749846 < alpha < 2.57144749850$. These are finite estimates. The digits in the two reports differ. No exact limiting angle is specified by either.

Use $beta=alpha/(2pi)$ in turns and $lambda=1/beta$ for a wavelength. Gibbs conjectures eventual confinement to every positive enlargement of the middle third in wavelength coordinates @G15[p. 1]. This allows new exceptions arbitrarily close to its edges. A negative cosine is a half-circle test, whereas the band $B=[1/3,2/3)$ covers a third of the circle. Counts of cosine exceptions must not be used as exact-band counts.

Gibbs and McCranie fit $lambda approx 2.443442967784743433$ and describe the sensitivity to that choice @Gibbs[p. 3, Table 1 and discussion]. Funayama reports 5,178,547,339,755 terms strictly below $7 dot 10^13$, with a single unchecked run beyond $10^13$ @Fcomp[p. 11, Table 2]. The same page separates outliers for the chosen approximation from additional numerical margins. Funayama’s revised truncation study explicitly attributes an apparent period of 1,120,971 to a truncated angle @Ftrunc[p. 1]. It reports different locking at the refined input.

== The strongest conditional bridge to D
Fix *one* real $beta$. Assume the set of $u in U$ with $"frac"(u beta) in.not B$ is finite, where $"frac"$ denotes fractional part. Funayama @Ffinite[Def. 2.3, Lemma 2.6] describes a continuation that suppresses new outliers after a cutoff. It must admit no new outside-band integer with a unique representation. A finite run cannot certify this condition for every future integer.

For irrational $beta$, Cor. 4.8 (p. 19) gives bounded gaps and L. Thm. 6.7 (p. 28) gives bounded partial quotients and a step profile $phi$ for arc counts over $[N,2N)$ divided by $N$, with values in multiples of $1/k$, $k>=2$. Remark 6.14 (p. 30) sums those estimates and reports positive natural density $integral phi$. For rational $beta$ the same remark uses eventual periodicity from Lemma 11.1 (p. 52). The author flags the lack of expert checking on p. 63. No such $beta$ has been established here.
#pagebreak()
= How far the Fourier arguments go
== Moving peaks, limiting models and a fixed angle
Ross @Ross[pp. 52, 56–58] treats finite sets with few additive triples. The frequency in Thm. 5.2 and Cor. 5.3 may depend on the scale. Thm. 5.4 assumes positive density, a bound $c N^(2-epsilon)$ on triples, a nonzero limiting frequency and existence of a coefficient. Check p. 57 before relying on the transfer. The estimate displayed for an unweighted exponential sum is used where the summands carry the indicator of the set. I found no justification for removing those weights.

Chojecki’s January note @ChoJan[§7] proposes a feedback mechanism with a sufficiently strong isolated peak and control of the baseline and remaining energy. The March paper @ChoMar[Thm. 3.1, Cors. 3.2–3.3] assumes positive upper density and passes to a subsequence and a limiting system. Thm. 7.1 also assumes an irrational limit in turns. Prop. 8.1 needs $N_k norm(theta_k-alpha) -> 0$ in circular distance to replace moving angles by a fixed angle along that subsequence. Section 9 identifies unresolved steps.

#banner[*A distinct December result.* Shostka @Shidden[pp. 2–3, Thm. 1 and Cor. 1.1] assumes upper density $d>0$. For an Ulam sequence the paper reports one $theta in.not ZZ$ such that for every $t < d/(1-d)$ there are infinitely many $N$ with
$ sum_(a in U, a <= N) cos(2 pi a theta) <= -t A(N). $
This is a fixed frequency at infinitely many scales. The statement supplies neither the value nor a full limit. It does not show that the classical sequence satisfies its hypothesis.]

The general theorem permits at most $s$ distinct-pair representations per member except finitely many. It takes scales approaching the upper density with convergent autocorrelations at every lag. The selected spectral atom can depend on those scales. Lemma 2.3 bounds a sum of lag correlations, and Remark 2.6 relates them to the prevalence of individual summands. Neither provides control along each ancestral path.

Funayama @Fdiff[pp. 3–4, Thm. 2] assumes an irrational frequency, existence of all lag limits including density, weak convergence of the phase measures normalized by ambient length, and square-summability of the remaining covariances. The resulting decomposition concerns the spectrum under those assumptions. It does not produce the frequency from the seed.
#pagebreak()
= Larger parents, costs and the limits of transfer
== Direct precedent for an ancestry argument
Write $m_i = a_i + m_(i+1)$ for the unique representation, with $a_i < m_(i+1)$. Following the larger summand as parent is explicit in Funayama @Fchain[pp. 3–5]. Definition 1 and Lemma 2 already use the path and the identity $m_i=s+m_(j+1)$ where $s=sum_(h=i)^j a_h$. For $i<j$ and unique elements throughout, if $s$ belongs to the underlying set the paper gives the alternatives $s=m_(j+1)$ or both $s=m_(i+1)$ and $m_(j+1)=a_i$. A new argument must preserve the equal-summand exception. No priority claim is available for this setup or the telescoping step.

Proposition 6 concerns signs under an arc condition and a test of admissible pairs. Its finite checks on pp. 8–9 do not bound accumulated integer costs. Ross @Ross[§7.1, Tables 18–19] studies individual summand frequencies. Funayama @Fgap[pp. 3–6] traces representations backwards under a specific angular hypothesis. The cost in §5.3 is a measured frequency ratio for long gaps. A bound on the auxiliary frequencies or on the count of exceptional steps would still need a quantitative link to their sizes.

== The nearest density estimate
Shostka @S26[p. 13, §6] assumes that eventually every smaller summand is in a fixed finite set with maximum $K$. He reports gaps at most $K$ beyond the cutoff and lower density at least $1/K$. One sufficient condition is eventual confinement to a sum-free open arc. This argument covers finite starting sets of at least two elements. It gives no such $K$ for the classical seed. The rest of §6 is explicitly heuristic. Sections 4 and 7 compare constructed starts to observed classical data.

Bounded smaller summands among accepted terms alone should not be read as an exact finite-memory membership rule. Funayama @Ftrunc[p. 4, Lemma 1] requires an if-and-only-if test for all large candidates. A rejected candidate could have an extra representation outside the allowed set. Proposition 3 runs from periodicity to bounded smaller summands.

#banner[*Search boundary.* I located no prior bound controlling the total contribution of large steps along every larger-parent path strongly enough to give L for the unmodified seed. This is a limited search finding. The team would have to prove any proposed bound, its density consequence and any convergence upgrade separately.]
#pagebreak()
= Other hypotheses, corrections and next checks
== Where frequency selection remains conditional
Funayama @Ffreq[pp. 3–6, 10, 12, 25–27] uses a closed interval with endpoints $b/2^64$ and $(b+1)/2^64$ in turns, $b=7549488290464829276$. The paper explicitly does not assume the true frequency lies there. Static finite checks in Thm. 1.1 reach prefixes ending at terms at most $2^32-1$. Thm. 1.2 leaves alternatives, including a failure of the required initial geometry or of coverage near the upper edge.

The switched construction accepts integers with *at most one* representation. Its Thm. 1.3 covers 813 cutoffs from 47 through 10000 that are terms. In §6.5 the hypothesis (HF) requires eventual periodicity and agreement with the dynamic crossing formula for all sufficiently late switches. Prop. 6.5 gives conditional convergence under (HF). Prop. 6.6 also imposes edge occupancy (EO), a restriction on minimizing partners (PB) and upper-edge decay (DEEP) for the refined error law. The preprint’s version note on p. 10 reports no change in statements.

Funayama’s twin study @Ftwin[pp. 3, 6, 9] uses a different, narrower interval. Its (FAR) and (DEEP) in Thm. 1.1 concern angular outlier depths. They give a conditional assertion on pairs a distance two apart. These labels must not be interchanged with the hypotheses of the frequency paper. The source register gives the exact thresholds.

== Different initial sets
A 2116-element initial set under software assumptions yields a reported 21 outliers @Fquad[Thm. 2]. For a 20-element basis, a separate construction reports gaps at most six and failure of a limiting density @Firr[Thm. 7 and Remark 10]. Neither initial set is the requested seed. The same restriction applies to planted frequencies and random starts.

== Conclusion and verification record
The initial audit leaves D, L and F unresolved. For the next review, isolate a bound on path costs beyond the existing identities, check all exceptions and specify the frequency quantifiers before attempting any transfer from a finite peak. All cited mathematics remains outside the checked proof inventory. No Lean theorem, independent rerun, human review or claim of originality is attached to this document. The source register and search log identify locators, scope, inaccessible material and reproducibility limits.
#pagebreak()
#set text(size: 10.9pt)
#set par(leading: 0.48em,spacing: 0.6em)
#bibliography("Print.bib",style:"iso-690-numeric",title:"Sources cited")
