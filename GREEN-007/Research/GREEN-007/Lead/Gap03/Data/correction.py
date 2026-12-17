"""Produce a machine-readable correction without editing the architect's files."""
from pathlib import Path
from collections import Counter
import json, hashlib, sys
assert __debug__
table=Path('../../Gap02/Extend/run01/terms.tsv')
root=Path('../../../Architect/GapForcing01')
scan=root/'scan.tsv'
audit=root/'audit.json'
files=[table,scan,audit]
sha=lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
digests={f.name:sha(f) for f in files}
assert digests=={'terms.tsv':'f22cf2f57902b7cc1894dd04e4d7e88fd33ba54a0ea927ddf2b0d8676da7ecb2',
                'scan.tsv':'0e077f18c8dcf779552eb7e443d014fb2d048c518c431d62da029886cc7eb0fa',
                'audit.json':'95cc2677cbbc326e34895f1b97ba69554efdff62edd3f61ac4fbbfb5538f78d7'}
U=bytearray(1<<26)
with table.open('rb') as f:
    next(f)
    for row in f: U[int(row.split(b'\t',1)[0])]=1
legacy,correct=Counter(),Counter()
errors=[]
with scan.open('rb') as f:
    next(f)
    for i,line in enumerate(f,1):
        z,p,a,b,v,r,c,c2=map(int,line.split())
        d=p+v-c
        h=z-c-d
        if U[z-c]!=U[z-d]: errors.append([i,p,z,v,c,d,h])
        for u,w in [(c,d),(d,c)]:
            if not U[z-u]:
                assert w+h==z-u
                legacy[u,h]+=1
                correct[w,h]+=1
def detail(c):
    return {'keys':len(c),'most_common':[[list(k),v] for k,v in c.most_common(5)]}
orig=json.loads(audit.read_bytes())['first_witness']['source_shift']
assert detail(legacy)==orig
changed=[(a,h,legacy[a,h],correct[a,h]) for a,h in sorted(legacy.keys()|correct.keys()) if legacy[a,h]!=correct[a,h]]
assert len(correct)==230872 and len(changed)==2208 and correct[3,143]==1322 and i==227730
out={'status':'Finite diagnostic only. This record supersedes first_witness.source_shift in the indicated audit.json. No Lean certificate.',
     'inputs':digests,'code':sha(Path(__file__)),
     'rows':i,'rows_crediting_the_wrong_source':len(errors),'first_such_row_i_p_z_v_c_d_h':errors[0],
     'legacy':orig,'corrected':detail(correct),'keys_with_count_differences':len(changed),
     'displaced_mass_after_cancellations':sum((correct-legacy).values()),
     'labels':['source','shift','original','corrected']}
print(json.dumps(out,indent=2))
out['changed']=changed
with Path(sys.argv[1]).open('x',encoding='utf-8',newline='\n') as f:print(json.dumps(out,sort_keys=True),file=f)
