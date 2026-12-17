"""Lead cross-check, Python 3 standard library. All calculations exploratory."""
import sys,hashlib,math,json,csv,platform
from pathlib import Path
from decimal import Decimal as D, localcontext
from collections import Counter
p=Path(__file__).resolve().parent
proj=p.parents[1]
src=proj/'Experiments'/'E02'
raw=Path(sys.argv[1]) if len(sys.argv)>1 else src/'run'/'terms.tsv'
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
rawhash=digest(raw)
assert rawhash=='72e11af23e53542025c1229a9dcf057c24004f426fd7c987443e5f695b450959'
assert digest(src/'Protocol.md')=='8de89058f63aa9bf6344351c80d83c6726f5b955b3bc76e0590f736d7e91383a'
# Redo membership using forward additions through exactly 61,451.
N=61451
cnt=[0]*(N+1)
pairs={}
U=[]
for x in range(1,N+1):
    if x>2 and cnt[x]!=1:continue
    for a in U:
        if a+x>N: break
        cnt[a+x]+=1
        if cnt[a+x]==1: pairs[a+x]=(a,x)
    U.append(x)
assert len(U)==4728 and U[-1]==N and U[:5]==[1,2,3,4,6]
prev=dict(zip(U[1:],U))
x=N
edges=[]
while x!=2:
    a,b=pairs[x]
    edges.append(dict(x=x,length=a,parent=b,ordinary_gap=x-prev[x]))
    x=b
heavy=[e for e in edges if e['length']>1000]
path=dict(terms=len(U),endpoint=N,edges=len(edges),length=sum(e['length'] for e in edges),
          heavy_steps=heavy,heavy_length=sum(e['length'] for e in heavy),
          ordinary_gap_at_heavy_steps=sum(e['ordinary_gap'] for e in heavy),
          ordinary_gap_full_prefix=sum(x-prev[x] for x in U[2:] if pairs[x][0]>1000))
assert (path['edges'],len(heavy),path['heavy_length'],path['length'],path['ordinary_gap_full_prefix'])==(116,6,49294,61449,2883)
P,Q=15910000360709,38875178497725
L,R=2**24,2**25
tot=Counter()
bins=Counter()
selected=[]
maxdepth=(0,0)
firstmiss=None
last=0
# E02 is a shared input. This reselects from all 2,482,471 rows.
with raw.open('rb') as f:
    assert next(f).split()==[b'x',b'a',b'b']
    for i,line in enumerate(f,1):
        x,a,b=map(int,line.split())
        assert last<x<R and (i<=2 or (0<a<b and a+b==x))
        if x<=N:assert U[i-1]==x and (i<=2 or pairs[x]==(a,b))
        g=x-last
        last=x
        if x>=L//4:
            z=3*(P*x%Q)
            dep=max(Q-z,z-2*Q,0)
            maxdepth=max(maxdepth,(dep,x))
            if 10*dep>Q and firstmiss is None:firstmiss=x
            tot['outside_03_07']+=int(10*dep>Q)
            tot['above_min_parent']+=1
            if x>=L:
                tot['terms']+=1
                tot['total_gaps']+=g
                bins[g.bit_length()-1]+=g
                if a>1000:
                    tot['large_a']+=1
                    tot['gap_large_a']+=g
                if 4*a>=x:
                    selected.append((i,x,a,b))
assert i==2482471
with (src/'run'/'selection.tsv').open() as f:
    assert selected==[tuple(map(int,row)) for row in list(csv.reader(f,delimiter='\t'))[1:]]
def pi():
    # Chudnovsky series, independent numerical implementation.
    s=D(0)
    for k in range(9):
        s+=D(math.factorial(6*k)*(13591409+545140134*k))/D(math.factorial(3*k)*math.factorial(k)**3*(-640320)**(3*k))
    return 426880*D(10005).sqrt()/s
with localcontext() as c:
    c.prec=85
    tau=2*pi()
    angles={'A':D('2.5714474995'),'B':tau*P/Q}
    def dist(v,angle):
        y=v*angle%tau
        return min(abs(y-tau/3),abs(y-tau*2/3))
    rows={}
    with (src/'run'/'triples.tsv').open() as f:
        for t in csv.DictReader(f,delimiter='\t'):
            rows[t['angle'],int(t['x'])]=t
    assert len(rows)==len(selected)*2
    checks={}
    for name,alpha in angles.items():
        failures=[]
        worst=D(-1)
        for ii,x,a,b in selected:
            row=rows[name,x]
            assert list(map(int,(row['i'],row['a'],row['b'])))==[ii,a,b]
            for z,label in zip((x,a,b),'xab'):
                delta=dist(z,alpha)
                assert abs(delta-D(row['d_'+label]))<D('1.01e-24')
                if delta>worst:worst=delta;at=(x,z,label)
            passed=max(dist(z,alpha) for z in (x,a,b))<=D('0.03')
            assert passed==bool(int(row['pass']))
            if not passed:failures.append(x)
        checks[name]=dict(pass_count=len(selected)-len(failures),failures=failures,worst=str(worst),at=at)
    checks['max_outside_middle_third_B']={'x':maxdepth[1],'numerator':maxdepth[0],'denominator':3*Q,'radians':str(tau*maxdepth[0]/(3*Q)),'first_miss_wide_window':firstmiss}
out=dict(status='exploratory only',python=platform.python_version(),sha256=rawhash,short_path=path,counts=dict(tot),by_gap_floor_log2=dict(sorted(bins.items())),selected=len(selected),angles=checks)
print(json.dumps(out,indent=2))
