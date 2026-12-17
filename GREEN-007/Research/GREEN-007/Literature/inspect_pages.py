from pathlib import Path
import pypdfium2 as pdf
from PIL import Image,ImageDraw
import sys
out=Path('tmp/pdfs')
out.mkdir(parents=True,exist_ok=True)
if sys.argv[1]=='report':
    d=pdf.PdfDocument('Audit.pdf')
    sheets=[(d,i+1) for i in range(len(d)) if len(sys.argv)<4 or str(i+1) in sys.argv[3:]]
else:sheets=[(pdf.PdfDocument(out/(v.split(':')[0]+'.pdf')),int(v.split(':')[1])) for v in sys.argv[1:]]
w=int(sys.argv[2]) if sys.argv[1]=='report' else 530
h=int(w*1.50)
cols=2 if len(sheets)<=4 else 3
canvas=Image.new("RGB",(w*cols,h*((len(sheets)+cols-1)//cols)),(219,228,228))
for i,(d,n) in enumerate(sheets):
    p=d[n-1]
    img=p.render(scale=(w-8)/p.get_width()).to_pil()
    canvas.paste(img,((i%cols)*w,(i//cols)*h))
canvas.save(out/'sheets.png')
