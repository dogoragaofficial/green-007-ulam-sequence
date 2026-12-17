"""Small model stress tests in Weighted01, 2026-12-17, exploratory only.
Pure integer operations. No input data from the actual Ulam sequence.
"""
from math import isqrt
from collections import Counter
import sys
if not __debug__:
    raise RuntimeError('Assertions required')
# theta=(p+sqrt(2))/d. Compare n*theta to rationals without floating point.
p=409258580315
d=10**12
def floor_turns(n):
    return (p*n+isqrt(2*n*n))//d
def lt(n,num,den):
    return floor_turns(den*n)-den*floor_turns(n)<num
def window(n):
    return floor_turns(3*n)-3*floor_turns(n)==1
def check_gap_samples():
    # Build three widely separated examples of a, b and z. Verify locally.
    prev=0
    for k in range(1,4):
        den=100*(k+1)
        low=max(2**17,2*prev+16)
        # a in (1/3-1/den,1/3-1/(2den)), b in (1/3,1/3+1/(4den)).
        for a in range(low,low+10**5):
            if lt(a,2*den-3,6*den) and not lt(a,den-3,3*den):
                break
        else:
            raise RuntimeError('No a in trial window')
        b=next(y for y in range(2*a,3*a+1)
               if not lt(y,1,3) and lt(y,4*den+3,12*den))
        z=a+b
        h=a//1024
        X=1<<(z.bit_length()-1)
        # Members in the immediate neighbourhood come from W. The open
        # interval (z-h,z) is deleted. Locate the true preceding term.
        y=next(v for v in range(z-h,z-h-5,-1) if window(v))
        assert not window(a) and window(b) and window(z)
        assert prev<a<b<y<z and a!=b and y>=z-h-4
        assert all(not window(v) for v in range(y+1,z-h+1))
        g=z-y
        assert a<=2048*g and 256*g<X and g<=a
        assert z>=2*prev
        print('hole k,a,b,z,predecessor,g,X',k,a,b,z,y,g,X)
        prev=z

def middle():
    last=2**16
    A=set(range(1,last+1))
    for k in range(3,8):
        H=1<<k
        X=H*H
        for z in range(X+2*H,2*X,4*H):
            A.difference_update(range(z-H+1,z))
    counts=Counter()
    u=0
    for i,x in enumerate(sorted(A),1):
        gap=x-u
        if x>2:
            assert 0<gap<u and gap in A
        # Lower-density test including all omissions before each x.
        assert 2*(i-1)>=x-1
        j=x.bit_length()-1
        if j%2==0 and 6<=j<=14 and gap>2**(j//2-1):
            counts[j]+=1
        u=x
    for j in range(6,15,2):
        X=2**j
        t=2**(j//2-1)
        assert 8*t*counts[j]==X
        print('middle j,t,count,X',j,t,counts[j],X)

def bands():
    hits=0
    for D in range(1,121):
        for h in range(D//4+1,D//3+1):
            for x in range(h,D-h+1):
                for y in range(h,D-h+1):
                    z=(x+y)%D
                    if h<=z<=D-h:
                        lo,hi=D-2*h,2*h
                        assert (x<=lo and y<=lo and z>=hi) or (x>=hi and y>=hi and z<=lo)
                        assert abs(x-y)<=D-3*h
                        hits+=1
    assert (2+5)%3==1 and (1+7)%3==2 and (8-7)%3!=0
    print('admissible rational band triples through denominator 120',hits)
if __name__=='__main__':
    print('exploratory auxiliary examples',sys.version.split()[0])
    bands()
    check_gap_samples()
    middle()
