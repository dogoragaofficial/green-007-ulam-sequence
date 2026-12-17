"""Exploratory audit on supplied terms, checking arithmetic and testing a narrower idea."""
import sys, platform, hashlib, csv, json
from pathlib import Path
from math import tau, remainder
from array import array
data=Path('../../Experiments/run01/terms.tsv')
digest=hashlib.sha256(data.read_bytes()).hexdigest()
assert digest=='9e8060b561f778e6c649a1d41fee08f4de3ba80a4b7b4355397c7f8e7a5b4fec'
top=2**24
lo=top//2
vertex=4519217
size=1893213
seen=bytearray(top)
seen[1]=seen[2]=1
# Each child looks up the accumulated cost stored at its larger predecessor.
tail=array('I',[0])*top
through=bytearray(top)
nodes=2
late=0
first=0
count=0
total=0
dist=0
maxgap=(0,0)
worst=(0,1,0)
q=[]
prev=2
tiny=[]
small=[1,2]
per_y=[]
for k in (8,12,16,20,23): per_y.append([2**k,0,0])
with data.open() as f:
    assert next(f).strip()=='x\ta\tb'
    assert next(f).strip()=='1\t0\t0' and next(f).strip()=='2\t0\t0'
    for row in f:
        x,a,b=map(int,row.split())
        assert prev<x<top and 0<a<b<x and seen[a] and seen[b] and a+b==x
        if x<=2**16: small.append(x)
        if x<=2**15: tiny.append((x,a,b,prev))
        seen[x]=1
        nodes+=1
        tail[x]=tail[b]+(a if a>1024 else 0)
        if x==vertex: assert (a,b)==(size,2626004)
        through[x]=(x==vertex) or through[b]
        if x>=lo:
            late+=1
            first+=a>1024
            count+=through[x]
            dist+=x-2
            total+=tail[x]
            if (x-prev)>maxgap[0]: maxgap=(x-prev,x)
            if tail[x]*worst[1]>worst[0]*(x-2): worst=(tail[x],x-2,x)
            if 4*a>=x:
                dev=[min(abs(remainder(t*2.5714474995-i*tau/3,tau)) for i in [1,2]) for t in (a,b,x)]
                q.append([a,b,x,max(dev)])
        prev=x
# Candidate exceptional pairs of Growth-v02 §6. First test all restricted pairs by brute force.
def exact(x,y):
    if seen[x+y]:return False
    found=False
    for a in small:
        if 2*a>=x+y:break
        b=x+y-a
        if a==y or not seen[b]:continue
        if b>=x or seen[x-a] or seen[x-b]:return False
        found=True
    return found
def screen(x,y,p,s):
    if seen[x+y]:return False
    for u in range(1,y):
        if seen[u] and seen[x+y-u]:return False
    for t in (p,s,x//2 if x%2==0 and seen[x//2] else 0):
        if t and t!=x+y-t and seen[x+y-t]:return False
    return True
def conservative(x,p,s):
    return not any(seen[t] for t in (x+1,x+2,x+3,p+3,s+3)) and (x%2==1 or not seen[x//2])
tiny_records=[]
for x,p,s,prev in tiny:
    for y in small[2:]:
        if y>=x-prev:break
        brute=exact(x,y)
        assert brute==screen(x,y,p,s),(x,y,brute)
        if y==3 and conservative(x,p,s):assert brute
        tiny_records.append((x,y,brute))
with data.open() as f:
    for _ in range(3):next(f)
    prev=2
    for row in f:
        x,p,s=map(int,row.split())
        if x>lo:break
        if x-prev>3:
            ok=screen(x,3,p,s)
            safe=conservative(x,p,s)
            for rec in per_y:
                if x<=rec[0]:
                    rec[1]+=safe
                    rec[2]+=ok
        prev=x
out={'data':digest,'platform':platform.platform(),'python':sys.version,'length':nodes,
'late':late,'above1024':first,'through':count,'pooled':total,'dist':dist,
'large_share':total/dist,'one_edge_share':count*size/dist,
'remaining_share':(total-count*size)/(dist-count*size),
'worst':worst,'gap':maxgap,'quarter':q,
'small_pairs_checked':len(tiny_records),'small_hits':sum(z[2] for z in tiny_records),
'small_y3':sum(t[1]==3 and t[2] for t in tiny_records),
'y3_conservative_and_screened':per_y}
with Path('../../Experiments/run01/blocks.tsv').open() as f:
    rows=[r for r in csv.DictReader(f,delimiter='\t') if r['axis']=='value' and r['j']=='23' and r['k']=='1024']
    assert len(rows)==1
    r=rows[0]
    assert [int(r[k]) for k in ('count','total_D','total_distance','direct_gt_k','max_D','max_distance','max_x','max_gap','max_gap_at')]==[late,total,dist,first,*worst,*maxgap]
print(json.dumps(out,indent=2))
