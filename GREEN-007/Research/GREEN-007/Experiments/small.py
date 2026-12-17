"""Independent U(1,2) by scattering every new pair onto future integers.
No reflected bits, no generator code. Exhaust paths literally on the small prefix.
"""
from pathlib import Path
import sys
import itertools

dst=Path(sys.argv[1])
N=65535
thresholds=[16,64,256,1024]
count=[0]*(N+1)
first=[0]*(N+1)
members=[1,2]
parents={1:(0,0),2:(0,0)}
count[3]=first[3]=1
for t in range(3,N+1):
    if count[t]!=1:
        continue
    a=first[t]
    parents[t]=(a,t-a)
    for s in members:
        if s+t>N:
            break
        count[s+t]+=1
        if count[s+t]==1:
            first[s+t]=s
    members.append(t)

if members[:13]!=[1,2,3,4,6,8,11,13,16,18,26,28,36]:
    raise ValueError("published start")
with (dst/'terms.tsv').open() as f:
    if next(f).strip().split()!=['x','a','b']:
        raise ValueError("header")
    rows=list(itertools.takewhile(lambda r:r[0]<=N,(tuple(map(int,z.split())) for z in f)))
reference=[(u,*parents[u]) for u in members]
if rows!=reference:
    raise ValueError("prefix mismatch",next((r,q) for r,q in itertools.zip_longest(rows,reference) if r!=q))
print("Entire independent forward-sum prefix and both parents agree through",N)
print("members",len(members),"last",members[-1],"no representation",count[3:].count(0),"multiple",sum(c>1 for c in count[3:]))
with (dst/'small-paths.tsv').open('x') as out:
    print('x','depth','D16','D64','D256','D1024',file=out,sep='\t')
    for x in members[2:]:
        u=x
        path=[]
        while u!=2:
            a,b=parents[u]
            if not (0<a<b<u and a+b==u):
                raise ValueError("path edge",u)
            path.append(a)
            u=b
        if sum(path)!=x-2:
            raise ValueError("path sum",x)
        print(x,len(path),*(sum(a for a in path if a>k) for k in thresholds),file=out,sep='\t')
print("Literal path descent for",len(members)-2,"nonseeds saved in small-paths.tsv")
