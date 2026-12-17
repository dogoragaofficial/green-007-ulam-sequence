"""Run in the Literature directory with typst 0.15.2."""
from pathlib import Path
import typst,re
# Render URLs for sources with DOIs as well. ISO style otherwise omits both.
bib=Path('References.bib').read_text(encoding='utf8')
def printable(m):
    entry=m[0]
    doi=re.search(r',\n  doi = \{([^}]+)\}',entry)
    if doi:
        entry=entry.replace(doi[0],'').replace('. Accessed ','. DOI '+doi[1]+'. Accessed ')
    return entry
Path('Print.bib').write_text(re.sub(r'@misc\{[\s\S]*?\n\}',printable,bib),encoding='utf8')
pdf,warnings=typst.compile_with_warnings('Audit.typ',root=str(Path.cwd()),ignore_system_fonts=True)
if warnings:raise SystemExit('\n'.join(map(str,warnings)))
Path('Audit.pdf').write_bytes(pdf)
print('Audit.pdf',len(pdf),'bytes')
