"""Print relevant pages of the three exact PDFs, for local checking only."""
from pathlib import Path
import pypdf
p=Path(__file__).parent/'Cache'/'tmp'/'pdfs'
for key,page in [('Fchain',4),('Ffinite',30),('Def26',80)]:
    pdf=pypdf.PdfReader(p/(key+'.pdf'))
    text=pdf.pages[page-1].extract_text()
    print(key,page,text)
