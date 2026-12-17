"""Independent arithmetic and example check. Pair counts and minimal edges rely on all-fields check in audit_rows.cpp. Run CPython without -O."""
import hashlib, json, platform, sys
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations
assert __debug__
P=Path("../../../Architect/GapForcing01")
old=Path("../../Gap02")
data=old/"Extend/run01/terms.tsv"
def sha(f):
    with open(f,'rb') as src: return hashlib.file_digest(src,'sha256').hexdigest()
print("Exploratory finite checks only",platform.platform(),sys.version)
for f in [Path(__file__),P/'audit.json',P/'classes.json',P/'boundary.json',P/'scan.tsv',data,old/'results.json']:
    print(f,sha(f))
q=json.loads((P/'audit.json').read_bytes())
k=json.loads((P/'classes.json').read_bytes())
d=json.loads((P/'boundary.json').read_bytes())
g2=json.loads((old/'results.json').read_bytes())
assert sha(data)==g2['source']=='f22cf2f57902b7cc1894dd04e4d7e88fd33ba54a0ea927ddf2b0d8676da7ecb2'
assert sha(P/'scan.tsv')==q['hash']['scan.tsv']
# Independent forward generation by marking all pairs through 4096.
A=[]; B=Counter()
for x in range(1,4097):
    if x<=2 or B[x]==1:
        B.update(x+y for y in A)
        A.append(x)
assert d['counts_3_to_59']==[B[z] for z in range(3,60)]
assert d['prefix_through_59']==[x for x in A if x<=59]
V=[x for x in A if x<=128]
K=V[:6]
W=K+[47,48,53,57]
assert len(V)==30 and set(W)<=set(V)
assert d['translations_first_six']=={str(r):[x for x in K if r+x in A] for r in K}
assert d['small_r_through_128']=={str(r):sum(x+r in A for x in V) for r in V}
edges=d['matching']; assert len(edges)==14 and len(set(sum(edges,[])))==28
assert all(x<y and {x,y,y-x}<=set(V) for x,y in edges)
ind=[]
for n in range(1<<len(W)):
    r={a for j,a in enumerate(W) if n>>j&1}
    if all(abs(a-b) not in A for a,b in combinations(r,2)): ind.append(r)
extra=[{a for a in W if a+r in A} for r in V if r<=57]
assert max(map(len,ind+extra))==d['max_covered_on_W_single']==4
assert max(len(r|s) for r in ind+extra for s in ind)==d['max_covered_on_W_double']==8
assert {49,50,55,59}.isdisjoint(A)
print('Probe counts, small translations, sizes, matching and coverage bounds in boundary.json agree.')
# Original table, including every cross-block predecessor.
U=bytearray(1<<26)
L=[]
p=0
with data.open('rb') as src:
    next(src)
    for line in src:
        z,a,b=map(int,line.split())
        assert z>p
        if z>2: assert a<b and U[a] and U[b] and a+b==z
        U[z]=1
        if z-p>128 and z>=4096: L.append((p,z,pa,pb,a,b))
        p,pa,pb=z,a,b
assert A==[s for s in range(1,4097) if U[s]]
print('Forward generation through 4096 agrees.')
def missing_pair(p,z,u,w):
    return not U[p-u] and not U[z-w]
def explain(p,z,v,c):
    S=p+v; d=S-c; h=z-S
    assert U[p] and U[z] and U[v] and v<c<d<p and U[c] and U[d] and h>0
    right=[(x,x+h,int(U[x+h])) for x in (c,d)]
    mixed=[(u,w,p-u,z-w,int(U[p-u]),int(U[z-w])) for u,w in [(c,d),(d,c)]]
    print('p,z,v,c,d,h',p,z,v,c,d,h,'upward (source,result,present)',right,'mixed (u,w,x,y,present(x),present(y))',mixed)
assert [(x,5-x) for x in A if 1<x<5-x and 5-x in A]==[(2,3)]
explain(4,6,1,2)
tot=defaultdict(Counter)
cl={name:[0,0,0] for name in k}
lost=Counter(); one=Counter(); hole=Counter(); hole339=Counter(); summand=Counter()
correct=Counter(); legacy=Counter()
firstlost=firstbad=firstdiff=first168=None
with (P/"scan.tsv").open('rb') as src:
    next(src)
    for p,z,pa,pb,a,b in L:
        groups=['all',str(z.bit_length()-1)]
        if a==339:groups.append('a339')
        def reflect(x,l,r):
            return {l,r}|({x//2} if x%2==0 and U[x//2] else set())
        E=reflect(p,pa,pb); F=reflect(z,a,b)
        shared=E&F
        for g in groups:
            cl[g][len(shared)]+=1
            tot[g].update(events=1,events_a339=int(a==339),common_special_gaps=bool(shared))
        for v in V:
            Z,P0,A0,B0,V0,r,c0,c2=map(int,next(src).split())
            assert (z,p,a,b,v)==(Z,P0,A0,B0,V0)
            s=p+v; h=z-s
            assert p<s<z and not U[s] and not U[z-v]
            d0=s-c0
            assert U[c0] and U[d0] and v<c0<d0<p
            # Work with oriented first coordinates. Each bad orientation is detected
            # either from a hit p-u in U (u in E), or z-(s-u) in U (s-u in F).
            def allowed(u):
                return v<u<p and 2*u!=s and U[u] and U[s-u]
            left={u for u in E if allowed(u)}
            right={s-w for w in F if allowed(s-w)}
            bad=left|right
            assert all(not missing_pair(p,z,u,s-u) for u in bad)
            dead=sorted(u for u in bad if 2*u<s and s-u in bad)
            both_right=sum(2*u<s and s-u in right for u in right)
            both_left=sum(2*u<s and s-u in left for u in left)
            common=sum(u in shared or s-u in shared for u in dead)
            if dead and not firstbad: firstbad=(p,z,v,dead[0])
            assert len(bad)<=len(E)+len(F) and len(bad)<=2*r
            inter={min(x,s-x) for x in right}
            assert bool(c2)==(len(inter)<r)
            if not c2:
                lost[v]+=1
                if not firstlost:firstlost=(p,z,v,c0)
            if r==1:one[v]+=1
            for u in (c0,d0):
                summand[u]+=1
                if not U[u+h]:
                    hole[u+h]+=1; correct[u,h]+=1
                    if a==339: hole339[u+h]+=1
                    if u+h==168 and first168 is None:first168=(p,z,v,c0)
                if not U[z-u]:
                    legacy[u,h]+=1
                if U[z-u]!=U[u+h] and firstdiff is None:firstdiff=(p,z,v,c0)
            vals=dict(rows=1,alternatives=r,row_r1=r==1,rows_no_double_right_hole=int(not c2),
                      rows_no_two_hole_orientation=len(bad)==2*r,
                      accepted_right_a=s-a in right,accepted_right_b=s-b in right,
                      accepted_right_diagonal=sum(2*(s-u)==z for u in right),
                      alternatives_both_right_survive=both_right,alternatives_single_right_survive=len(right)-2*both_right,
                      mixed_two_hole_pairs=2*r-len(bad),failed_orientations=len(bad),
                      edges_without_two_hole_orientation=len(dead),both_left_survive=both_left,common_exception=common)
            for g in groups: tot[g].update(vals)
    assert src.read()==b''
for g,m in q['counts'].items(): assert m==dict(tot[g]),(g,m,dict(tot[g]))
for g,v in cl.items():
    assert k[g]=={'H0_H1_H2':v,'lower':sum(x*y for x,y in zip(v,[28,13,2]))}
for row in g2['blocks']:
    group=tot[str(row['j'])]
    assert group['events']==row['128']['tests'][0]['N']
    assert group['events_a339']==row['a339_at_g_gt_128']
assert q['no_double_right_hole_by_v']=={str(v):n for v,n in lost.items()}
assert q['single_alt_by_v']=={str(v):n for v,n in one.items()}
for name,C in [('hole',hole),('hole_339',hole339),('source_shift',legacy),('summand',summand)]:
    expect=q['first_witness'][name]
    assert len(C)==expect['keys']
    assert [n for x,n in expect['most_common']]==sorted(C.values(),reverse=True)[:5]
    for key,n in expect['most_common']:assert C[tuple(key) if isinstance(key,list) else key]==n
print("All aggregate count fields, block counts, classes and computed weighted expressions agree.")
for g in ['all','a339','25']:
    print(g,k[g],dict(tot[g]))
print('lost by v',dict(lost),'single by v',dict(one))
for label,val in [('first blocked mixed alternative',firstbad),('first no double upward',firstlost),('first mismatch',firstdiff),('first missing 168',first168)]:
    print(label);explain(*val)
print('Counts by missing value',hole.most_common(5),'and on subset 339',hole339.most_common(5))
print('Legacy source-shift, actually (opposite summand, shift), keys',len(legacy),'top',legacy.most_common(5))
print('Correct (shifted summand, shift), keys',len(correct),'top',correct.most_common(8))
print('Count of (3,143) when shifted value is missing',correct[3,143],'legacy',legacy[3,143])
print('Symmetric discrepancy mass/2',sum((correct-legacy).values()),sum((legacy-correct).values()))
print('Keys with unequal counts',sum(correct[x]!=legacy[x] for x in correct.keys()|legacy.keys()))
print('Counts of 168',hole[168],hole339[168])
print('Exploratory only. No Lean certificate.')
