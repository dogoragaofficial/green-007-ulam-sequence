"""Independent of scan, regenerate the prefix needed for the finite probes. Exploratory."""
import json
from itertools import combinations
U={1,2}
rep={}
for z in range(3,257):
    reps=[v for v in range(1,(z+1)//2) if v in U and z-v in U]
    rep[z]=len(reps)
    if len(reps)==1: U.add(z)
W={1,2,3,4,6,8,47,48,53,57}
K={1,2,3,4,6,8}
assert W<=U and {49,50,55,59}.isdisjoint(U)
V={u for u in U if u<=128}
translate=lambda S,r:{v for v in S if v+r in U}
def independent_sets(S):
    if not S:
        yield set(); return
    x=min(S)
    yield from independent_sets(S-{x})
    for B in independent_sets({y for y in S if y>x and y-x not in U}):yield B|{x}
ind=list(independent_sets(W))
cov=ind+[translate(W,r) for r in sorted(U) if r<=57]
assert max(len(S|T)for S in cov for T in ind)<=8
assert max(len(S)for S in cov)<=6
pairs=[]
while True:
    free=V-{v for edge in pairs for v in edge}
    edges=[(a,b)for a,b in combinations(sorted(free),2) if b-a in U]
    if not edges:break
    deg=lambda x:sum(x in e for e in edges)
    pairs.append(min(edges,key=lambda e:(min(map(deg,e)),sum(map(deg,e)))))
info={'status':'Exploratory only','prefix_through_59':sorted(x for x in U if x<=59),
'counts_3_to_59':[rep[z]for z in range(3,60)],
'translations_first_six':{r:sorted(translate(K,r))for r in sorted(K)},
'max_covered_on_W_single':max(map(len,cov)),
'max_covered_on_W_double':max(len(S|T)for S in cov for T in ind),
'matching':pairs,'small_r_through_128':{r:len(translate(V,r))for r in sorted(V)}}
print(json.dumps(info))
with open('boundary.json','w') as f:json.dump(info,f,indent=2)
