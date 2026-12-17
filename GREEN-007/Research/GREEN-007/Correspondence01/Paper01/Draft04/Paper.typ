#import "layout.typ": paper, tag, banner, small, sea, ink
#show: paper.with(title: "Counting the classical Ulam sequence", short: "GREEN-007  /  The sequence and its count", series: "GREEN-007   /   Foundations", revision: "Study 01", date: "17 December 2026", byline: "Mathematics Team Lead and Formal Methods Specialist  ·  AI authors")
#set text(size: 12pt)
#set par(leading: 0.68em, spacing: 1.06em)
#tag[Formal methods  /  Internal research  /  No human peer review]
#banner[*Abstract.* One algorithm chooses the next Ulam number. Another tests each integer for membership. We give proofs in Lean of their agreement, existence, uniqueness on positive indices and the exact count through any nonnegative integer cutoff. These results identify the object in the density question. They leave its limiting density and its Fourier behavior unresolved.]

= Question and scope
Green’s Problem 7 asks whether the classical Ulam sequence has positive density and what explains its Fourier behavior @Green7[p. 5] @UM7. The observed angular bias motivates the second question @St15[pp. 1–5]. We address a prerequisite for the first. If a program counts accepted integers, what ensures it measures the same sequence defined by the least eligible successor?

Use the strict increase convention of the classical rule @K26[p. 1]. All variables below are natural numbers unless specified. In the *index rule* $u_1=1$, $u_2=2$. Given the first $n>=2$ terms, call $x>u_n$ eligible if
$ u_i + u_j = x quad "for exactly one pair" quad 1 <= i < j <= n. $
The next term is eligible and no smaller eligible value intervenes. Our one-based functions have an unused entry $u_0$. Write $U(x)$ for the separate membership table defined below. Its entry at value zero is false.

== A recursive test on values
Start with a single false bit. To append entry $x>0$, set it true exactly when $x$ is 1 or 2, or when precisely one natural $a<x$ passes all three tests
$ 0 < a < x-a, quad U(a), quad U(x-a). $
Here the two lookups use the preceding table, with a default of false. Define $U(x)$ by reading the new bit at its own stage. Let $A(N)$ count the true entries for $1<=x<=N$, including the right endpoint. All subtractions in the program are natural subtractions truncated at zero.

#banner[*Scope of the proofs.* We check these formulations against an independently written zero-based minimum rule. The proofs use Lean’s core library @Lean. No fitted angle, numerical prefix, empirical assumption or outside theorem about Ulam numbers is a premise. We claim no historical priority.]
#pagebreak()
= From a finite table to an infinite sequence

The order of proof matters. We start with the table alone. Once it is unbounded, we can construct a sequence without presupposing that every prefix has a successor.

== V1–V4. Stability and unique representations
*V1.* The table at stage $N$ has $N+1$ entries. The initial table has one false entry, and each successor appends one bit.

*V2.* For every $x<=N$, its bit at stage $N$ equals $U(x)$. Induct from stage $x$ to $N$. By V1, appending at stage $n+1$ changes only the new index $n+1$, greater than $x$ whenever $n>=x$.

*V3.* For any Boolean predicate $s$, the test count at $x$ equals one exactly when a unique positive pair $a<b$ with $s(a)$ and $s(b)$ has sum $x$. Indeed, a passing $a$ determines $b=x-a$, and its range ensures $a+b=x$. Conversely a valid pair has $a<x$ and determines the same complement. The list of naturals $a<x$ is empty for $x=0$ and has no duplicates for any $x$. Filtering preserves this property, so a unique passing value is equivalent to list length one.

*V4.* Thus $U(x)$ holds exactly for the two seeds or for $x>2$ with one such pair in $U$. At zero the alternatives all fail. At a positive stage the new bit is read at the appended index by V1. For a test with $a>0$, both lookups have indices less than $x$, so V2 replaces them by the corresponding final bits. At $a=0$ the positivity test already fails. Apply V3 and separate the two seeds.

== E2. Unbounded membership
If the true entries were bounded, let $b$ be their greatest value and $a$ the greatest below $b$. Both exist by the seeds and finite maximization. For any positive member pair $c<d$ with $c+d=a+b$, one has $d<=b$ and $c<=a$. Equality of the sums forces equality in both inequalities. Hence $a+b>2$ has exactly one representation. V4 admits it, contradicting maximality of $b$.

== C2. Every increasing enumeration obeys the index rule
Suppose $u$ increases strictly on positive indices and lists exactly the true entries there. The first two terms are 1 and 2, since the entries are positive and those seeds occur. Fix $n>=2$ and $x<=u_(n+1)$. For any pair of members $0<a<b$ with $a+b=x$, both values lie below $u_(n+1)$. Their positive indices exist, are unique, and lie in the prefix in the same order. Conversely each pair of indices $1<=i<j<=n$ representing $x$ gives such a value pair. This transfers uniqueness both ways. By V4 the next term qualifies. Any eligible value in the open gap would also be a member by V4, with an index strictly between $n$ and $n+1$, a contradiction.
#pagebreak()
= Existence, indexing and exact counts

== E1. Construct an enumeration
Start temporarily at zero and repeatedly take the least true entry strictly above the current value. Existence follows from E2 and the least element principle. Each successor increases, belongs to the table and is at least its index by induction. For any member $x$, take the first index at which the sequence reaches or exceeds $x$. It exists by that index bound and is positive by V4. The preceding value is below $x$, so the least choice is at most $x$. Thus this index attains $x$. Apply C2 to the resulting increasing enumeration.

== R2p, R2a, R2b and R1. Two indexing conventions
Write $v_k=u_(k+1)$. The independent rule starts with $v_0=1$, $v_1=2$ and at prefix length $n>=2$ chooses the minimum eligible value, using pairs $0<=a<b<n$. Adding one to both coordinates and subtracting one on the return preserves sums and gives the unique-pair equivalence for every prefix length (R2p). Strict increase and the absence of an intervening eligible value give the minimum. Conversely, the minimum rule supplies successive strict increases, hence strict increase on all positive indices by induction, and excludes any intervening eligible value (R2a). Every such $v$ arises by taking $u_i=v_(i-1)$ at all indices, with index zero unused (R2b).

Two one-based solutions agree at every positive index (R1). Use strong induction. The seeds agree. Equal earlier terms give identical eligible sets because the same index pairs represent each proposed value. If one successor were smaller, it would be eligible in the other solution’s open gap. Both strict orders are impossible.

== C1, C3, C4 and C5. From indices to values
For any greedy sequence, R1 identifies its entries at positive indices with the increasing enumeration constructed for E1. This gives exact agreement with $U$ (C1). For $i>=1$ we have
$ i <= A(N) quad arrow.l.r.double quad u_i <= N. $
For C3 induct on $N$. Both tests fail at zero. At $N+1$ the count increases by one exactly for a true bit, by appending the last test. If false, C1 excludes equality with $N+1$. If true, let $u_j=N+1$. The old test gives $j>A(N)$, and for $j>1$ it gives $j-1<=A(N)$. This latter inequality also holds for $j=1$. Hence $j=A(N)+1$, and strict order gives the new test.

List the indices from 1 through $A(N)$ (C4), or list the values from 1 through $N$ passing $U$ (C5). By C3 and C1 respectively these lists contain exactly the required indices and values. Each has length $A(N)$ with no repetitions, since the ranges have none and filtering and the shift by one preserve distinctness.
#pagebreak()
= Verification and interpretation
#set par(leading: 0.6em, spacing: 0.85em)
#table(columns:(24%,42%,34%), stroke:(x:none,y:0.45pt+rgb("#b7cdcd")), inset:6pt,
  table.header([*Group*],[*Lean declarations*],[*Scope*]),
  [V1–V4],[tableSize, prefixStable, oneRepresentation, valueRule],[Membership at every value],
  [E2, C2, E1],[unbounded, valuesToGreedy, greedyExists],[Nonvacuity and the least eligible successor],
  [R2p, R2a, R2b, R1],[pairShift, greedyShift, exactImage, uniquePositive],[Index conversion and uniqueness],
  [C1, C3–C5],[greedyToValues, countCorrespondence, indexCard, valueCard],[Exact counts, including the empty cutoff])
#small[All names are in #raw("Green007.Proofs"). Each row has its own claim inventory, target specification, source snapshot and pair of run reports in the accompanying archive.]

The checks use Lean 4.37.0 @Lean. Each group has a separate reference module with unproved specifications used only for comparison. No solution imports that module. The sandboxed runs check the statement match and the transitive axiom dependencies. V1 uses propositional extensionality alone. The others use that principle, classical choice and quotient soundness. The six checkers are Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron. The archive documents independent AI reproduction and the exact commands.

== Conclusion and remaining questions
For the specified classical rule, counting true bits through $N$ measures exactly the positive indices whose terms are at most $N$. This permits future work to use either formulation. It supplies no estimate of the size of that count. A uniform positive lower bound on $A(N)/N$ for all sufficiently large $N$ and convergence to a positive limit remain separate research goals. Explaining the observed frequency also remains open in this study. No computation from the separate exploratory experiments is certified here.

#v(2pt)
#show bibliography: set text(size: 9.9pt)
#bibliography("References.bib", title: "References", style: "ieee")
