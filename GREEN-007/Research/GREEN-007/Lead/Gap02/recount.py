"""Independent counts for Test A. Run from this folder, with optional extended TSV."""
from collections import Counter
import csv, hashlib, sys, json, pathlib
from math import isqrt
P=pathlib.Path
old=P('../../Experiments/E02/run/terms.tsv')
pilot=P('../../Challenges/Weighted01/pilot/rows.tsv')
fresh=len(sys.argv)>1
path=P(sys.argv[1]) if fresh else old
end=26 if fresh else 25
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
assert __debug__ and sha(old)=='72e11af23e53542025c1229a9dcf057c24004f426fd7c987443e5f695b450959'
with path.open('rb') as f: assert f.read(old.stat().st_size)==old.read_bytes()
with pilot.open() as f:
    rows={(int(v['j']),int(v['r'])):v for v in csv.DictReader(f,delimiter='\t')}
assert len(rows)==156
hist={j:Counter() for j in range(12,end)}
parents={j:Counter() for j in hist}
maximum={}
terms=0
last=0
with path.open('rb') as f:
    assert next(f)==b'x\ta\tb\n'
    for s in f:
        x,a,b=map(int,s.split())
        terms+=1
        g=x-last
        assert last<x<2**end
        if terms<=2: assert (x,a,b)==(terms,0,0)
        else: assert 0<g<=a<b<=last and a+b==x
        j=x.bit_length()-1
        if j>=12:
            hist[j][g]+=1
            if g>128: parents[j][a]+=1
            if j not in maximum or g>maximum[j][0]: maximum[j]=[g,x,last,a,b]
        last=x
summary={'scope':'Finite experiment only. No Lean certificate.','source':sha(path),'terms':terms,'last':last,'pilot':sha(pilot),'blocks':[]}
for j,h in hist.items():
    X=2**j
    block={'j':j,'terms':h.total(),'max_gap_first_endpoint_previous_a_b':maximum[j],'a339_at_g_gt_128':parents[j][339],'common_a_at_g_gt_128':parents[j].most_common(4)}
    for k in (6,7):
        T=2**k
        details=[]
        excess=sum((g-T)*c for g,c in h.items() if g>T)
        weight=0
        for r in range(k,j):
            t=2**r
            N=sum(c for g,c in h.items() if g>t)
            # Original formula N <= XT/(16t^2)+sqrt(X/t)/16, multiplied by 16 t^2.
            bound=(X*T+isqrt(X*t**3))//(16*t*t)
            assert bound==(2**(j-r+k)+isqrt(X*t))//(16*t)
            ok=N<=bound
            if j<=24:
                p=rows[j,r]
                assert (N,int(ok))==(int(p['N']),int(p['direct'+str(T)]))
            weight+=t*N
            details.append({'t':t,'N':N,'allowed':bound,'pass':ok})
        assert excess<=weight
        block[T]={'excess':excess,'weighted':weight,'fraction_excess':excess/X,'tests':details}
    summary['blocks'].append(block)
for key,group in [('original',summary['blocks'][:13]),('fresh',summary['blocks'][13:])]:
    if not group: continue
    summary[key]={}
    for T in (64,128):
        tests=[(b['j'],d) for b in group for d in b[T]['tests']]
        summary[key][T]={'tests':len(tests),'failures':[(j,d) for j,d in tests if not d['pass']]}
print(json.dumps(summary,indent=2))
