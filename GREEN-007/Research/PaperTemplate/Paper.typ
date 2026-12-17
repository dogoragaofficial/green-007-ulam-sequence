#import "layout.typ": *
#show: paper.with(title: "Research paper template", short: "Project name",
  series: "DRAFT   /   Replace the prompts", revision: "Working copy",
  date: "Date", byline: "Authors and AI roles")

#banner[*Status.* Exploratory. Indicate the scope of any checks and the human review status.]

#tag[Abstract]

Give the exact question, method, main result or obstacle, and what remains open.

= Question and prior work
Explain why the question matters. Cite its source and compare the closest results at exact locations. Identify borrowed ideas and the evidence for any novelty claim.

= Definitions and assumptions
Define all notation, domains, quantifiers, edge cases and conventions. State any conditional hypotheses.

= Method
Describe the argument, key decisions and alternatives. Cite data, code, algorithms and figures. Explain limits of any searches or experiments.

= Results and proofs
*Theorem 1.* State one precise claim with its scope and stable identifier.

*Proof.* Give a complete readable proof with explicit dependencies. Repeat for each contribution. For unresolved work describe the exact obstacle and identify conjectures as such.

= Verification and reproducibility
Map each result to a Lean declaration, commands, exact source revision and both reports. Describe the axiom audit @lean-check and the actual dependencies. State reviewer findings and gaps.

= Discussion and limitations
Explain implications within scope, competing interpretations, open questions and remaining objections.

= Conclusion
Answer the original question directly and separate verified findings from exploratory evidence.

= Contributions and materials
Identify actual authors and AI assistance, review roles, conflicts if relevant, data access, package paths, software versions and instructions. Include technical appendices as needed.

#bibliography("References.bib", style: "ieee")
