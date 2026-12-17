"""Recheck the E02 file results using Decimal Gauss-Legendre pi and reduced phases.
The independent inputs are the two-pointer recount and the two frozen constants.
No imports from the primary scoring implementation.
"""
from decimal import Decimal as D, getcontext
from pathlib import Path
import math, json, csv, re, sys
getcontext().prec=130
out=Path(sys.argv[1])
def need(condition,*args):
    if not condition: raise ValueError(args)
def read(name):
    with (out/name).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))
def agm():
    u,v=D(1),D(1)/D(2).sqrt()
    t=D('0.25'); power=1
    for _ in range(10):
        w=(u+v)/2
        t-=power*(u-w)**2
        u,v=w,(u*v).sqrt()
        power*=2
    return (u+v)**2/(4*t)
pi=agm()
tau=pi*2
rotations={'A':D('2.5714474995'),'B':tau*D(15910000360709)/D(38875178497725)}
def fmt(z): return format(z,'.24f')
threshold=D('0.03')
def phase_angle(z):
    p=z%tau
    return min((abs(p-tau*j/3),j) for j in (1,2))
def double_dist(t,alpha):
    p=math.remainder(float(alpha)*t,math.tau)
    return abs(abs(p)-math.tau/3)
def witness(w):
    return dict(i=w[0],x=w[1],a=w[2],b=w[3],role=w[4],t=w[5],
        deviation_rad=fmt(w[6]),margin_to_cutoff_rad=fmt(abs(w[6]-threshold)))
def verify(angle):
    alpha=rotations[angle]
    allparts=[]; tops=[]; failures=[]
    maxdiff=D(0); mismatch=0
    data=[r for r in results if r['angle']==angle]
    detail=[r for r in components if r['angle']==angle]
    need(len(data)==len(inputs) and len(detail)==3*len(data),'row counts')
    for ix,(row,tst) in enumerate(zip(inputs,data)):
        values=tuple(map(int,[row[r] for r in ('i','x','a','b')]))
        i,x,a,b=values
        need(all(row[k]==tst[k] for k in row),'triple identity')
        need(16777216<=x<=33554431 and a+b==x and b<=3*a and 0<a<b,'selection')
        parts=[]
        for j,role in enumerate('xab'):
            t=values[j+1]
            d,target=phase_angle(alpha*t)
            comp=detail[3*ix+j]
            need(all(row[k]==comp[k] for k in row),'component identity')
            need(comp['role']==role and int(comp['t'])==t,'component role')
            need(int(comp['j'])==target and int(comp['m'])==3*int(alpha*t//tau)+target,'target grid index')
            need(D(comp['lo_units'])<=d*scale<=D(comp['hi_units']),'interval',angle,t)
            need(int(comp['pass'])==int(d<=threshold),'pass flag')
            need(comp['deviation_rad']==fmt(d)==tst['d_'+role],'deviation',d)
            fp=double_dist(t,alpha)
            mismatch+=int((fp<=0.03)!=(d<=threshold))
            maxdiff=max(maxdiff,abs(d-D.from_float(fp)))
            parts.append((*values,role,t,d))
        top=max(parts,key=lambda w:w[6])
        ok=top[6]<=threshold
        need(tst['worst_role']==top[4] and tst['max_deviation_rad']==fmt(top[6])
             and int(tst['pass'])==int(ok),'top')
        if not ok: failures.append(top)
        tops.append(top)
        allparts.extend(parts)
    compmin=min(allparts,key=lambda w:abs(w[6]-threshold),default=None)
    topmin=min(tops,key=lambda w:abs(w[6]-threshold),default=None)
    worst=max(tops,key=lambda w:w[6],default=None)
    first=failures[0] if failures else None
    target=summary[angle]
    need((len(tops),len(tops)-len(failures),len(failures))==
         (target['triples'],target['passes'],target['failures']),'counts')
    for key,item in [('nearest_component',compmin),('nearest_triple',topmin),('first_failure',first),('worst',worst)]:
        need((witness(item) if item else None)==target[key],'summary',angle,key,item)
    print(angle,'components',len(allparts),'triples',len(tops),'pass',len(tops)-len(failures),'fail',len(failures))
    print(angle,'decimal radians',str(alpha)[:56])
    if not tops:
        print('No qualifying triples, no numerical comparisons.')
    else:
        print(angle,'worst',witness(worst),'first fail',witness(first) if first else None)
        print(angle,'closest to cutoff',witness(compmin))
        print(angle,'binary64 diagnostic only, changed decisions',mismatch,'max absolute deviation error',format(maxdiff,'.7E'))
    return mismatch

summary=json.loads((out/'summary.json').read_text())
scale=D(summary['distance_denominator'])
need(D(summary['pi_scaled_lower'])<=pi*D(summary['pi_scale'])<=D(summary['pi_scaled_upper']),'pi')
need(threshold*scale==D(summary['threshold_numerator']),'threshold')
inputs=read('selection.tsv')
results=read('triples.tsv')
components=read('components.tsv')
need(len(inputs)==summary['qualifying'] and len(results)==2*len(inputs) and len(components)==6*len(inputs),'population')
log=(out/'recount.log').read_text()
m=re.search(r'old (\d+) new (\d+) total (\d+) qualifying (\d+) exact quarter ties (\d+) last (\d+)',log)
need(m and tuple(map(int,m.groups()))==(summary['old_count'],summary['new_count'],summary['total_count'],
        len(inputs),sum(3*int(r['a'])==int(r['b']) for r in inputs),summary['last']),'recount totals')
print('Comparison using 130-digit Decimal, AGM pi and reduced phase modulo one turn.')
for angle in rotations: verify(angle)
print('AUDIT PASS: selection, counts, all high-precision distances within enclosures, nearest margins, first failures and maxima')
