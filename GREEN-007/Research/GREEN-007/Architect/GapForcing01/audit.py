"""Finite exploratory counts and independent small row checks. Python 3.13 stdlib."""
from pathlib import Path
from collections import Counter,defaultdict
import hashlib, json,sys,platform
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
assert __debug__
base=Path('../../Lead/Gap02')
terms=base/'Extend/run01/terms.tsv'
results=base/'results.json'
data=json.loads(results.read_bytes())
assert sha(terms)==data['source']=='f22cf2f57902b7cc1894dd04e4d7e88fd33ba54a0ea927ddf2b0d8676da7ecb2'
obs={'status':'Exploratory only, not a certificate','python':sys.version,'platform':platform.platform(),
     'hash':{str(f):sha(f) for f in [terms,results,Path("scan.tsv"),Path("scan.cpp"),Path('scan.sh'),Path('audit.py')]}}
U=bytearray(2**26)
events={}; prev=0
small=[]
def special(z,a,b):
    if z<3:return set()
    return {a,b} | ({z//2} if z%2==0 and U[z//2] else set())
with terms.open('rb') as f:
    assert next(f)==b'x\ta\tb\n'
    for line in f:
        z,a,b=map(int,line.split())
        U[z]=1
        if z<2**17: small.append(z)
        if z>=2**12 and z-prev>128:
            events[z]=(prev,a,b,special(z,a,b),special(prev,pa,pb))
        prev,pa,pb=z,a,b
V={v for v in small if v<=128}
assert len(V)==30
blocks={s['j']:s for s in data['blocks']}
counts=defaultdict(Counter)
zrows=defaultdict(set)
seen=defaultdict(Counter)
examples={}
first_hole3=Counter()
mins=Counter()
def mark(key,value):
    if key not in examples: examples[key]=value
with open('scan.tsv') as f:
    next(f)
    for line in f:
        z,p,a,b,v,r,c0,c2=map(int,line.split())
        assert (p,a,b)==events[z][:3] and v in V and v not in zrows[z]
        zrows[z].add(v)
        SZ,SP=events[z][3:]
        j=z.bit_length()-1
        h=z-p-v; S=p+v
        def valid(c):
            d=S-c
            return v<c<d<p and U[c] and U[d]
        def orient(c):
            d=S-c
            return int(not U[p-d] and not U[z-c])+int(not U[p-c] and not U[z-d])
        assert valid(c0) and r>=1
        if c2: assert valid(c2) and not U[z-c2] and not U[z-S+c2]
        exc={min(e,S-e) for e in SP|SZ if valid(min(e,S-e))}
        eA=eB=eM=zero=one=mixed_fail=both_survive=common=bothP=0
        for c in sorted(exc):
            d=S-c; edge={c,d}
            for w in edge:
                assert bool(U[p-w])==(w in SP)
                assert bool(U[z-w])==(w in SZ)
            eA+=a in edge;eB+=b in edge;eM+=(2*c==z or 2*d==z)
            zero+=len(edge&SZ)==2;one+=len(edge&SZ)==1
            mixed_fail+=2-orient(c)
            if orient(c)==0:
                assert (edge&SP&SZ or edge<=SZ or edge<=SP)
                both_survive+=1; common+=bool(edge&SP&SZ); bothP+=edge<=SP
                mark('no_two_hole_orientation',[z,p,a,b,v,c,d,sorted(SP),sorted(SZ)])
            if edge<=SZ:
                assert c==a and d*2==z
                mark('both_right_shifts_survive',[z,p,a,b,v,c,d])
            if 2*d==z:mark('right_diagonal',[z,p,a,b,v,c,d])
        assert zero+one<=r and (r>zero+one)==bool(c2)
        assert eA+eB+eM==one+2*zero
        assert mixed_fail<=len(SP)+len(SZ)
        if z<2**17:
            pairs=[c for c in small if v<c<S-c and U[S-c]]
            firstboth=next((c for c in pairs if not U[z-c] and not U[z-S+c]),0)
            assert len(pairs)==r and min(pairs)==c0 and firstboth==c2
            assert 2*r-mixed_fail==sum(orient(c) for c in pairs)
            obs['small_rows_checked']=obs.get('small_rows_checked',0)+1
        D=S-c0
        for u in (c0,D):
            if not U[z-u]:
                seen['hole'][z-u]+=1
                seen['source_shift'][u,h]+=1
                if a==339: seen['hole_339'][z-u]+=1
            seen['summand'][u]+=1
        if not c2:
            first_hole3[v]+=1
            mark('no_double_right_hole_row',[z,p,a,b,v,c0,D,r])
        if r==1:
            mins[v]+=1
            if both_survive:mark('only_alternative_no_mixed_pair',[z,p,a,b,v,c0,D])
        for g in ['all',str(j)]+(['a339'] if a==339 else []):
            counts[g].update(dict(events=int(v==1),events_a339=int(v==1 and a==339),rows=1,alternatives=r,
                row_r1=int(r==1),rows_no_double_right_hole=int(not c2),rows_no_two_hole_orientation=int(both_survive==r),
                accepted_right_a=eA,accepted_right_b=eB,accepted_right_diagonal=eM,
                alternatives_both_right_survive=zero,alternatives_single_right_survive=one,
                mixed_two_hole_pairs=2*r-mixed_fail,failed_orientations=mixed_fail,edges_without_two_hole_orientation=both_survive,
                both_left_survive=bothP,common_exception=common,
                common_special_gaps=int(v==1 and bool(SP&SZ))))
assert set(zrows)==set(events) and all(vs==V for vs in zrows.values())
for j,s in blocks.items():
    c=counts[str(j)]
    assert c['events']==s['128']['tests'][0]['N'] and c['events_a339']==s['a339_at_g_gt_128']
obs['counts']=dict(counts)
obs['examples']=examples
obs['first_witness']={k:{'keys':len(v),'most_common':v.most_common(5)} for k,v in seen.items()}
obs['no_double_right_hole_by_v']=dict(first_hole3)
obs['single_alt_by_v']=dict(mins)
# Small independent recurrence for boundary cases and exact double failures
prefix=[1,2]
for z in range(3,4097):
    reps=[c for c in prefix if c<z-c and U[z-c]]
    if len(reps)==1:prefix.append(z)
    assert (len(reps)==1)==bool(U[z])
small_ex={}
for p,z in zip(prefix[1:],prefix[2:]):
    for v in prefix:
        if v>=z-p:break
        S=p+v
        alt=[c for c in prefix if v<c<S-c and U[S-c]]
        assert alt
        for c in alt:
            d=S-c
            for key,yes in [('both_right',U[z-c] and U[z-d]),('both_left',U[p-c] and U[p-d]),('diagonal',2*d==z),('both_mixed_fail',orient(c)==0)]:
                if yes: small_ex.setdefault(key,[z,p,v,c,d,len(alt)])
        if not any(orient(c) for c in alt):small_ex.setdefault('whole_row_mixed_fail',[z,p,v,alt])
        if not any(not U[z-c] or not U[z-S+c] for c in alt):small_ex.setdefault('whole_row_right_fail',[z,p,v,alt])
obs['small_boundary']=small_ex
Path('audit.json').write_text(json.dumps(obs,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v if k!='counts' else {g:v[g] for g in ('all','a339','25')}for k,v in obs.items()},indent=2))
