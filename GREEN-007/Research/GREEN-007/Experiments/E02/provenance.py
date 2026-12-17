"""Verify the frozen angle against the archived lead input without running a fit."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import json
import sys
def need(test):
    if not test: raise ValueError('input or frozen rotation mismatch')
base=Path(sys.argv[1])
files=['whole.log','whole.py','extension.json','extend.py','probe.py','Protocol.md']
source={f:sha256((base/f).read_bytes()).hexdigest() for f in files}
need(source['whole.log']==sha256(Path('whole.log').read_bytes()).hexdigest())
fit=json.loads((base/'extension.json').read_text())
item=fit['evolution'][-1]
h=fit['input_sha256']
need(h+'  run01/terms.tsv' in Path('E01-SHA256SUMS').read_text().splitlines())
need(item['through']==2**24-1 and item['fit']['intervals']==1)
lo,hi=map(Fraction,item['fit']['endpoints'][0])
mid=(lo+hi)/2
need(mid==Fraction(15910000360709,38875178497725))
need(['16777215',str(mid)] in [row.split()[:2] for row in Path('whole.log').read_text().splitlines()])
print(json.dumps(dict(source_hashes=source,discovery_sha256=h,through=item['through'],
    endpoints_turns=[str(lo),str(hi)],midpoint_turns=str(mid),check='Stored midpoint matches. No refit.'),indent=2))
