# Supplement · 17 December 2026

These dated records extend the [original research collection](../GREEN-007/Research/START.md). They leave the four papers, the proofs and all archived evidence unchanged. See the [deposit record](Deposit.md) for the upload and download checks.

- [Review scope](Lead/ReviewScope01/GREEN-007-review-scope.md) identifies the results proposed for examination by a mathematician, the exact hypotheses and the limits of the originality search. Its references to an attached ZIP concern the individual study releases.
- [Project log](Research.md) extends the historical record through assembly of the 37-page volume. Read the dated decisions in order.
- [Collection records](Lead/Collection01/) preserve the original packaging scripts, logs and [independent AI review](Lead/Collection01/Guide-review.md). The scripts use the original machine’s paths. For portable checks, follow the research guide.
- [What might be new in Study 04?](Literature/Study04-prior-art-20261217/Review.pdf) is a separate, exploratory comparison by an AI literature reviewer. It gives no determination of priority. Read the [current source](Literature/Study04-prior-art-20261217/Review.typ), [target comparison](Literature/Study04-prior-art-20261217/Targets.tsv), [source register](Literature/Study04-prior-art-20261217/Sources.md), [query history](Literature/Study04-prior-art-20261217/Queries.jsonl) and [revision record](Literature/Study04-prior-art-20261217/Research.md). Earlier drafts are retained for history. Third-party full texts and temporary caches are excluded.

The [two investigations into witness reuse](../GREEN-007/Research/START.md#what-remains-open) are already in the original collection. Both remain exploratory. No fifth study or human referee report is included.

## Checking references in the literature supplement

The [separate comparison ZIP](GREEN-007-Study04-Prior-Art.zip) contains the same 44 files listed in its [manifest](Literature/Study04-prior-art-20261217/Manifest.sha256) and the manifest itself. Its [assessment](Literature/Study04-prior-art-20261217/Review.md) covers the search through 17 December 2026. A search that finds no exact precedent cannot establish originality.

The [search notes](Literature/Study04-prior-art-20261217/Search.md) explain the scope and limitations of the comparison. Run `python -B -X utf8 audit.py` from its folder to check the targets and bibliography without downloading external papers.

The comparison was written in the original project directory. To resolve its relative paths, make a separate working copy of [the research project](../GREEN-007/Research/GREEN-007/) and copy the [comparison folder](Literature/Study04-prior-art-20261217/) into the working copy's `Literature/` directory, keeping the folder name. The 28 paths in `Internal.sha256` refer to the preserved project and are relative to the comparison folder. Leave the original archive tree unchanged for the main integrity check.
