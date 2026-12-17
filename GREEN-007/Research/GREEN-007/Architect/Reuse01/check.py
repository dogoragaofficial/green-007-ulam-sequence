"""Cross-check the localized claim on the listed table and test large x reuse."""
from pathlib import Path
from collections import Counter
import json, hashlib, sys
assert __debug__
path=Path('../../Lead/Gap02/Extend/run01/terms.tsv')
with path.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest()
assert digest=="f22cf2f57902b7cc1894dd04e4d7e88fd33ba54a0ea927ddf2b0d8676da7ecb2"
N=2**26
U=bytearray(N)
small=[]
groups=Counter()
chosen=Counter()
near=Counter()
gaps=[]
last=[]
p=pa=pb=0
with path.open('rb') as f:
    next(f)
    for i,line in enumerate(f,1):
        z,c,d=map(int,line.split())
        assert z>p and (z<=2 or (0<c<d and c+d==z and U[c] and U[d]))
        U[z]=1
        if z<1<<17:small.append(z)
        g=z-p
        if g>48 and p>0:
            gaps.append((z,p,g,pa,pb,c,d))
            if z>=1<<25 and g>128:last.append((p,z))
        p,pa,pb=z,c,d
assert i==4964115 and len(last)==3740
V=[u for u in small if u<=48]
assert V==[1,2,3,4,6,8,11,13,16,18,26,28,36,38,47,48]
def valid(p,z,v,s):
    t=p+v-s
    return (0<v<z-p and U[v] and v<s<p and v<t<p and s!=t and U[s] and U[t] and
        not U[p-s] and not U[z-t] and p-3*(z-p)<=2*(p-s))
def select(p,z,g,a,b,c,d):
    for v in [1,2,3,4,6,47,48,8,11,13,16,18,26,28,36,38]:
        for s in small:
            if 2*s>=p+v:break
            if s<=v:continue
            t=p+v-s
            if not U[t]:continue
            if valid(p,z,v,s):return v,s
            if valid(p,z,v,t):return v,t
    raise AssertionError((p,z,g,a,b,c,d))
for z,p,g,a,b,c,d in gaps:
    r=p-d
    A=p-g
    L=p-3*g
    group=("L<=8" if L<=8 else "no_D" if r==0 or 2*r>=L else "D_a_small" if 2*a<A else "D_a_large")
    groups[group]+=1
    v,s=select(p,z,g,a,b,c,d)
    assert valid(p,z,v,s)
    chosen[v]+=1
    near["s<=48" if s<=48 else "s>48"]+=1
# Recount using literal membership for each possible x and fixed v=1.
X=1<<25
def used(x,v=1):
    return [(p,z) for p,z in last if valid(p,z,v,p-x)]
grid=range(X-512,X+513)
hist=[(x,len(used(x))) for x in grid if not U[x] and U[x+1]]
x,m=max(hist,key=lambda pair:pair[1])
matches=used(x)
assert m==len(matches)
for p,z in matches:
    s=p-x
    t=x+1
    assert 1<s<t<p and U[s] and U[t] and s+t==p+1 and not U[x] and not U[z-t]
    assert p-3*(z-p)<=2*x
# Test selection file for exact coverage, membership, order and absence.
with open('selection.tsv') as f:
    next(f)
    sample=[tuple(map(int,l.split())) for l in f]
expected=[(z,p) for z,p,g,*_ in gaps if z>=4096 and g>128]
assert [(z,p) for z,p,*_ in sample]==expected
assert len(set(row[5] for row in sample))==len(sample)
for z,p,v,s,t,q,y in sample:
    assert v<=77 and valid(p,z,v,s) and t==p+v-s and q==p-s and y==z-t
result=dict(status="exploratory, no Lean check",terms_sha256=digest,python=sys.version,cutoff=N-1,
    g_above48=len(gaps),groups=groups,probes=chosen,near=near,search_s_cap_exclusive=1<<17,
    selection_rows=len(sample),selection_max_s=max(r[3] for r in sample),selection_max_v=max(r[2] for r in sample),
    fixed_v=1,last_block=X,g_above128_last=len(last),grid_hist=hist,best_x=x,
    count=m,first=matches[0],last=matches[-1])
print({k:v for k,v in result.items() if k!='grid_hist'})
Path("check.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
Path("reuse.tsv").write_text("p\tz\ts\tt\tx\ty\n"+''.join(f"{p}\t{z}\t{p-x}\t{x+1}\t{x}\t{z-x-1}\n" for p,z in matches),encoding='ascii')
