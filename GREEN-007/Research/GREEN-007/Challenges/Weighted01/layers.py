"""Weighted01, 2026-12-17. Exploratory. CPython 3.13, standard library only.
Run with -B and assertions enabled. Inputs are the two experimenter tables.
The directory argument must be a new direct child of the current directory.
"""
from pathlib import Path
from array import array
from fractions import Fraction
from collections import Counter
import csv, hashlib, math, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
p,d = 409258580317,10**12
E1 = "9e8060b561f778e6c649a1d41fee08f4de3ba80a4b7b4355397c7f8e7a5b4fec"
E2 = "72e11af23e53542025c1229a9dcf057c24004f426fd7c987443e5f695b450959"

def inputs():
    E = Path('../../Experiments')
    old = (E/'run01/terms.tsv').read_bytes()
    path = E/'E02/run/terms.tsv'
    assert hashlib.sha256(old).hexdigest()==E1
    with path.open('rb') as f:
        assert f.read(len(old))==old
        f.seek(0)
        assert hashlib.file_digest(f,'sha256').hexdigest()==E2
    return path

def defect(x):
    y = (x*p)%d
    return max(0, d-3*y,3*y-2*d)  # units 1/(3d)

def band(x,delta):
    y = 3*((x*p)%d)
    if d-delta <= y <= d+2*delta:
        return 1
    if 2*d-2*delta <= y <= 2*d+delta:
        return -1
    return 0

def first_return(P,amt,U):
    # Return 0 if no hit up to U. A radius of exactly zero occurs often.
    if amt==0:
        q = d//math.gcd(P,d)
        return q if q<=U else 0
    y = 0
    for h in range(1,U+1):
        y = (y+P)%d
        if min(y,d-y) <= amt:
            return h
    return 0

def cap(X,t,delta):
    if 4*delta>=d:
        return -1,-1,X
    R = first_return(p,delta,2*X-1)
    old = first_return(3*p,4*delta,2*X-1)
    if not R:
        return 0,old,0
    assert 0<old<=R
    return R,old,min(X,2*min((X+R-1)//R,max(0,(2*X-1-2*(t+1))//R)))

def passes(v,den,free,X,t):
    # v <= free/den + sqrt(X/t)/16
    diff = den*v-free
    return diff <= 0 or (16*diff)**2*t<=X*den**2

def write_tsv(path,rows):
    with path.open('x',encoding='utf-8',newline='') as h:
        f=csv.DictWriter(h,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        f.writeheader()
        f.writerows(rows)

def run(dest):
    path = inputs()
    used = bytearray(1<<25)
    ceilings = [0]*25
    rows,summary = [],[]
    terms = 0
    with path.open('rb') as h:
        assert h.readline().strip()==b'x\ta\tb'
        prev = 0
        token = h.readline()
        for j in range(25):
            X=1<<j
            block=array('I')
            while token:
                x,a,b=map(int,token.split())
                if x>=2*X:
                    break
                assert X<=x and prev<x
                if terms<2:
                    assert (x,a,b)==(terms+1,0,0)
                else:
                    assert 0<a<b and a+b==x and used[a] and used[b] and 0<x-prev<=a<X
                terms+=1
                used[x]=1
                if x>1:
                    k=(x-1).bit_length()-1
                    ceilings[k]=max(ceilings[k],defect(x))
                if j>=12:
                    block.extend((x,a,x-prev))
                prev=x
                token=h.readline()
            if j<12:
                continue
            levels=list(range(6,j))
            deltas = {r:max(ceilings[r:]) for r in levels}
            caps = {r:cap(X,1<<r,deltas[r]) for r in levels}
            count_a=Counter()
            long={r:Counter() for r in levels}
            repeated={r:Counter() for r in levels}
            moderate=Counter()
            exact=Counter()
            checked=0
            for i in range(0,len(block),3):
                x,a,g=block[i],block[i+1],block[i+2]
                if a<=64:
                    continue
                q=(a-1).bit_length()-1
                count_a[q]+=1
                # Check the narrowest applicable bands. All lower thresholds
                # in this block have larger or equal bands.
                delta=deltas[q]
                if 4*delta<d:
                    side=band(x,delta)
                    assert side and band(a,delta)==band(x-a,delta)==-side
                    assert 0<caps[q][0]<=x-2*a
                    checked+=1
                for r in range(6,(g-1).bit_length()):
                    t=1<<r
                    long[r][a]+=1
                    if a<t*t:
                        moderate[r]+=1
                    for y in (a,x-a):
                        if defect(y)>0:
                            repeated[r][y]+=1
                    if r in (6,7):
                        exact[r]+=g-t
            totals=Counter()
            for r in levels:
                t=1<<r
                R,old,P=caps[r]
                A=sum(v for k,v in count_a.items() if k>=r)
                N=sum(long[r].values())
                assert moderate[r]<=N<=A<=P
                mult=max(long[r].values(),default=0)
                y=min((a for a in long[r] if long[r][a]==mult),default=0)
                rep=max(repeated[r].values(),default=0)
                o=min((a for a in repeated[r] if repeated[r][a]==rep),default=0)
                spacing=passes(N,16*t,P,X,t)
                row=dict(j=j,r=r,X=X,t=t,M=t+1,delta=deltas[r],R=R,old=old,P=P,
                         parent_gt_t=A,N=N,moderate=moderate[r],a_star=y,a_uses=mult,
                         outside_star=o,outside_uses=rep,spacing=int(spacing))
                for k in (6,7):
                    T=1<<k
                    direct=passes(N,16*t*t,X*T,X,t)
                    row['direct'+str(T)]=int(direct) if r>=k else '-'
                    if r>=k:
                        totals[k,'w']+=t*N
                        totals[k,'p']+=P
                        totals[k,'raw']+=t*P
                        totals[k,'fail_s']+=not spacing
                        totals[k,'fail_d']+=not direct
                rows.append(row)
            for k in (6,7):
                w=totals[k,'w']
                assert exact[k]<=w
                summary.append(dict(j=j,X=X,T=1<<k,terms=len(block)//3,checked_narrow=checked,
                    excess=exact[k],weight=w,weight_over_X=str(Fraction(w,X)),
                    cap_over_16X=str(Fraction(totals[k,'p'],16*X)),
                    raw_over_X=str(Fraction(totals[k,'raw'],X)),
                    fail_direct=totals[k,'fail_d'],fail_spacing=totals[k,'fail_s']))
        assert not token
    dest.mkdir()
    write_tsv(dest/'rows.tsv',rows)
    write_tsv(dest/'summary.tsv',summary)
    print('exploratory',sys.version.split()[0], 'terms',terms,'last',prev,'rows',len(rows))
    for k in (64,128):
        ss=[s for s in summary if s['T']==k]
        print(k,'direct failures',sum(s['fail_direct'] for s in ss),
              'spacing failures',sum(s['fail_spacing'] for s in ss),
              'max weighted',max((Fraction(s['weight_over_X']),s['j']) for s in ss))
    print(*summary[-2:],sep='\n')
if __name__=='__main__':
    dst=Path(sys.argv[1])
    assert dst.parent==Path('.') and not dst.exists()
    run(dst)
