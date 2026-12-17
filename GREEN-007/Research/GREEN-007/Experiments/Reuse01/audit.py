"""Independent readback for Reuse01. Only Python standard library. No compare imports."""
from pathlib import Path
import csv, sys, json, hashlib, itertools, collections
from collections import Counter, defaultdict
from contextlib import ExitStack
D=Path(sys.argv[1])
T=Path(sys.argv[2]); A=Path(sys.argv[3])
def require(ok,*where):
    if not ok: raise ValueError(where)
def read(fn):
    with (D/(fn+'.tsv')).open() as f:
        yield from csv.DictReader(f,delimiter='\t')
def table(fn,heads):
    fd=stack.enter_context((D/(fn+'.tsv')).open('x',newline=''))
    w=csv.writer(fd,delimiter='\t',lineterminator='\n')
    w.writerow(heads.split())
    return w.writerow
def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
require([digest(T),digest(A)]==[l.split()[0] for l in Path('inputs.sha256').read_text().splitlines()],'inputs')
U=bytearray(1<<26); pairs=Counter(); small=[]
for q in range(1,4097):
    if q<=2 or pairs[q]==1:
        pairs.update(q+y for y in small if q+y<=4096)
        small.append(q)
V=[q for q in small if q<=128]
P={};Z={};G={};J={};parent={}; p=0
with T.open('rb') as f:
    next(f)
    for n,line in enumerate(f,1):
        z,a,b=map(int,line.split())
        if not (p<z<len(U) and ((z<=2 and z==n) or (0<a<b<z and a+b==z and U[a] and U[b]))):
            raise ValueError(n,z)
        if z-p>=129:
            i=len(Z)+1
            P[i]=p; Z[i]=z; G[i]=z-p; J[i]=z.bit_length()-1; parent[i]=a
        U[z]=1; p=z
require(small==[q for q in range(1,4097) if U[q]],'small prefix')
require(n==4964115 and z==67108825 and len(Z)==7591 and min(J.values())>=12 and len(V)==30,'population')
print('Raw table hashes, all listed parent witnesses, complete gap population, forward sums through 4096 and 30 probes passed.',flush=True)
scan={i:[] for i in Z}; missing=Counter()
with A.open() as f,(D/'first.tsv').open() as other:
    next(f);next(other)
    for i in Z:
        p,z=P[i],Z[i]
        for v in V:
            zz,pp,a,b,vv,cnt,c,two=map(int,next(f).split())
            require((zz,pp,a,b,vv)==(z,p,parent[i],z-parent[i],v),'scan',i,v)
            d=p+v-c
            require(0<v<c<d<p and U[c] and U[d] and cnt>=1,'first',i,v)
            # Derive the two missing outputs using shifts, not mask inputs.
            h=G[i]-v
            order1=not U[d-v] and not U[c+h]
            order2=not U[c-v] and not U[d+h]
            mask=int(order1)+2*int(order2)
            up=int(not U[z-d])+2*int(not U[z-c])
            require([i,p,z,a,v,c,d,mask,up]==list(map(int,next(other).split())),'mask',i,v)
            opts=[]
            if order1:opts.append((c,d))
            if order2:opts.append((d,c))
            if not opts:missing[J[i]]+=1
            scan[i].append(opts)
    require(f.read()==other.read()=='','extra input rows')
require(sum(missing.values())==201,'bad first pairs')
cert=json.loads((D/'certificates.json').read_text())
def check_cardinality(label,choices,selected):
    # A partial assignment gives a lower bound. Its deficit must equal the
    # size of an explicit collection of gaps minus the size of its union of neighbors.
    evidence=cert[label]
    require(len(set(selected.values()))==len(selected),'duplicate',label)
    require(all(key in choices[i] for i,key in selected.items()),'edge',label)
    require(set(evidence['uncovered'])==Z.keys()-selected.keys(),'uncovered',label)
    empty={i for i in Z if not choices[i]}
    left=set(evidence['competing'])
    require(empty==set(evidence['empty']) and not empty&left,'empty',label)
    boundary={val for i in left for val in choices[i]}
    require(set(evidence['neighbors'])==boundary,'neighborhood',label)
    require(len(Z)-len(selected)==len(empty)+len(left)-len(boundary),'deficient set',label)
    return len(selected),len(empty),len(left)-len(boundary)
fixed=defaultdict(dict)
for rec in read('probe_selections'):
    tag=rec['side']+'_probe'+rec['v']; i=int(rec['id'])
    require(i not in fixed[tag],'double assigned')
    fixed[tag][i]=int(rec['coordinate'])
perprobe={(r['side'],int(r['v'])):r for r in read('probes') if r['scope']=='all'}
for side,base,idx in [('x',P,0),('y',Z,1)]:
    counts={}
    for k,v in enumerate(V):
        label=side+'_probe'+str(v)
        edges={i:[base[i]-pair[idx] for pair in scan[i][k]] for i in Z}
        count,void,loss=check_cardinality(label,edges,fixed[label])
        counts[v]=count
        r=perprobe[side,v]
        require([count,void,loss]==[int(r[key]) for key in ('matched_global','no_good_first_pair','unmatched_with_candidates')],'probe result')
        init=[vs[0] for vs in edges.values() if vs]
        require(int(r['distinct_first'])==len(set(init)) and int(r['assigned_first'])==len(init),'first probe')
    print(side,'best fixed probe match',max(counts.values()),'best probes',[k for k in V if counts[k]==max(counts.values())])
del fixed
print('First alternative masks, corrected shifts and 60 fixed-probe partial match and neighborhood checks passed.',flush=True)

# Instead of iterating over a radius r, use k with p-k in U. Then r=k+v.
# A left witness has x=p-r,y=g+k. A right witness has x=k,y=z-r.
minima={}; obstructions=[]; tests=0
with (D/'near.tsv').open() as f:
    next(f)
    for i in Z:
        p,z,g=P[i],Z[i],G[i]; lim=max(1024,g)
        require(2*lim+128<p,'small member bound')
        X={};Y={}
        for k in range(1,lim):
            if not U[p-k]: continue
            for v in V:
                r=k+v
                if r>lim:break
                if not U[r]:continue
                tests+=1
                if not U[p-r] and not U[g+k]: X[r]=min(v,X.get(r,v))
                if not U[k] and not U[z-r]: Y[r]=min(v,Y.get(r,v))
        row=next(f).rstrip('\n').split('\t')
        require(int(row[0])==i,'near id')
        for q,(side,values) in enumerate([('x',X),('y',Y)]):
            saved=[tuple(map(int,s.split(':'))) for s in row[3+q].split(',')]
            part=[(r,v) for r,v in saved if r<=lim]
            require(sorted(values.items())==part and int(row[1+q])>=lim,'radius discrepancy',i,side)
            mx=min(values)
            minima[side,i]=(mx,values[mx])
            if mx>128 or mx>=g or mx>=72 and side=='x': obstructions.append((i,side,p,z,g,mx,values[mx]))
    require(f.read()=='','near extra row')
print('All retained r,v choices through max(1024,g) rebuilt by k offsets.',tests,'eligible combinations')
print('Hard rows',obstructions,flush=True)
sides={'x':P,'y':Z}
measures=defaultdict(dict)
for row in read('witnesses'):
    side,rule=row['side'],row['rule']
    i,j,p,z,a,g,v,s,t,x,y,key,r,h,clear=map(int,list(row.values())[2:])
    require((j,p,z,a,g)==(J[i],P[i],Z[i],parent[i],G[i]),'gap',i)
    require(v in V and 0<v<g and v<s<p and v<t<p and s!=t and U[s] and U[t] and s+t==p+v,'admissibility',i)
    require(0<x==p-s==t-v and 0<y==z-t==s+h and h==g-v and p<x+y==z-v<z,'identity',i)
    require(not U[x] and not U[y] and not U[x+y],'absence',i)
    require(key==(x if side=='x' else y) and r==sides[side][i]-key and clear==key-sides[side].get(i-1,0),'radius',i)
    if rule in ['first','nearest_first','match_first']:
        firsts=[(aa if side=='x' else bb,vv) for vv,pairs in zip(V,scan[i]) for aa,bb in pairs]
        require((r,v) in firsts,'first edge')
        if rule=='first':require((r,v)==firsts[0],'order')
        if rule=='nearest_first':require((r,v)==min(firsts),'first nearest')
    else:
        require((r,v)==minima[side,i],'nonminimal choice in these data',side,rule,i)
    require(i not in measures[side,rule],'duplicate assignment')
    measures[side,rule][i]=(key,r,v)
for side,base in sides.items():
    opt=max(minima[side,i][0] for i in Z)
    for rule in ['nearest','first','nearest_first','greedy','match_first','cap128','strict_gap','tight','one_less']:
        selected={i:row[0] for i,row in measures[side,rule].items()}
        if rule=='match_first':
            adj={i:{base[i]-pair[side=='y'] for pairs in scan[i] for pair in pairs} for i in Z}
            check_cardinality(side+'_'+rule,adj,selected)
        elif rule in ('cap128','strict_gap','tight','one_less'):
            caps={'cap128':128,'tight':opt,'one_less':opt-1}
            expected={i for i in Z if minima[side,i][0]<=caps.get(rule,G[i]-1)}
            require(set(selected)==expected and len(set(selected.values()))==len(selected),'cap selection',rule)
            require(set(cert[side+'_'+rule]['empty'])==Z.keys()-expected,'empty cap rows')
        else: require(len(selected)==len(Z),'incomplete')
    require(measures[side,'nearest']==measures[side,'tight']==measures[side,'greedy'],'nearest identity')
print('Every emitted witness independently checked for admission, orientation, radius, both holes, sum and selected value.')
allids=list(Z)
groups={'all':allids,'a339':[i for i in Z if parent[i]==339],**{str(j):[i for i in Z if J[i]==j] for j in range(12,26)}}
for row in read('blocks'):
    side,rule,scope=row['side'],row['rule'],row['scope']
    ids=groups[scope]; pick=measures[side,rule]
    who={}
    for i in sorted(pick):who.setdefault(pick[i][0],i)
    taken=[i for i in ids if i in pick]
    values=[pick[i][0] for i in taken]; radii=sorted(pick[i][1] for i in taken)
    n=len(taken)
    nums=[len(ids),n,len(ids)-n,len(set(values)),n-len(set(values)),
        sum(who[pick[i][0]]!=i for i in taken),sum(J[who[pick[i][0]]]!=J[i] for i in taken)]
    require(nums==list(map(int,list(row.values())[3:10])),'block counts',side,rule,scope)
    if n:
        top=max(taken,key=lambda i:pick[i][1])
        quantiles=[radii[(n-1)//2],radii[(n*95-1)//100],radii[-1],Z[top]]
        require(quantiles==list(map(int,list(row.values())[12:16])),'quantile',scope)
        require(Counter(values).most_common(1)[0]==(int(row['mode_value']),int(row['mode_count'])),'mode')
    require([sum(r>128 for r in radii),sum(pick[i][1]>=G[i] for i in taken),
            sum(pick[i][0]<=sides[side].get(i-1,0) for i in taken)]==list(map(int,list(row.values())[16:])),'tails')

with ExitStack() as stack:
    profiles=table('profiles','side scope radius v count')
    details=table('exceptions','side id j p z a g v s t x y radius prev_endpoint clearance previous_gap_z previous_gap_p')
    attr=table('template','scope gaps first_pair_bad_rows s3_v1_ok p_minus2_missing p_minus3_present g_plus2_present')
    for label,ids in groups.items():
        attr([label,len(ids),sum(missing.values()) if label=='all' else sum(not pairs for i in ids for pairs in scan[i]),
              sum(U[P[i]-2] and not U[P[i]-3] and not U[G[i]+2] for i in ids),
              sum(not U[P[i]-2] for i in ids),sum(U[P[i]-3] for i in ids),sum(U[G[i]+2] for i in ids)])
        for side in sides:
            for (r,v),m in Counter(minima[side,i] for i in ids).most_common():profiles([side,label,r,v,m])
    for i,side,p,z,g,m,v in obstructions:
        s,t=(m,p+v-m) if side=='x' else (p+v-m,m)
        key=sides[side][i]-m; prev=sides[side].get(i-1,0)
        details([side,i,J[i],p,z,parent[i],g,v,s,t,p-s,z-t,m,prev,key-prev,Z.get(i-1),P.get(i-1)])
print('All block totals, multiplicities and radii verified against selections. Post hoc profile data written. AUDIT PASS')
