"""Exploratory only. CPython 3.13 stdlib. No external data or random seed."""
import csv, json, sys, platform
from fractions import Fraction as Q
from math import ceil, floor, tau
from pathlib import Path
out = Path(__file__).resolve().parent
TRAIN = 100000
TEST = 200000
def pairs(limit):
    # At t, old[t] holds 0, the sole smaller parent, or -1 for a collision.
    old = [0]*(limit+1)
    terms = []
    triples = []
    for t in range(1,limit+1):
        if t > 2:
            a = old[t]
            if a <= 0: continue
            assert 0 < a < t-a
            triples.append((a,t-a,t))
        for s in terms:
            if s+t > limit: break
            old[s+t] = -1 if old[s+t] else s
        terms.append(t)
    return terms,triples
def greedy(limit):
    # Rebuild the table after each accepted term, retain only strictly greater sums.
    u = [1,2]
    while True:
        d = {}
        for j,y in enumerate(u):
            for x in u[:j]:
                if x+y > u[-1]: d[x+y]=d.get(x+y,0)+1
        z=min(k for k in d if d[k]==1)
        if z>limit: return u
        u.append(z)
def cut(intervals,t,l,h):
    result=[]
    for a,b in intervals:
        for i in range(ceil(t*a-h),floor(t*b-l)+1):
            s=max(a,(i+l)/t)
            e=min(b,(i+h)/t)
            if s <= e: result.append((s,e))
    return result
def scan(vertices,l):
    domain=[(Q(0),Q(1,2))]
    record=[]
    for i,t in enumerate(vertices,1):
        domain=cut(domain,t,l,1-l)
        if i<=12 or len(domain)!=record[-1][2] or i==len(vertices):
            record.append([i,t,len(domain)])
        if not domain: break
    return domain,record
def describe(d):
    return {'intervals':len(d),'endpoints':[[str(a),str(b)] for a,b in d[:10]],
            'midpoint_radians':[tau*float((a+b)/2) for a,b in d[:10]]}
def main():
    u,ts=pairs(TEST)
    assert greedy(1000)==[t for t in u if t<=1000]
    assert u[:13]==[1,2,3,4,6,8,11,13,16,18,26,28,36]
    with (out/'triples.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('small','large','child'))
        w.writerows(ts)
    results=[]
    for K in (100,1000,5000):
        train=[p for p in ts if p[0]>K and p[2]<=TRAIN]
        val=[p for p in ts if p[0]>K and p[2]>TRAIN]
        vertices=sorted({t for p in train for t in p})
        later=sorted({t for p in val for t in p})
        control=[t for t in u if K<t<=TRAIN][:len(vertices)]
        for l in (Q(3,10),Q(33,100)):
            d,rec=scan(vertices,l)
            ctrl,crec=scan(control,l)
            held=d
            for t in later:
                held=cut(held,t,l,1-l)
                if not held: break
            fresh=[t for t in u if t>TRAIN]
            hits=[]
            for a,b in d[:10]:
                mid=(a+b)/2
                hits.append(dict(holdout_all=sum(l<=t*mid%1<=1-l for t in fresh),
                                 holdout_child_triples=sum(all(l<=t*mid%1<=1-l for t in p) for p in val)))
            results.append(dict(K=K,low=str(l),triples=len(train),vertices=len(vertices),
                train=describe(d),history=rec,control=describe(ctrl),control_history=crec,
                later_triples=len(val),later_terms=len(fresh),midpoint_hits=hits,
                combined=describe(held)))
    obj=dict(platform=platform.platform(),version=sys.version,cutoffs=[TRAIN,TEST],
             prefix_check=1000,counts=[sum(t<=TRAIN for t in u),len(u)],results=results)
    (out/'probe.json').write_text(json.dumps(obj,indent=2)+'\n')
    for r in results:
        print(r['K'],r['low'],r['triples'],r['vertices'],r['train'],r['control']['intervals'],r['later_triples'],r['later_terms'],r['midpoint_hits'],r['combined'])
if __name__=='__main__': main()
