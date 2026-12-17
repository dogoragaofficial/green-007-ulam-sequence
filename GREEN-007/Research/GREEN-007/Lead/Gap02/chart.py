"""Supplementary finite diagnostic only. ReportLab 4.4.9. Run from Lead/Gap02."""
import json
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
s=json.loads(Path("results.json").read_bytes())
f=s["blocks"][-1]
assert f["j"]==25 and all(not v["failures"] for v in s["fresh"].values())
p=Canvas("Observed-gaps.pdf",pagesize=A4,invariant=1)
p.setTitle("Ulam sequence | Held-out gap counts")
p.setAuthor("Mathematics Team Lead (AI)")
ink,teal,muted,rule,pale,warn="#162d40","#056764","#46596a","#dce9ea","#eff6f5","#8b4318"
def text(x,y,label,size=11,font="Helvetica",color=ink,end=False):
    p.setFillColor(HexColor(color))
    p.setFont(font,size)
    (p.drawRightString if end else p.drawString)(x,y,label)
def rect(x,y,w,h,c):
    p.setFillColor(HexColor(c))
    p.rect(x,y,w,h,fill=1,stroke=0)
B="Helvetica-Bold"
text(47,793,"GREEN-007    /    STUDY 02",9,B,teal)
text(548,793,"17 December 2026     /     Supplement",9,"Helvetica",muted,True)
rect(47,778,501,1,rule)
text(47,736,"How many gaps crossed each threshold?",24,"Times-Bold")
text(47,710,"Exploratory data only. The finite counts have no Lean certificate.",11,B,warn)
text(47,680,"We fixed the test before computing the next block. Each gap ends at a term",11)
text(47,664,"between 33,554,432 and 67,108,863. Its length is the distance from the preceding term.",11)
rect(47,572,501,68,pale)
for x,v,t in [(61,f["terms"],"new Ulam numbers"),(244,s["fresh"]["128"]["tests"],"thresholds tested"),(412,f["max_gap_first_endpoint_previous_a_b"][0],"largest gap")]:
    text(x,605,f"{v:,}",18,B,teal)
    text(x,586,t,10,"Helvetica",ink)
text(47,532,"Primary test   /   fixed starting threshold of 128",15,B)
text(47,506,"Each bar shows the observed count as a share of its own permitted count.",10,"Helvetica",muted)
for x,label in [(47,"GAP LENGTH"),(173,"SHARE OF ALLOWANCE"),(548,"OBSERVED  /  ALLOWED")]:
    text(x,478,label,8.5,B,teal,x==548)
def row(y,a,c):
    text(47,y,"Over "+f"{a['t']:,}",11,B)
    rect(173,y-1,209,10,rule)
    rect(173,y-1,209*a["N"]/a["allowed"],10,c)
    text(548,y,f"{a['N']:,}   /   {a['allowed']:,}",11,B,ink,True)
primary=f["128"]["tests"]
for i,a in enumerate(primary[:3]):row(450-31*i,a,teal)
assert len(primary[3:])==15 and all(a["N"]==0 for a in primary[3:])
text(47,352,"No gap exceeded any of the other 15 thresholds, from 1,024 to 16,777,216.",10.5)
text(47,331,"These are overlapping counts. A gap of 543 contributes to all three bars above.",10.5)
rect(47,307,501,1,rule)
text(47,277,"Secondary test   /   fixed starting threshold of 64",15,B)
row(245,f["64"]["tests"][0],warn)
text(47,216,"All 19 comparisons passed in the new block. Five comparisons failed in earlier blocks.",10.5)
text(47,200,"The lower starting threshold changes the allowance, so this is a separate test.",10.5)
rect(47,110,501,67,pale)
text(60,153,"Why the distinction matters",11,B,teal)
text(60,135,"The proof needs a uniform estimate for every sufficiently late block. A finite check",10.5)
text(60,121,"can expose a failure in a particular block. Passing cannot establish that estimate.",10.5)
text(47,82,"Source   /   Gap02 protocol and results.json, block 25. See IndependentData for the recount.",9,"Helvetica",muted)
text(47,65,"Method   /   Strict thresholds. The right edge of each bar is the largest integer count allowed by Test A.",9,"Helvetica",muted)
text(47,40,"Mathematics Team Lead   /   AI-generated research material",8.5,B,teal)
p.showPage()
p.save()

