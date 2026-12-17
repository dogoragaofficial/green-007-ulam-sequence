"""Post-selection tests, stdlib CPython, deterministic."""
from probe import Q, scan, cut, describe, out, TRAIN, TEST, csv, json
from hashlib import sha256
from pathlib import Path
import sys
from bisect import bisect_left
def nearest(vertices,pool):
    match=[]
    for t in vertices:
        i=bisect_left(pool,t)
        ix=min(range(max(0,i-1),min(len(pool),i+1)),key=lambda j:(abs(pool[j]-t),pool[j]))
        match.append(pool.pop(ix))
    return sorted(match)
def readtsv(path):
    with path.open() as f:
        assert next(f).strip()=='x\ta\tb'
        for line in f:
            c,a,b=map(int,line.split())
            yield a,b,c
def run(path):
    lo=Q(3,10)
    with (out/'triples.csv').open() as f:
        next(f)
        ts=[tuple(map(int,row)) for row in csv.reader(f)]
    u={1,2}|{c for a,b,c in ts if c<=TRAIN}
    vs=sorted({x for p in ts if p[0]>5000 and p[2]<=TRAIN for x in p})
    base,_=scan(vs,lo)
    assert len(base)==1
    mid=sum(base[0])/2
    P,D=mid.numerator,mid.denominator
    def passes(t):
        return 3*D<=10*((P*t)%D)<=7*D
    data=dict(input_sha256=sha256(path.read_bytes()).hexdigest(),midpoint=str(mid),samples={},evolution=[])
    for key,v in [('selected',vs),('matched',nearest(vs,sorted(u-set(vs)-set(range(5001))))),
                  ('nonmember',nearest(vs,sorted(set(range(5001,TRAIN+1))-u)))]:
        d,h=scan(v,lo)
        data['samples'][key]=dict(values=v,domain=describe(d),history=h)
    lower=TRAIN
    later=0
    bad=0
    later_t=0
    bad_t=0
    matched=0
    newdomain=base
    limits=iter([TEST,500000,1000000,2000000,4000000,8000000,16777215])
    high=next(limits)
    def save():
        data['evolution'].append(dict(through=high,extra_terms=later,missed=bad,
            extra_triples=later_t,missed_triples=bad_t,fit=describe(newdomain)))
    for a,b,c in readtsv(path):
        if 2<c<=TEST:
            assert ts[matched]==(a,b,c)
            matched+=1
        if c<=lower: continue
        if c>16777215: break
        if c>high:
            save()
            high=next(limits)
        later+=1
        if not passes(c):
            bad+=1
            data.setdefault('first_term_miss',c)
        if a>5000:
            later_t+=1
            if not all(map(passes,(a,b,c))):
                bad_t+=1
                data.setdefault('first_triple_miss',[a,b,c])
            if newdomain:
                for t in (a,b,c):
                    newdomain=cut(newdomain,t,lo,1-lo)
                    if not newdomain:
                        data.setdefault('first_empty',[a,b,c,t])
                        break
    assert matched==len(ts) and high==16777215 and c<=high and c>8000000
    save()
    data['matching_rows']=matched
    (out/'extension.json').write_text(json.dumps(data,indent=2)+'\n')
    for k,item in data['samples'].items():print(k,item['domain'])
    for row in data['evolution']: print(row)
    for k,v in data.items():
        if k not in ('evolution','samples'): print(k,v)
if __name__=='__main__': run(Path(sys.argv[1]))

