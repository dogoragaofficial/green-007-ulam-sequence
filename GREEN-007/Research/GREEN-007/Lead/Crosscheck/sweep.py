"""Independent Ulam working test 01. Exploratory, no Lean check."""
import sys, platform, csv, json
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from datetime import datetime
N, M = 100000, 200000

def data():
    accepted = [1, 2]
    copies = (1 << 1) | (1 << 2)
    backward = (1 << (M-1)) | (1 << (M-2))
    ts = []
    for z in range(3, M+1):
        possible = copies & (backward >> (M-z)) & ((1 << ((z+1)//2))-1)
        if possible.bit_count() == 1:
            x = possible.bit_length()-1
            assert 0 < x < z-x
            ts.append((x,z-x,z))
            accepted.append(z)
            copies |= 1 << z
            backward |= 1 << (M-z)
    # First 1000 by literal min of uniquely represented numbers exceeding max.
    ref = [1, 2]
    while True:
        import collections
        count = collections.Counter(x+y for x in ref for y in ref if x<y)
        new = min(v for v,ways in count.items() if v>ref[-1] and ways==1)
        if new > 1000: break
        ref.append(new)
    assert ref == [v for v in accepted if v<=1000]
    return accepted,ts

def sweep(vertices, L, D):
    # y = D*theta, current y = n/d. For all t require
    # jD+L <= ty <= jD+(D-L) with nonnegative integral j.
    n, d = 0,1
    R = D-L
    components = []
    moves = 0
    while 2*n <= D*d:
        moves += 1
        end_num, end_den = D,2
        blocker = None
        for t in vertices:
            j,r = divmod(n*t,D*d)
            if r < L*d or r > R*d:
                n,d = (j+(r>R*d))*D + L,t
                break
            boundary = j*D + R
            if boundary*end_den < end_num*t:
                end_num,end_den = boundary,t
                blocker = t
        else:
            left, right = F(n,d*D),F(end_num,end_den*D)
            assert left <= right
            assert not components or left > components[-1][1]
            # Check every point of the component stays inside each constraint interval.
            for t in vertices:
                j = int(t*left)
                assert j + F(L,D) <= t*left <= t*right <= j + F(R,D)
            components.append((left,right))
            if blocker is None: break
            n,d = end_num+(2*L),blocker
    return components,moves

def verts(ts):
    return sorted(set().union(*ts))
def okay(t,f,L,D):
    r = ((t*f.numerator)%f.denominator)*D
    return L*f.denominator <= r <= (D-L)*f.denominator

def main():
    assert sweep([],3,10)[0]==[(F(0),F(1,2))]
    assert sweep([1,2],1,3)[0]==[(F(1,3),F(1,3))]
    assert sweep([1,2],2,5)[0]==[]
    assert sweep([3],3,10)[0]==[(F(1,10),F(7,30)),(F(13,30),F(1,2))]
    us,ts = data()
    with Path('independent.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(('x','y','z'))
        writer.writerows(ts)
    held=[v for v in us if v>N]
    summary = dict(date=datetime.now().astimezone().isoformat(),platform=platform.platform(),
                   python=sys.version,cutoffs=[N,M],train_size=len(us)-len(held),
                   held_size=len(held),tests=[])
    for K in (100,1000,5000):
        training=[t for t in ts if t[0]>K and t[2]<=N]
        validation=[t for t in ts if t[0]>K and t[2]>N]
        vs=verts(training)
        alternative=[t for t in us if K<t<=N][:len(vs)]
        assert len(alternative)==len(vs)
        for L,D in ((3,10),(33,100)):
            windows,steps=sweep(vs,L,D)
            ctrl,cs=sweep(alternative,L,D)
            combined,bs=sweep(verts(training+validation),L,D)
            details=dict(K=K,low=F(L,D),train=len(training),terms=len(vs),intervals=windows,
                       control=ctrl,validation=len(validation),combined=combined,
                       sweep_iterations=[steps,cs,bs],midpoints=[])
            for left,right in windows:
                mid=(left+right)/2
                failures=[t for t in held if not okay(t,mid,L,D)]
                bad_triples=[t for t in validation if not all(okay(v,mid,L,D) for v in t)]
                phases=[(t*mid % 1,t) for t in held]
                bounds=[(t,'lower' if t*left%1==F(L,D) else 'upper') for t in vs
                        if t*left%1==F(L,D) or t*right%1==1-F(L,D)]
                details['midpoints'].append(dict(mid=mid,failed_terms=failures,failed_triples=bad_triples,
                                                 extremes=[min(phases),max(phases)],binding=bounds))
            summary['tests'].append(details)
    print(json.dumps(summary,default=str,indent=2))
if __name__=='__main__': main()
