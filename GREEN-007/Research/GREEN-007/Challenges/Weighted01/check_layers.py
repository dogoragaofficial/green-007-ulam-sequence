"""Second implementation. Weighted01 exploration, 17 Dec 2026.
Does not import layers.py. Tests the same finite input, not a proof of it.
Pass a directory with rows.tsv and summary.tsv. Requires assertions on.
"""
import csv,sys,hashlib
from pathlib import Path
from collections import Counter
from fractions import Fraction
from math import isqrt
if not __debug__:
    raise RuntimeError('Assertions required')
folder=Path(sys.argv[1])
def table(name,keys):
    with (folder/(name+'.tsv')).open(encoding='ascii') as f:
        lines=list(csv.DictReader(f,delimiter='\t'))
    out={tuple(int(h[k]) for k in keys):h for h in lines}
    assert len(out)==len(lines)
    return out
rows=table('rows',['j','r'])
totals=table('summary',['j','T'])
assert len(rows)==156 and len(totals)==26
D=10**12
F=409258580317
def signed(x):
    return (x*F+D//2)%D-D//2
def radius(x):
    return max(0,D-3*abs(signed(x)))
def cf(P,tol,n):
    # Successive continued-fraction denominators give the first threshold hit.
    x,y=P%D,D
    a,b=1,0
    while y:
        q,rem=divmod(x,y)
        x,y=y,rem
        a,b=b,q*b+a
        if b>n:
            return 0
        if abs((b*P+D//2)%D-D//2)<=tol:
            return b
    raise AssertionError
def fits(N,X,t,num,den):
    # floor(16*den*sqrt(X/t)/16) exactly, permitting rational free parts
    return 16*den*N<=16*num+isqrt(den*den*(X//t))
def peak(c):
    return min(c,key=lambda a:(-c[a],a)) if c else 0
def checkrow(record,values):
    assert set(record)==set(values)
    for k in record:
        assert record[k]==str(values[k]),(record,k,values[k])
def side(x,v):
    m=signed(x)
    assert D-v<=3*abs(m)<=D+2*v
    return int(m>0)
source=Path('../../Experiments/E02/run/terms.tsv')
assert hashlib.sha256(source.read_bytes()).hexdigest()=='72e11af23e53542025c1229a9dcf057c24004f426fd7c987443e5f695b450959'
with source.open() as f:
    assert f.readline().split()==['x','a','b']
    prev=0
    # Keep only outliers for the envelope, retaining their true heights.
    outliers=[]
    token=f.readline()
    count=0
    nc=0
    for j in range(12,25):
        X=2**j
        overs=[]
        excess={64:0,128:0}
        weight={64:0,128:0}
        size=0
        while token:
            x,a,b=map(int,token.split())
            if x>=2*X:
                break
            if radius(x)>0:
                outliers.append((x,radius(x)))
            gap=x-prev
            if x>=X:
                size+=1
                assert gap>0 and gap<=a<b and a+b==x
                if a>64:
                    overs.append((x,a,b,gap))
                for T in (64,128):
                    excess[T]+=max(0,gap-T)
                    if gap>T:
                        weight[T]+=(1<<(gap-1).bit_length())-T
            count+=1
            prev=x
            token=f.readline()
        narrow=set()
        caps={}
        failures=[]
        for r in range(6,j):
            t=2**r
            v=max((u for y,u in outliers if y>t),default=0)
            valid=4*v<D
            m=t+1
            eligible=[(x,a,b) for x,a,b,g in overs if a>t]
            if valid:
                ret=cf(F,v,2*X-1)
                old=cf(3*F,4*v,2*X-1)
                last=[0,0]
                for x,a,b in eligible:
                    nc+=1
                    s=side(x,v)
                    assert side(a,v)==side(b,v)==1-s
                    assert ret>0 and b-a>=ret and x-last[s]>=ret
                    last[s]=x
                    narrow.add(x)
                capacity=0 if ret==0 else min(X,2*(1+(X-1)//ret),2*((2*X-1-2*m)//ret))
            else:
                ret=old=-1
                capacity=X
            assert len(eligible)<=capacity
            caps[t]=capacity
            events=[(a,b) for x,a,b,g in overs if g>=t+1]
            n=len(events)
            mc=Counter(a for a,b in events)
            out=Counter(y for pair in events for y in pair if radius(y)>0)
            s_ok=fits(n,X,t,capacity,16*t)
            d1=fits(n,X,t,X*64,16*t*t)
            d2=fits(n,X,t,X*128,16*t*t)
            if not d1 or not s_ok or (r>=7 and not d2):
                failures.append(t)
            checkrow(rows[j,r],dict(j=j,r=r,X=X,t=t,M=m,delta=v,R=ret,old=old,P=capacity,
                parent_gt_t=len(eligible),N=n,moderate=sum(a<t*t for a,b in events),
                a_star=peak(mc),a_uses=mc[peak(mc)],outside_star=peak(out),outside_uses=out[peak(out)],
                spacing=int(s_ok),direct64=int(d1),direct128=int(d2) if r>=7 else '-'))
        if failures:
            print('threshold failures, j and t',j,failures)
        for T in (64,128):
            active=[p for p in caps if p>=T]
            cost=sum(t*caps[t] for t in active)
            geo=sum(caps[t] for t in active)
            dd=sum(rows[j,t.bit_length()-1]['direct'+str(T)]=='0' for t in active)
            ss=sum(rows[j,t.bit_length()-1]['spacing']=='0' for t in active)
            checkrow(totals[j,T],dict(j=j,X=X,T=T,terms=size,checked_narrow=len(narrow),
                     excess=excess[T],weight=weight[T],weight_over_X=Fraction(weight[T],X),
                     cap_over_16X=Fraction(geo,16*X),raw_over_X=Fraction(cost,X),
                     fail_direct=dd,fail_spacing=ss))
    assert not token
    print('exploratory internal comparison: all fields agree',len(rows),len(totals))
    print('terms',count,'last',prev,'band checks with multiplicity',nc)
    for T in (64,128):
        print('T',T,'max cap/(16X), j',max((Fraction(z['cap_over_16X']),j) for (j,m),z in totals.items() if m==T))
