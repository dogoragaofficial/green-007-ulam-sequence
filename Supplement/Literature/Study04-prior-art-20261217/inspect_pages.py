import pypdfium2 as pdf
from pathlib import Path as P
doc=pdf.PdfDocument('Review.pdf')
P('tmp').mkdir(exist_ok=True)
for i,p in enumerate(doc):
    txt=p.get_textpage().get_text_bounded()
    print(i+1,len(txt),txt[:132],txt[-108:])
    p.render(scale=1.04).to_pil().save('tmp/p'+str(i+1)+'.png')
