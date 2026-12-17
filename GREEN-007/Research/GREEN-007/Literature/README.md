# GREEN-007 | Literature | 17 December 2026 | audit 0.1

**Interim bibliographic work, exploratory and unverified.** The assignment was an independent initial source search, with no external submission, mathematical contribution or claim of proof. For integration into the parent project under its verification standard. The team must independently assess sources and formalize every mathematical dependency it uses. This package contains no authorized Lean results and is not the final project paper.

## Reading order

1. Audit.pdf and editable Audit.typ. Questions p. 1, density and conflicting claims p. 2, outliers p. 3, Fourier arguments p. 4, ancestry p. 5, remaining conditions and limits p. 6, references pp. 7–8.
2. Sources.md, References.bib and Citations.tsv. Check exact statements before reuse. Preserve attribution for Funayama's parent-chain setup and Lemma 2. Compare Shostka §6 for the bounded-cost case. Reconcile duplicate keys with the parent project by author, title and version before merging.
3. Search.md, Queries.jsonl, Access.jsonl and Research.md. Original access capture Access-original.log retains one interrupted entry. See Research.md. Query times UTC, local dates in Stockholm. Typst build uses a copy of the project layout and its pinned requirements. Print.bib is generated for print-only DOI handling.
4. Draft01 contains the superseded first typeset draft and inputs for history only. The current build is for the top-level files. Manifest.sha256 covers the archive payload except itself. The papers are available from the URLs in the register. Their PDF bytes and any extracted text are excluded.

## Reproduction from a fresh extraction

Run commands in this directory. The report can be compiled without downloading the research papers. Python 3.12.16 used for document checks. Typst Python 0.15.2, bundled fonts, no system fonts. The downloaded texts were used for bibliographic inspection only. No package is a formal mathematics dependency.

```powershell
rtk proxy uv run --no-project --with typst==0.15.2 python build.py
rtk proxy uv run --no-project --with pypdf==6.21.4 --with pypdfium2==5.13.0 --with Pillow==13.0.0 python audit_check.py --map
rtk proxy uv run --no-project --with pypdfium2==5.13.0 --with Pillow==13.0.0 python inspect_pages.py report 550 1 2 3 4
rtk proxy uv run --no-project --with pypdfium2==5.13.0 --with Pillow==13.0.0 python inspect_pages.py report 550 5 6 7 8
```

View tmp/pdfs/sheets.png after each rendering. The source checks read the 32 report citations, 24 web query groups, 75 HTTP records and PDF link destinations. For an optional external recheck of source bytes use `rtk proxy python replay.py` with curl installed. Pass keys for a subset, for example `rtk proxy python replay.py K26 S26 Ffinite Fchain`. After a full successful download add `--files` to audit_check.py. Some links are mutable or intermittent. A mismatched hash calls for a new review. When needed, run collect.py extract with pypdfium2 installed, or use inspect_pages.py with PDF keys and one-based page numbers such as `Fchain:4 S26:13`.

The historical capture scripts collect.py, check.py, more.py and search.py record research methods. Run them only in fresh scratch folders, never concurrently against the same log. Their original requests appear in Access.jsonl. Use replay.py to check hashes without appending to the historical record. The original Windows capture used curl.exe. Generic web results and embedded-browser pages may change. The logs preserve queries, locators, findings and failures rather than third-party content.
