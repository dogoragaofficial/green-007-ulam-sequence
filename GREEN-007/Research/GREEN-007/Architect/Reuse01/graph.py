"""Cross-gap test on the fixed large-coordinate sample from check.py."""
from pathlib import Path
import json
from hashlib import sha256
assert __debug__
table=Path('../../Lead/Gap02/Extend/run01/terms.tsv')
U=bytearray(1<<26)
with table.open('rb') as f:
    next(f)
    for line in f:U[int(line.split()[0])]=1
with open('reuse.tsv') as f:
    next(f)
    rows=[tuple(map(int,l.split())) for l in f]
x=rows[0][4]
P=[r[0] for r in rows]
assert all(w==x and p<=2*x and p-s==x and U[s] and U[p] and not U[x] and z-p>128 for p,z,s,t,w,y in rows)
assert all(q>p+128 for p,q in zip(P,P[1:]))
edges=set()
charges=[set() for _ in P]
types=[0,0,0]
for j,q in enumerate(P):
    for i in range(j):
        p=P[i]
        h=q-p
        assert h<x
        for k,(b,w) in enumerate([(j,p),(j,p-x),(i,q-x)]):
            diff=P[b]-w
            assert diff==(h,h+x,x-h)[k]
            if U[diff]:
                types[k]+=1
                charges[b].add(w)
                edges.add((i,j))
assert max(map(len,charges))<=3
keep=set()
neighbors=[set() for _ in P]
for i,j in edges:
    neighbors[i].add(j)
    neighbors[j].add(i)
for i in range(len(P)):
    if keep.isdisjoint(neighbors[i]):keep.add(i)
flat=[v for i in sorted(keep) for v in (P[i]-x,P[i])]
assert len(set(flat))==len(flat)
assert not any(U[abs(v-flat[j])] for i,v in enumerate(flat) for j in range(i))
out=dict(status="exploratory, no Lean check",reuse_sha256=sha256(Path('reuse.tsv').read_bytes()).hexdigest(),
    x=x,rows=len(P),edges=len(edges),types=types,max_charged=max(map(len,charges)),
    lower_by_7=(len(P)+6)//7,retained=len(keep),excluded_zero_based=sorted(set(range(len(P)))-keep))
Path('graph.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print({k:v for k,v in out.items() if not isinstance(v,list) or len(v)<10})
