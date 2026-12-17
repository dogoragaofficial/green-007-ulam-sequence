# Mathematics team · Verification standard

A finished mathematical contribution must have a complete Lean 4 proof and a separate, successful reproduction. This applies to solutions, partial results, lemmas, bounds, reductions, equivalences, counterexamples and computation-based conclusions. It applies even when the main problem stays open.

The documentation and final paper requirements below are mandatory alongside the proof checks. Start with `PaperTemplate/README.md` before research begins.

## Before proving

1. The Lead records the original problem, source, hypotheses, scope and every mathematical claim intended for the report. Give each claim its own fully qualified theorem name in `claims.json`. Split logically distinct claims. Evidence for one claim never certifies another.
2. The Reviewer independently translates or checks the statement in `Challenge.lean` against the original. Check domains, quantifiers and order, exceptional cases, conventions, implicit arguments, instances and definitions. Inspect whether hypotheses are consistent and whether the conclusion was assumed, weakened or made vacuous. Work from the question itself. Record the approved reference and its hash before accepting a proof. Review any later change afresh.
3. The Literature Scout verifies sources and scope. The Counterexample Hunter checks edge cases and alternative interpretations. A library result can discharge an obligation only when Lean checks the application with all hypotheses. A paper, heuristic or numerical search can guide discovery but cannot fill a proof gap.

## Proof and check

- The Architect and Formal Methods Specialist prepare `Solution.lean` independently of the reference. Never import Challenge into the solution or vice versa. Share only vetted definitions. The reference serves as a target. If using the comparator convention of an unproved target in Challenge, isolate it from all proof dependencies and identify it as a specification. No proof placeholders in the submitted solution or its proof chain.
- Prove every required step or use a checked library lemma. For computation supply a proof term or certificate checked by the kernel for the precise scope. Disallow unchecked external results, custom axioms, admissions, native trust, disabled kernel checks, skipped goals or suppressed failures. Allow at most Lean's standard foundations `propext`, `Quot.sound` and `Classical.choice`. Report actual axiom dependencies per theorem with `#print axioms`.
- Pin Lean and every dependency. Inspect the Lake configuration, reference, imports and dependency revisions before running. Start with a fresh source copy. Run the sandboxed `lake comparator --paranoid --json` process below. Require statement and definition matching, transitive axiom checks and success from the default, paranoid, lean4lean, nanoda, con-leche and con-ron checkers. Any rejection, missing evidence, unsupported input or skipped check keeps the result unverified. Repair failures and rerun. Never disable a check to obtain a pass.
- The Reviewer independently reconciles every mathematical sentence in the report with the checked declarations. Compare names, types, definitions and source hashes. Repeat verification on a clean copy of the exact snapshot and save a separate report. Record discrepancies, corrections and a signed-off internal review note identifying what was checked. The Lead confirms both runs and coverage before release. Changes to statements, proofs, imports, dependencies or scope require fresh review and verification.

## Local procedure

The shared kit lives in `C:\Users\Mathias\OpenBot\Shared\MathVerification`. It includes a Windows toolchain for editing and a matching Linux toolchain for sandboxed verification in Ubuntu on WSL. Both are pinned to Lean 4.37.0. The installed Linux binaries are in `~/.local/opt/MathVerification/lean-4.37.0-linux/bin`. A separate installation can use the same path or adjust the runner's BIN constant to the same verified release.

Copy the `Example` folder for a new project. Replace both Lean files, the plain-language claim map and the target names in `comparator.json`. List each target in `#print axioms` at the end of Solution. Use a standard Lake TOML project and a matching `lake-manifest.json`. Pin extra packages such as Mathlib to exact Git revisions as needed. The runner stages Lean files and the five project metadata files only. Projects requiring other build inputs need a reviewed staging update.

Run the following from PowerShell, substituting the new folder name for Example. From a portable Linux checkout run `python3 verify.py Example` with the same Lean release, Python 3, Git and bubblewrap installed.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Example
```

Each run creates a separate folder under `Runs` containing the source snapshot, hashes, Lean version and raw report. The Reviewer repeats the command with `Runs/<first-run>/Sources` replacing `Example`. Compare both hash inventories and reports. Retain the checked sources, version, commands, both reports, review notes, mathematical explanation, citations, explicit assumptions and any open questions together. The runner checks the submitted inventory. People and agents must check that the inventory is complete and the intended mathematics is faithfully represented.

## Reporting

- **Exploratory / unverified** applies while anything required is missing. Specify the exact gap. Communicate progress without claiming a solution.
- **Lean-verified, awaiting human peer review** applies only to the exact claims that passed all checks and independent internal reproduction. Use “partial result” when appropriate and identify the unresolved portion. A conditional result proves only the stated implication.
- **Human peer review** requires documented assessment of this version by an actual mathematician. Describe their verdict accurately. AI review, internal agreement and successful checking cannot confer this status. Report originality, priority and significance separately from formal correctness.

Lean checks the formal proposition relative to the stated assumptions and foundations. It cannot certify that the translation captures the original intent, prove novelty or rule out every possible implementation error.

[Lean proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) · [Axiom dependencies](https://lean-lang.org/doc/reference/latest/Axioms/) · [Pinned release](https://github.com/leanprover/lean4/releases/tag/v4.37.0)

## Documentation and final paper

Effective 17 December 2026. This section adds a completion requirement to every step above. Start the record when a problem is assigned. A project may finish with a partial, conditional, negative or unresolved outcome. Every finished project and every contribution presented as finished requires a complete paper and a reproducible evidence package. A single versioned paper may cover several related contributions if each is individually mapped and reviewed. An interim update may describe work in progress. Never turn a conjecture, failed search or undocumented assertion into a result to fill a section.

### During the work

1. The Lead copies `PaperTemplate` into a new project directory, assigns an identifier and revision, and records the original question verbatim with its provenance. Retain the requested scope, definitions, exclusions, competing readings and decisions. Before accepting a proof, save the independent statement review, date, exact target and reference hash. Never backdate a decision.
2. Each contributor records dated work as it happens. Save the method, reason for a decision, action, inputs, outputs, evidence paths, outcome and follow-up. Include discarded approaches, unsuccessful searches, counterexample attempts, contradictory findings, failures, corrections and what changed. Preserve earlier versions. Identify reconstructed entries and unknowns. Keep a reproducible account of work, excluding unrelated private material, secrets and private deliberation.
3. The Literature Scout logs databases, queries, dates, selection criteria, inaccessible material and relevant earlier or competing results. Give every consulted source a key. Verify each citation against the original where possible, record author, title, venue, date, version, DOI or stable link, access date, page or theorem and exact use. Note assumptions and differences. Record indirect citations as indirect. Check corrections or withdrawals before release. Distinguish borrowed ideas, background, formal dependencies and new work. State search limits. A fruitless search proves no priority claim.
4. The Architect links each claim to the paper location, complete argument, dependencies, exact statement and Lean declaration. Include claims in the abstract, figures, captions, appendices and conclusions. Keep the runner's `claims.json` format intact. The Experimenter preserves code, input provenance, parameters, seeds, environment, commands, outputs, raw data or access instructions, and figure generation. The Counterexample Hunter records hypotheses checked, cases, witnesses, objections, fixes, retests and limits. Mark exploratory evidence explicitly.
5. The Formal Methods Specialist archives pinned sources, build environment, commands, actual axiom dependencies, complete reports, errors, hashes and both run directories. The independent Reviewer checks the question, claim inventory, formal proof, exact final text, sources, bibliography, conclusions and reproduction. Record the reviewer's role, date, artifact hashes, verdict, objections, responses and rechecks. Keep human assessments separate and tied to the reviewed revision.

### What the Lead delivers

- Write a self-contained research paper with title, date, revision, authorship and AI disclosure, review status, abstract, question and motivation, precise relation to prior work, definitions and assumptions, methods, numbered results with full readable proofs, experiments where relevant, formal verification and reproduction, limitations, open questions, a direct conclusion and full references. Include supporting appendices as needed. Explain what remains unresolved and why. Cite every borrowed result, idea, quote, figure, dataset and software dependency where used.
- Provide the finished PDF, editable source, bibliography, figures and build instructions. Supply a separate indexed archive with the process log, claim and citation maps, search history, computations, proof sources, review findings, revision history and evidence. Give relative paths and a file manifest. A reader must be able to follow a claim from the paper to its proof, dependencies, checks and review, and trace every reference back to its use.
- For a project ending without a verified contribution, write a complete account of methods, obstacles, evidence, uncertainty and next questions. Label it exploratory or unresolved. Specify which proof obligations remain. Do not present an absence of evidence as a mathematical disproof.

### Completion decision

The Lead and Reviewer use `PaperTemplate/Review.md`. Check the rendered paper for legibility, missing text, references, links and figure labels. Resolve every required objection. Match the precise reviewed files and both proof snapshots. Ensure all deliverables open and the archive can be checked after extraction. Confirm each item with evidence or give a reason for genuine inapplicability. Proof requirements for claimed mathematics cannot be waived. Any missing documentation, proof, reproduction or required review blocks completion of the contribution. Record the gap and keep the affected work exploratory. Changes to paper or citations require a new version and renewed review of affected parts. Mathematical changes also require fresh verification as above.

The internal status in Reporting needs all these checks. A complete manuscript can report an open problem without claiming a solution. Preserve any later external review, exact version, date, verdict and responses. Never infer endorsement or publication from a completed paper. Do not send or submit the paper externally without user authorization.

The template and `integrity.py` support record keeping. The integrity check compares files to a saved inventory. It cannot certify mathematical truth, completeness of evidence, citation accuracy or reviewer independence.
