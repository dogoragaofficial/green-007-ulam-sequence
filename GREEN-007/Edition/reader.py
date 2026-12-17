"""Build the reading copy inside an extracted collection. Originals stay untouched."""
from pathlib import Path
from io import BytesIO
from hashlib import sha256
import reportlab
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from pypdf.generic import Fit
from collections import Counter
import csv, sys
assert __debug__
home=Path(__file__).resolve().parents[1]
g=home/'Research/GREEN-007'
dest=home/'01 - The Ulam sequence.pdf'
books=[["Working note","Looking for the Ulam frequency in sums with two large terms","Paper.pdf"],["Study 01","Counting the classical Ulam sequence","Correspondence01/Paper01/Paper.pdf"],["Study 02","Long gaps in the Ulam sequence","Lead/Gap02/Paper/Paper.pdf"],["Study 03","Pairs missing from the Ulam sequence","Lead/Gap03/Paper/Paper.pdf"],["Study 04","What long Ulam gaps force","Lead/Gap04/Paper/Paper.pdf"],["Data plate","Observed gaps","Lead/Gap02/Observed-gaps.pdf"],["Literature audit","Density and Fourier bias in U(1, 2)","Literature/Audit.pdf"]]
sources=[PdfReader(g/k) for _,_,k in books]
lengths=[len(a.pages) for a in sources]
assert lengths==[4,4,4,5,6,1,8]
starts=[6+sum(lengths[:i]) for i in range(len(books))]
total=5+sum(lengths)
links=[]
fonts=Path(reportlab.__file__).parent/'fonts'
for tag,font in [('Sans','Vera.ttf'),('Bold','VeraBd.ttf')]:
    pdfmetrics.registerFont(TTFont(tag,str(fonts/font)))
w,h=A4
m=48
r=w-m
width=r-m
ink='#102E40'
body='#173748'
teal='#00695F'
ochre='#985322'
muted='#4D6271'
pale='#E9F4F0'
line='#BCD3D1'
paper='#FFFFFF'
b=BytesIO()
c=canvas.Canvas(b,pagesize=A4,invariant=1,pageCompression=1)
def box(x,y,a,t,co):
    c.setFillColor(HexColor(co));c.rect(x,h-y-t,a,t,stroke=0,fill=1)
def rule(y,x=m,x2=r,col=line,th=0.65):
    c.setStrokeColor(HexColor(col));c.setLineWidth(th);c.line(x,h-y,x2,h-y)
def text(x,y,t,z=11,font='Sans',co=ink,align='l'):
    c.setFont(font,z);c.setFillColor(HexColor(co))
    a=pdfmetrics.stringWidth(t,font,z)
    if align=='r':x-=a
    if align=='c':x-=a/2
    assert x>0 and x+a<w and y<h-3,(x,y,t,a)
    if any(v in t for v in '≤−π') and font=='Times-Roman':
        import re
        for token in re.split('([≤−π])',t):
            if not token:continue
            ff,zz=('Sans',z*0.83) if token in ['≤','−','π'] else (font,z)
            c.setFont(ff,zz)
            c.drawString(x,h-y,token)
            x+=pdfmetrics.stringWidth(token,ff,zz)
    else:c.drawString(x,h-y,t)
    return a
def paragraph(x,y,t,maxw=width,z=12.8,lead=17,font='Times-Roman',co=body):
    line=''
    for word in t.split():
        trial=(line+' '+word).lstrip()
        if pdfmetrics.stringWidth(trial,font,z)>maxw:
            assert line
            text(x,y,line,z,font,co)
            y+=lead;line=word
        else:line=trial
    if line:text(x,y,line,z,font,co)
    return y
def label(x,y,t,co=teal):text(x,y,t,8.5,'Bold',co)
def title(y,t,z=31):text(m,y,t,z,'Times-Bold',ink)
def header(n,tag):
    label(m,41,'GREEN-007     /     ULAM SEQUENCE')
    text(r,41,tag,8.5,'Bold',muted,'r')
    rule(54)
    rule(788)
    text(m,806,'MATHEMATICS     /     Research collection     /     17 December 2026',8.4,'Sans',muted)
    text(r,806,f'{n:02d}   /   {total}',8.5,'Bold',teal,'r')
def jump(n,yt,yb,target):
    links.append((n-1,(m,h-yb,r,h-yt),target-1))
def boxtext(y,ht,tag,t):
    box(m,y,width,ht,pale)
    box(m,y,3,ht,teal)
    label(m+16,y+21,tag)
    last=paragraph(m+16,y+43,t,width-32,12.4,16)
    assert last<=y+ht-7,(t,last,y+ht)
def source(y,t):text(m,y,t,8.4,'Sans',muted)
# Reading guide, 1
header(1,'COLLECTED RESEARCH     /     01–04')
text(m,102,'BEN GREEN   /   PROBLEM 7',10,'Bold',teal)
title(165,'The Ulam sequence',52)
text(m,202,'Counting, long gaps and Fourier bias',22,'Times-Italic',body)
text(m,239,'OpenBot mathematics team     /     AI research and internal review',10.4,'Sans',muted)
box(m,274,width,135,ink)
text(m+17,299,'THE FIRST 36 POSITIVE INTEGERS',8.7,'Bold','#BDDFDB')
with (g/'Lead/Gap02/Extend/run01/terms.tsv').open('r',encoding='utf8') as f:
    rows=csv.reader(f,delimiter='\t')
    next(rows)
    shown=[int(next(rows)[0]) for _ in range(13)]
assert shown==[1,2,3,4,6,8,11,13,16,18,26,28,36]
left=m+20
right=r-20
rule(344,left,right,'#5C7C86',0.6)
for i in range(1,37):
    x=left+(i-1)*(right-left)/35
    c.setFillColor(HexColor('#81E2C2' if i in shown else '#75919C'))
    c.circle(x,h-344,4.2 if i in shown else 1.4,fill=1,stroke=0)
    if i in shown:
        text(x,326 if shown.index(i)%2==0 else 369,str(i),8.7,'Bold',paper,'c')
text(m+17,393,'Large dots mark the terms selected by the rule.   /   Study 03, F0',8.9,'Sans','#D2E8E8')
title(460,'Two questions remain open',23)
y=paragraph(m,486,'Start with 1 and 2. At each step take the smallest integer above the last term that has exactly one expression as a sum of two different earlier terms. Count each pair once.',width,14,19)
y=paragraph(m,y+33,'Do the terms occupy a positive limiting fraction of the integers? Why do they concentrate at certain angles when plotted around a circle at a particular frequency?',width,14,19)
assert y<=594
boxtext(615,109,'STATUS   /   PARTIAL RESULTS','Four studies contain 48 Lean-checked declarations. Each study has an independent AI reproduction and a manuscript review. The early working note and the exploratory calculations have separate status. No human peer review or priority determination is recorded.')
text(m,756,'Read the studies in order or select a chapter on the next page.',10.1,'Sans',teal)
jump(1,735,774,2)
c.showPage()
# Guide, 2
header(2,'CONTENTS')
title(100,'How to read this collection')
paragraph(m,131,'Select a row to jump to that section. The numbers at right are pages in this volume. Each original document keeps its own printed page numbers and references.',width,13,17)
rows=[
('Guide','Results and their limits','What each formal study establishes',3,3),
('Guide','Evidence from finite computations','Parent chains, phase measurements and the gap test',4,4),
('Guide','Can a missing integer be reused?','Two follow-up investigations and an unproved bound',5,5),
('Note 01','The frequency in sums with two large terms','Interim manuscript with two conditional checks',6,9),
('Study 01','Counting the classical Ulam sequence','15 declarations   /   Construction and counting',10,13),
('Study 02','Long gaps in the Ulam sequence','5 declarations   /   Conditions for positive lower density',14,17),
('Study 03','Pairs missing from the Ulam sequence','14 declarations   /   Explicit gap thresholds',18,22),
('Study 04','What long Ulam gaps force','14 declarations   /   Arbitrary finite demand and persistence',23,28),
('Figure','How many gaps crossed each threshold?','Exploratory supplement to Study 02',29,29),
('Sources','Density and Fourier bias in U(1, 2)','Literature audit   /   Search scope and competing claims',30,37)]
for i,(a,t,sub,start,end) in enumerate(rows):
    y=180+52*i
    rule(y)
    label(m,y+22,a.upper())
    dx=text(m+81,y+22,t,13.8,'Times-Bold',ink)
    assert dx<width-133
    text(m+81,y+38,sub,8.7,'Sans',muted)
    text(r,y+22,str(start) if start==end else f'{start}–{end}',10.2,'Bold',teal,'r')
    jump(2,y+1,y+51,start)
rule(700)
paragraph(m,726,'The offline index alongside this PDF links each claim to its files, reports and reviews. Open it after extracting the archive. Every article also has a separate original PDF.',width,11.8,16,'Times-Roman',muted)
c.showPage()
# Guide, 3
header(3,'GUIDE    /    CHECKED RESULTS')
title(99,'What the proofs establish')
paragraph(m,129,'Write A(N) for the number of terms through N. Positive lower density means A(N) stays above a fixed positive fraction of N for every sufficiently large N. Even that weaker question remains open here.',width,13.5,18)
def block(y,num,name,t,pg=None,limit=None):
    rule(y)
    label(m,y+21,num)
    text(m,y+47,name,18,'Times-Bold',ink)
    bottom=paragraph(m,y+70,t,width,12.7,16.3)
    if limit:assert bottom<=limit,(num,bottom,limit)
    if pg:
        text(r,y+21,'OPEN   /   '+str(pg),8.7,'Bold',teal,'r')
        jump(3,y+1,bottom+5,pg)
    return bottom
block(197,'01    /    CONSTRUCTION','Do the two counting methods agree?', 'The step-by-step sequence and the table that tests each integer pick out the same numbers. The proof establishes existence, uniqueness on positive indices and the count through any cutoff. This fixes what subsequent estimates must measure.',10,315)
block(325,'02    /    SUFFICIENT CONDITION','How much length can long gaps contribute?', 'Choose a fixed threshold T. For a gap of length g, count the part above T, or zero if it is shorter. Group gaps by right endpoints in [X, 2X), with X a power of two. If the total excess is at most 3X/8 in every prefix of every sufficiently late block, positive lower density follows. The hypothesis is unproved.',14,460)
block(474,'03    /    EXPLICIT THRESHOLDS','What does a single long gap force?', 'For consecutive terms p and z, let g = z − p. When g > 57 the proof gives at least two distinct ordered pairs of missing positive integers. When g > 77 it gives at least four. Each sum lies strictly between p and z. A coordinate can recur.',18,590)
block(603,'04    /    PERSISTENCE','Can the number of pairs grow?', 'Any requested finite count works beyond some threshold, with no explicit rate or proof that such long gaps occur. If positive lower density fails, there must be one increasing list of Ulam offsets. Every finite prefix must work together on gaps whose excess covers a positive fraction of arbitrarily late blocks after any fixed cutoff. That fraction and the gaps may depend on the prefix. Excluding such a list is an open step.',23,767)
c.showPage()
# Guide, 4
header(4,'GUIDE    /    EXPLORATORY DATA')
title(99,'What the computations tested')
paragraph(m,128,'Each observation below concerns a finite sample. The study proofs do not use these measurements as assumptions. The source paths start inside Research/GREEN-007.',width,13.2,17)
block(175,'E01    /    FOLLOWING THE LARGER SUMMAND','Rare first jumps can dominate a long path', 'From each term, repeatedly move to the larger summand of its unique representation. In the last block of the first scan, only 8,890 of 620,595 first jumps exceeded 1,024. Across the full paths, jumps above that size accounted for 90.21% of the pooled distance. A shared jump counts once for each path using it.',limit=305)
source(321,'Experiments/Findings.md    ·    Lead/E01Audit/Record.md    ·    Lead/Gap01/Record.md')
block(346,'E02    /    TWO ANGLES FIXED BEFORE THE NEXT BLOCK','A small frequency change mattered', 'The next test selected 16 sums with smaller summand at least one quarter of the total. Both summands and the sum had to fall within 0.03 radians of 2π/3 or 4π/3. The exact decimal 2.5714474995 passed 14 cases. An angle fitted on the previous sample passed all 16. Neither test establishes a limiting distribution.',limit=479)
source(489,'Experiments/E02/Protocol.md    ·    Experiments/E02/Findings.md    ·    Working note 01')
block(512,'STUDY 02    /    EXTENDING THE GAP TEST','What happened in the next block?', 'The combined table records 4,964,115 terms through the integer cutoff 67,108,863. At starting threshold 128, the pilot passed 143 comparisons and the next block passed 18. At 64 the pilot had five failures. The tests overlap and do not establish an estimate for every later block.',limit=646)
source(657,'Lead/Gap02/Record.md    ·    Lead/Gap02/Extend/Result.md    ·    Lead/Gap02/IndependentData/Review.md')
boxtext(684,83,'CORRECTION   /   STUDY 03','A later audit reassigned the source summand in 2,065 rows of a shift diagnostic. This affects attribution, leaving the gap counts unchanged. See Lead/Gap03/Data/Review.md for the original error and corrected data.')
c.showPage()
# Guide, 5
header(5,'GUIDE    /    OPEN RESEARCH')
title(99,'Can a missing integer be reused?')
paragraph(m,130,'For a gap from p to z, take a smaller Ulam offset v with 0 < v < z − p. Look for distinct Ulam terms s and t strictly between v and p with s + t = p + v. A good order makes both x = p − s and y = z − t absent from the sequence. Their sum is z − v. See Study 03, pp. 1–2.',width,13,17.4)
rule(213)
label(m,235,'SELECTION EXPERIMENT   /   7,591 GAPS LONGER THAN 128')
paragraph(m,261,'The experiment used right endpoints from 4,096 through 67,108,863. The choice of order and alternative representation changed how often a coordinate repeated.',width,12.6,16)
box(m,301,width,29,ink)
for x,t,d in [(m+11,'Selection rule','l'),(r-117,'Distinct x','r'),(r-14,'Distinct y','r')]:text(x,320,t,9.1,'Bold',paper,d)
for i,(title1,nx,ny) in enumerate([('First legal order for both coordinates','7,591','69'),('Nearest choice for each side separately','7,591','7,591')]):
    y=330+i*31
    if i==1:box(m,y,width,31,pale)
    text(m+11,y+20,title1,10,'Sans')
    text(r-117,y+20,nx,10,'Bold',teal,'r');text(r-14,y+20,ny,10,'Bold',teal,'r')
rule(392)
paragraph(m,413,'The second row uses two different assignments. It does not show that one assignment makes both columns distinct. The largest distances were 72 from p for x and 177 from z for y.',width,12.5,16)
source(470,'Experiments/Reuse01/Findings.md    ·    Protocol.md    ·    run/blocks.tsv')
rule(494)
label(m,515,'AVAILABILITY EXPERIMENT   /   LAST BLOCK ONLY')
paragraph(m,541,'For endpoints from 33,554,432 through 67,108,863, x = 33,554,930 was available with v = 1 for 1,550 of 3,740 qualifying gaps. A value can be available in many gaps even when a selection rule avoids choosing it twice. This difference is why the two observations are compatible.',width,12.5,16)
source(603,'Architect/Reuse01/Reuse.md, section 4    ·    Record.md    ·    reuse.tsv')
boxtext(632,108,'PROPOSAL   /   UNPROVED','For g > 48, the proposed bound asks for at least one good order with p − 3g ≤ 2x ≤ 2p − 4, using v from {1, 2, 3, 4, 6, 47, 48}. The two follow-up investigations are exploratory. No checked bound on reuse across all gaps or new density estimate follows from the samples.')
source(763,'The proposal is in Architect/Reuse01/Reuse.md, sections 1–3. No Study 05 paper is claimed.')
c.showPage()
c.save()
front=PdfReader(BytesIO(b.getvalue()))
assert len(front.pages)==5
writer=PdfWriter()
writer.append(front,import_outline=False)
root=writer.add_outline_item('GREEN-007  |  Research guide',0,bold=True)
for page,t in enumerate(['Contents','Formal results','Finite observations','Witness reuse'],1):
    writer.add_outline_item(t,page,parent=root)
from pypdf.generic import NameObject,ArrayObject,DictionaryObject
for (tag,name,k),src in zip(books,sources):
    base=len(writer.pages)
    # Move the annotations separately. Internal destinations use PDF objects from each original.
    originals=[pg.pop('/Annots',None) for pg in src.pages]
    writer.append(src,outline_item=tag+'  |  '+name,import_outline=True)
    for page,orig in zip(src.pages,originals):
        if orig is not None:page[NameObject('/Annots')]=orig
    lookup={p.indirect_reference.idnum:writer.pages[base+j].indirect_reference for j,p in enumerate(src.pages)}
    for j,page in enumerate(src.pages):
        div=writer.pages[base+j]
        if not page.get('/Annots'):continue
        targets=ArrayObject()
        for itm in page['/Annots']:
            ann=itm.get_object()
            assert ann['/Subtype']=='/Link'
            a=DictionaryObject()
            for field in ['/Type','/Subtype','/Rect','/Border','/F','/Contents','/A']:
                if field in ann:a[NameObject(field)]=ann[field].clone(writer)
            if '/Dest' in ann:
                d=ann['/Dest']
                a[NameObject('/Dest')]=ArrayObject([lookup[d[0].idnum],*d[1:]])
            else:assert a['/A']['/S']=='/URI'
            a[NameObject('/P')]=div.indirect_reference
            targets.append(writer._add_object(a))
        div[NameObject('/Annots')]=targets
for page,rect,to in links:
    a=writer.add_annotation(page,Link(rect=rect,target_page_index=to,fit=Fit.fit()))
    a['/Dest'][0]=writer.pages[to].indirect_reference
writer.add_metadata({'/Title':'The Ulam sequence | GREEN-007 research collection','/Author':'OpenBot mathematics team','/Subject':'Four formal studies, a working note and supporting evidence. No human peer review.'})
writer.page_mode='/UseOutlines'
writer.write(dest)
def sign(r,shift=0):
    pages={p.indirect_reference.idnum:i for i,p in enumerate(r.pages)}
    table=[]
    for i,pg in enumerate(r.pages):
        for ann in pg.get('/Annots',[]):
            obj=ann.get_object()
            if '/Dest' in obj:target=obj['/Dest']
            elif obj['/A']['/S']=='/URI':
                table.append((i+shift,str(obj['/A']['/URI'])))
                continue
            else:
                assert obj['/A']['/S']=='/GoTo'
                target=obj['/A']['/D']
            assert target[0].idnum in pages
            table.append((i+shift,pages[target[0].idnum]+shift))
    return Counter(table)
result=PdfReader(dest)
expected=sign(front)
for src,n in zip(sources,starts):
    expected+=sign(src,n-1)
    for j,page in enumerate(src.pages):
        a=result.pages[n-1+j]
        assert a.get_contents().get_data()==page.get_contents().get_data()
        assert a.mediabox==page.mediabox
expected+=Counter((i,t) for i,rr,t in links)
actual=sign(result)
assert actual==expected,(expected-actual,actual-expected)
assert len(result.pages)==total
print('Reading copy',total,'pages,',sum(actual.values()),'link targets verified,',sha256(dest.read_bytes()).hexdigest())
