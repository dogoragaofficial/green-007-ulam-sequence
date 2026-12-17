"""Post-selection diagnostic. Check the actual finite premise needed in P2."""
import sys,json
from pathlib import Path
from extend import readtsv
from probe import Q, out
from hashlib import sha256
path=Path(sys.argv[1])
ext=json.loads((out/'extension.json').read_text())
assert sha256(path.read_bytes()).hexdigest()==ext['input_sha256']
starts=[(100000, Q(ext['midpoint']))]
for item in ext['evolution'][-1:]:
    assert item['fit']['intervals']==1
    starts.append((item['through'],sum(map(Q,item['fit']['endpoints'][0]))/2))
for limit,mid in starts:
    p,d=mid.numerator,mid.denominator
    miss=cnt=interior=viol=0
    first=None
    for a,b,c in readtsv(path):
        if c<=5000: continue
        if c>limit: break
        cnt+=1
        z=10*((c*p)%d)
        if z<3*d or z>7*d:
            miss+=1
            if first is None: first=c
        if 4*d<z<6*d:
            interior+=1
            if a>5000: viol+=1
    print(limit,mid,'terms after 5000',cnt,'phase misses',miss,'first',first,
          'interior terms',interior,'interior with both parents above 5000',viol)
