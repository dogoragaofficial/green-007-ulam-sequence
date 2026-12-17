"""Exploratory finite tests for left-coordinate reuse. Standard library only."""
import hashlib, json, platform, sys
from pathlib import Path
from collections import Counter, defaultdict
from itertools import groupby

assert __debug__
root = Path(__file__).resolve().parents[2]
terms = root / "Lead/Gap02/Extend/run01/terms.tsv"
rows = root / "Architect/GapForcing01/scan.tsv"
def sha(f):
    with open(f,'rb') as b:
        return hashlib.file_digest(b,'sha256').hexdigest()
assert sha(terms) == "f22cf2f57902b7cc1894dd04e4d7e88fd33ba54a0ea927ddf2b0d8676da7ecb2"
assert sha(rows) == "0e077f18c8dcf779552eb7e443d014fb2d048c518c431d62da029886cc7eb0fa"
N = 1<<26
isU = bytearray(N)
gaps = {}
short = []
p = 0
with open(terms,'rb') as f:
    assert next(f).split() == [b'x',b'a',b'b']
    for i,line in enumerate(f,1):
        z,a,b=map(int,line.split())
        assert p<z and ((z<=2 and z==i) or (0<a<b and a+b==z and isU[a] and isU[b]))
        isU[z]=1
        if z<(1<<17): short.append(z)
        if z>=1<<12 and z-p>128: gaps[z]=(p,a,b)
        p=z
assert len(gaps)==7591 and i==4964115 and p==67108825
V=[v for v in short if v<=128]
assert len(V)==30
# Independent forward recursion on the small control.
ways=[0]*4097
members=[]
for k in range(1,len(ways)):
    if k<=2 or ways[k]==1:
        for i in members:
            if k+i>=len(ways):break
            ways[k+i]+=1
        members.append(k)
assert members==[v for v in short if v<=4096]
def first_rows():
    with open(rows,'rb') as f:
        assert next(f).split()==b'z p a b v alternatives first_c first_both_missing_c'.split()
        for line in f: yield tuple(map(int,line.split()))
def show_reuse(pairs):
    bins=defaultdict(list)
    for x,z,p,v in pairs:
        bins[x].append((z,p,v))
    hit,x=max((len(set(a[0] for a in b)),x) for x,b in bins.items())
    examples=bins[x]
    return dict(records=len(pairs),distinct=len(bins),most_gap_uses=hit,x=x,
        first=examples[0],last=examples[-1],widest=max(((b[-1][1]//b[0][1]),w,b[0],b[-1]) for w,b in bins.items()))
def collisions(pairs,with_v):
    bins=defaultdict(list)
    for x,z,p,v in pairs: bins[(x,v) if with_v else (x,)].append((z,p,v))
    b=[(len(set(r[0] for r in a)),k,a[0],a[-1]) for k,a in bins.items()]
    return dict(reused_across_gaps=sum(h>1 for h,*_ in b),most=max(b),
        separated=max(((l[1]//f[1]),k,f,l) for h,k,f,l in b))
total=Counter()
fsmall=[]; flarge=[]; only=[]; first4=[]; singles=[]; matched=set()
cover=[]
for z,g in groupby(first_rows(),lambda a:a[0]):
    rs=list(g)
    assert [r[4] for r in rs]==V
    choices=[]
    one=[]
    for _,p,a,b,v,R,c,_ in rs:
        assert gaps[z]==(p,a,b)
        d=p+v-c
        assert v<c<d<p<z and isU[c] and isU[d] and R>=1
        total['rows']+=1
        if z<1<<17:
            alts=[i for i in short if v<i and 2*i<p+v and isU[p+v-i]]
            assert len(alts)==R and min(alts)==c
            total['small_recounts']+=1
        candidates=[]
        for s,t in [(c,d),(d,c)]:
            x=p-s
            y=z-t
            assert x==t-v and x+y==z-v and p<x+y<z
            if isU[x] or isU[y]:continue
            u=(x,z,p,v)
            candidates.append(u)
            if s==c:flarge.append(u)
            else:fsmall.append(u)
            if v<=4:one.append(x)
            if v<=77: choices.append((x,v,s,t))
        if R==1:
            total['sole_alternatives']+=1
            if len(candidates)==1:
                only.extend(candidates)
                if v<=77:singles.extend(candidates)
            total['sole_'+str(len(candidates))+'_good']+=1
    total['gaps']+=1
    first4.append(len(set(one)))
    for x,v,s,t in sorted(choices,reverse=True):
        if x not in matched:
            assert p-s==x and x+v==t and not isU[z-t] and not isU[x]
            matched.add(x)
            cover.append((z,p,v,s,t,x,z-t))
            break
    else:total['unmatched']+=1
assert total['rows']==227730 and total['gaps']==len(gaps)
assert len(cover)==len(matched)
with open('selection.tsv','w',encoding='ascii',newline='') as f:
    f.write('z\tp\tv\ts\tt\tx\ty\n')
    for r in cover:f.write('\t'.join(map(str,r))+'\n')
out=dict(status="exploratory, no Lean check",platform=platform.platform(),python=sys.version,inputs={f.name:sha(f) for f in [terms,rows]},
         counts=total,smaller_x=show_reuse(fsmall),larger_x=show_reuse(flarge),small_fixed_v=collisions(fsmall,True),
         large_fixed_v=collisions(flarge,True),first4_min=min(first4),
         selection=dict(rows=len(cover),hash=sha("selection.tsv"),min_p_minus_2s=min(p-2*s for z,p,v,s,*_ in cover),
                        min_2x_minus_p=min(2*x-p for z,p,v,s,t,x,y in cover)))
for label,sets in [('all',only),('through77',singles)]:
    out[label+'_sole_good']=dict(count=len(sets),variable=collisions(sets,False),fixed=collisions(sets,True)) if sets else {}
Path('diagnostic.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
