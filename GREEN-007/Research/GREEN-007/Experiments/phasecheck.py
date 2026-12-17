"""Post hoc diagnostics. Use fixed-point angular reduction to recheck phase signs.
No libraries beyond the Python standard library. No frequency search.
"""
from pathlib import Path
from decimal import Decimal as D, localcontext
import sys, csv, math
from collections import defaultdict

out=Path(sys.argv[1])
L=2**23
S=10**36
def arctan_inv(n):
    v=D(1)/n
    return sum((-1)**j*v**(2*j+1)/(2*j+1) for j in range(60))
with localcontext() as ctx:
    ctx.prec=62
    pi=round((16*arctan_inv(5)-4*arctan_inv(239))*S)
if not (3.14159265358979 < pi/S < 3.1415926535898): raise ArithmeticError()
print('pi scaled and rounded, scale',S,'pi',pi)
A=25714474995*(S//10**10)
eps=5*(S//10**11)
T=2*pi
# d3 is three times the absolute distance to the nearer of 2pi/3, 4pi/3.
def d3(z): return abs(3*abs(z-pi)-pi)
band=9*S//100
def fmt(z): return format(z,'.12f')
def stats(): return [0,0,0,0,0,0,None,0,0,0,0]
def add(key,x,d,da,db):
    v=groups[key]
    v[0]+=1; v[1]+=d
    if d>v[2]: v[2]=d; v[3]=x
    if v[6] is None or d<v[6]: v[6]=d
    v[4]+=int(d<=band)
    if da is not None:
        m=max(d,da,db)
        v[5]+=int(m<=band)
        v[7]+=m
        if m>v[8]: v[8]=m; v[9]=x
        v[10]+=1
groups=defaultdict(stats)
signs={t:[] for t in (-1,0,1)}
closest=(T,0)
err=0
with (out/'terms.tsv').open() as f:
    next(f); prev=0
    for line in f:
        x,a,b=map(int,line.split())
        gap=x-prev
        phase=(x*A)%T
        delta=abs(phase/S-(2.5714474995*x)%math.tau)
        err=max(err,min(delta,math.tau-delta))
        closest=min(closest,(abs(2*abs(phase-pi)-pi),x))
        for t in (-1,0,1):
            p=(phase+t*eps*x)%T
            if 2*abs(p-pi)>=pi: signs[t].append(x)
            if x<L: continue
            d=d3(p)
            if t==0:
                add(('late_all',t),x,d,None,None)
                if gap>=256:
                    add(('late_gap_right',t),x,d,None,None)
                    add(('late_gap_left',t),prev,d3(prev*A%T),None,None)
                if a>1024: add(('late_a_gt1024',t),x,d,None,None)
            if 4*a>=x or (t==0 and a>=1024):
                da=d3((a*(A+t*eps))%T)
                db=d3((b*(A+t*eps))%T)
                if 4*a>=x: add(('late_quarter',t),x,d,da,db)
                if t==0:
                    j=2*((a.bit_length()-1)//2)
                    add((f'late_a_[2^{j},2^{j+2})',t),x,d,da,db)
        prev=x
print('nonnegative cos with angle offsets -5e-11, 0, +5e-11',signs)
print('closest distance to either sign boundary in radians and x',closest[0]/(2*S),closest[1])
print('max circular discrepancy with binary float reduction',err)
with (out/'cos-nonnegative.tsv').open() as f:
    if signs[0]!=[int(r['x']) for r in csv.DictReader(f,delimiter='\t')]:
        raise ArithmeticError('cos signs')
with (out/'bands.tsv').open('x') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('group offset_in_5e-11 n mean_d min_d max_d max_at_x in_band triplets triplets_in_band mean_max_triplet_d max_triplet_d max_triplet_at_x'.split())
    for (name,t),v in sorted(groups.items()):
        tr=[v[10],v[5],fmt(v[7]/(3*S*v[10])),fmt(v[8]/(3*S)),v[9]] if v[10] else ['']*5
        w.writerow([name,t,v[0],fmt(v[1]/(3*S*v[0])),fmt(v[6]/(3*S)),fmt(v[2]/(3*S)),v[3],v[4],*tr])
