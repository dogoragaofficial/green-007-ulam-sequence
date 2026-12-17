# Review record | GREEN-007 | 17 December 2026

**Internal AI scope audit.** All times are CET (UTC+1). The dated sequence below is reconstructed during this review from the command outputs and retained timestamps. Exact input hashes are in [01-inputs.sha256](01-inputs.sha256). The review bundle has its own manifest. No third-party PDF or page images are included in that bundle.

## Order and revisions

| Local time | Action | Disposition |
|---|---|---|
| 11:12–11:13 | Read the shared STANDARD.md, PaperTemplate/README.md and template Review.md. Established Independent as the only write directory. | Scope review, no solution work. No earlier review of this target located in the reviewer chat. |
| 11:13–11:16 | Located G and checked the complete problem page, G bibliography entries, then S and O. Compared the observation, notation and approximate numerical markers. | Wrote an independent recurrence specification and review criteria. Source keys are in [the independent reading](01-Independent-reading.md). |
| 11:17:36 | Re-elaborated the independent Lean definitions with warnings treated as errors and inventoried the reading, check, source files, images, compiler and standard. | Exit 0. No proof, no theorem check, no extra project import. Inventory digest recorded in [the initial audit](Initial-Audit.md). |
| 11:17:44 | First opened the project brief and saved its bytes as [02-Research-at-review.md](02-Research-at-review.md). | The scope in lines 7–18 is reviewed against the independent reading. No project Lean source opened. |
| 11:18:09 | Compared the UM7 catalogue question, equations and outbound source to the originals. | The brief quotes the two UM7 questions accurately. The strict lower bound is an interpretive clarification in the brief. |
| 11:19:25–11:19:31 | All 17 original inventory hashes matched. The live project brief hash had changed. Saved [03-Research-recheck.md](03-Research-recheck.md) and compared with 02 using a full line diff. | The new 11:18 update adds activity, P1/P2 and diagnostic limits. The text of the initial D, L and F targets is unchanged. The findings in Initial-Audit.md still apply to those lines. |

## Addendum on the second brief

SHA-256 of 03 is `6b8093c9cb24c96abedec28af9c48c655649c387869946580bf3e810e764ba0c`. Reread the added descriptions only. The update labels P1 and P2 as auxiliary conditional targets and the tests as exploratory. Preserve this distinction. Neither is the question of an unconditional limiting law, density or a verified computation on the full sequence. A finite band, a rational rotation and a cutoff on summands must not be smuggled into R, D, L or F as assumptions. No independent translation, evaluation or approval of P1/P2 in this assignment. Their exact source, quantifiers, endpoints, membership requirements, applicability, proof obligations and hashes remain for a separate review. No trial output or claim about other authors' work was relied upon. Later edits need new hashes and an impact check.

## Source and retrieval notes

- **G.** Search terms included “Ben Green 100 open problems p 5 problem 7 pdf” and author-domain variants. Used the author-hosted PDF, not the catalogue index that also surfaced. Verified the full rendered page and bibliography via local Poppler and pypdf. No revision number inferred from metadata.
- **S.** Search terms included “Steinerberger A Hidden Signal Ulam Sequence” and DOI. Journal direct opening in the web reader failed. Checked Crossref and publisher search metadata, then used the dated arXiv v6 PDF. Inspected full renderings of pp. 1–5, including Table 1 and Fig. 3, and checked reference [28]. Poppler reported fallback fonts on the multi-page render. The displayed equations, sign, exception set and numerical interval were legible and cross-checked against the PDF text. The more precise interval is reported evidence, not an enclosure accepted by this reviewer.
- **O.** Searched for the increasing convention and checked the OEIS name, revision, author and offset via its public internal-format page. The web reader did not open OEIS directly. A normal public HTTPS retrieval succeeded. A MathWorld index pointer supplied no evidence used here.
- **UM7.** UnsolvedMath, [Ulam's Sequence, GREEN-007](https://www.unsolvedmath.com/problems/GREEN-007), accessed 17 December 2026. Web reader unavailable and command-line retrieval returned HTTP 429. The public page loaded in the embedded browser. No sign-in. Inspected the statement, original-source link and mathematical annotations. The visible literature assessment is dated 17 August 2026 and was not a research-status check.
- **U.** Indirect only. No consultation of proof authors, private correspondence or external submission. This was a targeted source check, not a systematic literature review or a novelty assessment.

UM7 browser reading at 10:18:09 UTC. Normalize `document.body.innerText` with `.replace(/\s+/gu, ' ').trim()`. Hash UTF-8 bytes with SHA-256. Body digest `eb3d541a7fd916da8b913db2830fe1f60e5bfd102525e92c5d035a370b19f947`. Take the trimmed substring from “Problem Statement” inclusive to “Copy LaTeX source” exclusive. Digest `8d1e58a466069fbed89e7d28ae459ff140261d223836e3935f20de348187e1a2`. The rendering includes duplicated accessible and visual formulas. These hashes identify this browser observation, not the raw HTML or a stable catalogue version.

## Rechecking the record

The original Windows shell lacked Get-FileHash in the selected process. Used Python hashlib on raw bytes. The separately launched Python did not have pypdf and the Poppler distribution lacked pdftotext. Used the bundled Python with pypdf 6.21.4 for PDF text, pdftoppm for rendering, and the original source URLs below. The web screenshot view did not return visible page pixels, so local renderings were inspected. No dependency or system setting was changed.

Retrieval used `rtk proxy curl.exe --fail --silent --show-error --location --output FILE URL` and status reporting in the Independent directory. Use a fresh directory for new downloads. Match the bytes before relying on an old digest. Web resources may change.

| Local access copy | URL |
|---|---|
| Green-source.pdf | [G](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf) |
| Steinerberger-v6.pdf | [S](https://arxiv.org/pdf/1507.00267v6) |
| OEIS-A002858.txt (HTML) | [O](https://oeis.org/A002858/internal) |
| Crossref-288.json | [Journal metadata](https://api.crossref.org/works/10.1080/10586458.2016.1204638) |

The independent check can be repeated from the local review directory using the shared toolchain. The comparison file needs only Init.

```powershell
rtk proxy ..\..\lean-4.37.0-windows\bin\lean.exe -DwarningAsError=true IndependentRule.lean
```

The following commands describe the page renders. The independent evidence inventory includes hashes for those local reference images. Font environments can affect the image bytes.

```powershell
rtk proxy pdftoppm -f 5 -l 5 -singlefile -scale-to 1350 -png Green-source.pdf Green-page5
rtk proxy pdftoppm -f 1 -l 4 -scale-to 1250 -png Steinerberger-v6.pdf Steinerberger-page
rtk proxy pdftoppm -f 5 -l 5 -singlefile -scale-to 1250 -png Steinerberger-v6.pdf Steinerberger-page-5
```

Review bundle contents are limited to the independent record, specifications, evidence lists and brief snapshots. Use `Bundle.sha256` for those files. `01-inputs.sha256` additionally references external shared-kit files and local source access copies. It is not expected to validate inside the bundle without those inputs. Keep copies of third-party material private until reuse rights have been reviewed. This is not a research release archive.

**AI disposition, 17 December 2026.** No approval of a formal target or proof. No author responses or retests of a repair in this assignment. Initial objections and next checks are in [Initial-Audit.md](Initial-Audit.md).
