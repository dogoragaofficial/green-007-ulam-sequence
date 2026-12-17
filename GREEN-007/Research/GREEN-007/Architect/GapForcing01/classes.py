"""Recount the common-summand split for the given table, without using scan.tsv."""
from collections import Counter
import json
from pathlib import Path
C=Counter()
Q=json.loads(Path('audit.json').read_text())
U=bytearray(2**26)
with open('../../Lead/Gap02/Extend/run01/terms.tsv','rb') as f:
    next(f)
    p=0; prev=set()
    for line in f:
        z,a,b=map(int,line.split())
        U[z]=1
        spec={a,b}
        if z%2==0 and U[z//2]:spec.add(z//2)
        if z>=4096 and z-p>128:
            k=len(spec & prev)
            assert k<=2
            C['all',k]+=1
            if a==339:C['a339',k]+=1
            C[str(z.bit_length()-1),k]+=1
        prev=spec;p=z
out={}
for group in ['all','a339',*map(str,range(12,26))]:
    h=[C[group,i] for i in range(3)]
    d=Q['counts'].get(group,{})
    assert sum(h)==d.get('events',0)
    assert h[1]+h[2]==d.get('common_special_gaps',0)
    out[group]={'H0_H1_H2':h,'lower':sum(i*j for i,j in zip(h,(28,13,2)))}
print(json.dumps(out))
Path('classes.json').write_text(json.dumps(out,indent=2)+'\n')
