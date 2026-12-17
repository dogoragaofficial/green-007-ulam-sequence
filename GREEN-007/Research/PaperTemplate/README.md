# Start a research project

Copy this entire folder to a new project under the shared MathVerification directory. Give the copy a stable name. Keep the master clean. Read the current STANDARD.md.

1. Before drafting a proof, complete the brief in Research.md. Open an entry for each contributor. Have the independent reviewer complete the target check in Review.md.
2. Maintain Research.md, Sources.md, References.bib and Review.md as work proceeds. Link files by relative path. Preserve earlier versions in separate folders. Store large or restricted inputs with an access and provenance record.
3. For Lean work copy the shared Example into a new Proof folder within the project and replace all seven input files as needed. Check for leftover demonstration targets. The runner must see only proof inputs. Run it from the shared root as described in STANDARD.md. Keep both separate Runs folders in the evidence package with the exact runner, release details and instructions.
4. Replace every author prompt in Paper.typ. Include an explicit status on page one. Remove the template label only after editing. Add the source entries in References.bib and cite each in place using @key. The default reference is real and covers the axiom audit only. Remove it if unused. Check for missing entries in both directions. Adapt section lengths to the work.
5. In a working copy with Python 3 and the distribution in requirements.txt, run the build commands below. The source uses Typst and bundled fonts. The script stops on typesetting warnings. Look at every page of the rendered file. Retain the source, layout, bibliography, figures, reproduction instructions and PDF.
6. Close Review.md. Stage a new directory containing only the finished package, including the review and the file index. From its parent run the two integrity commands below using a trusted copy of integrity.py. In these examples Release is the new directory. Preserve the manifest or its hash separately. Extract the final ZIP in a fresh directory, check it again, and keep the reviewed version unchanged.

```powershell
rtk proxy python -m pip install -r requirements.txt
rtk proxy python build.py
```

```powershell
rtk proxy python integrity.py create Release
rtk proxy python integrity.py check Release
```

Use a new folder for a revision. A successful build or hash check alone grants no research status.
