"""GREEN-007, E02. Predeclared test. No fitting and no binary-float decisions."""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
import csv, json, sys

LO,STOP=2**24,2**25
NUM=25714474995
DEN=10**10
P,Q=15910000360709,38875178497725
S=10**90
UNIT=3*S*Q
TH=3*UNIT//100
FIELDS='xab'

def need(ok,msg):
    if not ok: raise ArithmeticError(msg)

def atan_bracket(n):
    # For 1/n, consecutive even and odd partial sums give lower and upper values.
    def term(j): return F((-1)**j,(2*j+1)*n**(2*j+1))
    low=sum(term(j) for j in range(80))
    return low,low+term(80)

def bracket_pi():
    a,b=atan_bracket(5)
    c,d=atan_bracket(239)
    low,high=16*a-4*d,16*b-4*c
    l=(low*S).__floor__()
    h=(high*S).__ceil__()
    need(3*S<l<h<4*S and h-l==1,'pi enclosure')
    return l,h
PL,PH=bracket_pi()
need(UNIT%100==0 and S%DEN==0,'scale')

def absolute(left,right):
    l,h=sorted((left,right))
    return (0 if l<=0<=h else min(abs(l),abs(h)),max(abs(l),abs(h)))

def distance(t,angle):
    # The target grid is tau * m / 3, m an integer not divisible by three.
    # Work in units of 1/UNIT radians. Enclose 3 times the unreduced phase in turns.
    if angle=='A':
        z=3*t*NUM*(S//DEN)
        floor_min=z//(2*PH)
        floor_max=z//(2*PL)
        def signed(m,pival): return Q*(z-2*pival*m)
    else:
        z=3*t*P
        floor_min=floor_max=z//Q
        def signed(m,pival): return 2*pival*(z-Q*m)
    # Include the previous and next allowed grid points even at a missing multiple of 3.
    cand=[]
    for m in range(floor_min-2,floor_max+4):
        if m%3:
            l,h=absolute(signed(m,PL),signed(m,PH))
            cand.append((l,h,m))
    cand.sort()
    l,h,m=cand[0]
    need(h<cand[1][0],('tied or unresolved target',t,angle))
    need(0<=l<=h<UNIT*3,('bad distance',t,angle))
    return l,h,m

def decide(l,h):
    if h<=TH: return True
    if l>TH: return False
    raise ArithmeticError(('undecided at threshold',l,h))

def f(raw):
    with localcontext() as ctx:
        ctx.prec=120
        return format(D(raw)/UNIT,'.24f')

def display(lo,hi):
    need(f(lo)==f(hi),'display uncertain')
    return f(lo)

def witness(r):
    return dict(i=r['i'],x=r['x'],a=r['a'],b=r['b'],role=r['role'],t=r['t'],
        deviation_rad=display(r['l'],r['h']),margin_to_cutoff_rad=display(*absolute(TH-r['h'],TH-r['l'])))

def largest(rows):
    # First of exact ties. Matching t gives identical distance within an angle.
    top=max(rows,key=lambda r:r['l'])
    need(all(r['h']<top['l'] or r['t']==top['t'] or r['l']==r['h']==top['l']==top['h']
             for r in rows), 'uncertain maximum')
    return top

def closest(rows):
    def margin(r): return absolute(TH-r['h'],TH-r['l'])
    win=min(rows,key=lambda r:margin(r)[0])
    need(all(margin(r)[0]>margin(win)[1] or r['t']==win['t'] or margin(r)==margin(win)
             for r in rows),'uncertain nearest margin')
    return win

def evaluate(triples,angle,detail,per):
    components=[]; maxima=[]; failures=[]
    for i,x,a,b in triples:
        rset=[]
        for role,t in zip(FIELDS,(x,a,b)):
            l,h,m=distance(t,angle)
            row=dict(i=i,x=x,a=a,b=b,role=role,t=t,l=l,h=h)
            rset.append(row)
            detail.writerow([angle,i,x,a,b,role,t,m,m%3,l,h,display(l,h),int(decide(l,h))])
        top=largest(rset)
        ok=decide(top['l'],top['h'])
        need(ok==all(decide(r['l'],r['h']) for r in rset),'pass disagreement')
        if not ok: failures.append(top)
        maxima.append(top)
        components+=rset
        per.writerow([angle,i,x,a,b,*(display(r['l'],r['h']) for r in rset),
                      top['role'],display(top['l'],top['h']),int(ok)])
    return dict(triples=len(triples),passes=len(triples)-len(failures),failures=len(failures),
        first_failure=witness(failures[0]) if failures else None,
        worst=witness(largest(maxima)) if maxima else None,
        nearest_component=witness(closest(components)) if components else None,
        nearest_triple=witness(closest(maxima)) if maxima else None,
        max_interval_width_units=max((r['h']-r['l'] for r in components),default=None))

def main(out):
    need((out/'extend.log').read_text().splitlines()[-1]=='EXTENSION AND CONVOLUTION PASS','run extension first')
    need(['16777215',f'{P}/{Q}'] in [s.split()[:2] for s in Path('whole.log').read_text().splitlines()],'B provenance')
    data=json.loads(Path('provenance.json').read_text())
    need(data['through']==LO-1 and F(data['midpoint_turns'])==F(P,Q),'B mismatch')
    triples=[]; old=0; new=0; last=0; first_new=None
    with (out/'terms.tsv').open() as source:
        need(next(source)=='x\ta\tb\n','input schema')
        for i,line in enumerate(source,1):
            x,a,b=map(int,line.split())
            need(last<x<STOP,('order',x))
            last=x
            if x<LO:
                old+=1
                continue
            new+=1
            if first_new is None: first_new=x
            need(0<a<b and a+b==x,'pair')
            if a*4>=x: triples.append((i,x,a,b))
    need(old==1241890,'original term count')
    result=dict(status='Exploratory / unverified',lower=LO,stop=STOP,
        old_count=old,new_count=new,total_count=old+new,first_new=first_new,last=last,
        qualifying=len(triples),pi_scaled_lower=PL,pi_scaled_upper=PH,pi_scale=S,
        distance_denominator=UNIT,threshold_numerator=TH,
        A_radians=f'{NUM}/{DEN}',B_turns=f'{P}/{Q}')
    with (out/'components.tsv').open('x') as raw,(out/'triples.tsv').open('x') as scores:
        detail=csv.writer(raw,delimiter='\t',lineterminator='\n')
        per=csv.writer(scores,delimiter='\t',lineterminator='\n')
        detail.writerow('angle i x a b role t m j lo_units hi_units deviation_rad pass'.split())
        per.writerow('angle i x a b d_x d_a d_b worst_role max_deviation_rad pass'.split())
        for angle in ('A','B'):
            result[angle]=evaluate(triples,angle,detail,per)
    with (out/'summary.json').open('x') as dst:
        json.dump(result,dst,indent=2); dst.write('\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main(Path(sys.argv[1]))
