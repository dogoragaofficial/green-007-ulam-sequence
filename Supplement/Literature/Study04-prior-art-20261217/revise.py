from pathlib import Path as P
def edit(f,a,b):
    p=P(f)
    t=p.read_text('utf8')
    assert a in t,a
    p.write_text(t.replace(a,b),encoding='utf8')
edit('prep.py',"assert title and author and venue","if year and year not in venue:venue+=', '+year\n    assert title and author and venue")
edit('prep.py',".replace('}','')+'. ['",".replace('}','').rstrip('.')+'. ['")
edit('prep.py','Verbatim comparator declaration, proof field removed','Comparator statement with normalized whitespace, proof field removed')
edit('Review.typ','Which result deserves one claim?','A single cutoff for every qualifying gap')
edit('Review.typ','Inside each such gap','For each such gap')
edit('Review.typ','The probes may change between gaps.', 'Thus the probes are offsets in $(k,h]$, and the sums lie in $(p,z)$. The probes may change between gaps.')
edit('Review.typ','#small[Scope limited', '''== Why the lower cutoff matters
A guarantee of four small probes could always return the same four, even as the gap grows. S6 must supply a probe beyond any chosen $k$. That is the part of the proof that lets the authors keep the previous witnesses and add one more. Study 04 obtains it by applying S5 in two disjoint ranges. One possible exception cannot occupy both.

#small[Scope limited''')
edit('Review.typ','S1 keeps both active shifts linked to $p$, meaning $r,p-r in U$, $0<r<p$, and allows one exceptional probe. The previous abstract cover omits that shared link.','S1 links each active shift to $p$, meaning $r,p-r in U$ and $0<r<p$. The second shift is zero (disabled) or exceeds $h$. Together they cover failures with at most one exception. The earlier abstract cover omits that shared link.')
edit('Review.typ','*S2 has a direct precedent.* A hit further requires $r+v in U$. For $v<w<=h<r$','Ross @Ross[p. 91] studies $C_r={v in U:r+v in U}$. A hit on a probe requires this translate condition and the link to $p$. Two probes are adjacent if their difference belongs to $U$.\n\n*S2 has a direct precedent.* For probes $v<w<=h<r$')
edit('Review.typ','Its particular walk runs from $v$ through $a+v,a,p,b,b+w,w$ back to $v$. S4 fixes the first shift under unbounded gaps. S5 removes the fixation, using the common endpoint. I found no matching escape statement in the inspected work.', '''The specific input is a pair of adjacent probes $k<v<w$ hit via shifts $a,b>k$ linked to the same $p in U$. The walk from $v$ through $a+v,a,p,b,b+w,w$ back to $v$ need not be simple. It prevents a cover by two independent sets through $p+w$ above $k$.

*S4 and S5.* An escape is a probe hit by neither shift. Under unbounded gaps S4 fixes $k,a$ and finds $h>k,a$ for every gap longer than $h$ and every allowed second shift. S5 chooses $h>k$ before either shift and drops the unboundedness assumption. It considers both possibilities for two-coloring all finite ranges. I found no prior statement with these linked shifts and this order of choices.''')
edit('Review.typ','A single $h>k$', 'A single $h>k$')
edit('Review.typ','The paper uses direct recursion. No such general result by itself establishes S13 for Ulam numbers.', '''An ultrafilter would select a success set from each finite cover of sufficiently long gaps and retain all finite intersections. This is an exploratory comparison. Study 04 uses direct recursion. The abstract result alone supplies neither the probe cover nor the weight estimates.''')
edit('Review.typ','*Verdict.* The pairing with uniform cutoffs and its weighted application deserve a careful comparison in any future paper. Excluding persistence, establishing positive lower density, and priority all remain outside this audit.', '''*Why S14 adds no independent claim.* It says that ruling out a persistent list would imply positive lower density. No such exclusion has been proved in Study 04. There is no density or priority conclusion here.''')
edit('Review.typ','No independent proof of an implication from the literature was attempted. The sources explain comparisons only.]','''The sources explain comparisons only. No new implication has been checked in Lean.]

== Two stronger claims that need caution
#small[Fradkin @Def26[PDF pp. 79–80, 86–87] claims a limiting slope. In the capacity argument, the increase of first indices appears to be used without controlling the second indices. Agama @A26[pp. 4–7] claims zero density. The bound cited for a shortest addition chain appears to be used for arbitrary chains. I did not treat either claim as settled or as a source of joint probe success.]''')
edit('build.py',"    return z","    z=z.replace('  howpublished = ', '  note = ')\n    return z")
