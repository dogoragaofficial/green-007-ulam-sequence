"""Read back the distributed files. Audit the extrema and counts from disk."""
import sys, csv, gzip, hashlib, math
from pathlib import Path
from itertools import zip_longest
from collections import Counter
out=Path(sys.argv[1])
def require(ok,where):
    if not ok: raise ValueError(where)
def read(name):
    with (out/(name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))
blocks={(r['axis'],int(r['j']),int(r['k'])):r for r in read('blocks')}
totals={key:[0,0,0,0,0,0] for key in blocks}
jumps=iter(read('jumps')); gaps=iter(read('large-gaps'))
impact=read('impact')
freq=Counter()
impactByA={int(r['a']):r for r in impact}
last=2; rec=0; longs=0; late_long=0; late_long_big=0
with (out/'terms.tsv').open() as inp, gzip.open(out/'paths.tsv.gz','rt') as z:
    next(inp); next(z)
    require(next(inp).strip()=='1\t0\t0' and next(inp).strip()=='2\t0\t0','seed data')
    for ix,(edge,path) in enumerate(zip_longest(inp,z),3):
        x,a,b=map(int,edge.split())
        i,y,h,d,*nums=map(int,path.split())
        require(x==y==d+2 and x>last and ix==i and len(nums)==4 and h>=1,'row alignment')
        if a>1024 or 4*a>=x or a>rec:
            r=next(jumps)
            require((x,a,b,nums[3])==tuple(int(r[s]) for s in ('x','a','b','D1024')),'jumps row')
        rec=max(a,rec)
        gap=x-last
        if gap>=256:
            r=next(gaps)
            require((last,x,gap)==tuple(int(r[s]) for s in ('left','right','gap')),'gap row')
            longs+=1; late_long+=int(x>=2**23); late_long_big+=int(x>=2**23 and a>1024)
        last=x
        freq[a]+=1
        for axis,j in (('value',x.bit_length()-1),('index',i.bit_length()-1),('all',0)):
            for k,v in zip((16,64,256,1024),nums):
                key=axis,j,k
                t=totals[key]
                if not t[0] or v*(t[1]-2)>d*t[2]: t[1]=x; t[2]=v
                t[0]+=1; t[3]+=v; t[4]+=d; t[5]+=int(a>k)
require(next(jumps,None)==next(gaps,None)==None,'extra events')
require(freq=={a:int(r['edges']) for a,r in impactByA.items()},'edge count')
for key,t in totals.items():
    require(t==[int(blocks[key][s]) for s in ('count','max_x','max_D','total_D','total_distance','direct_gt_k')],key)
print('PASS read back',ix-2,'nonseed rows and',len(blocks),'block summaries including exact maxima, pooled sums and direct counts')
print('PASS jump list, edge counts and long gaps',longs,'late',late_long,'of which right endpoint a>1024',late_long_big)
if (out.parent/'pilot'/'terms.tsv').exists():
    p=(out.parent/'pilot'/'terms.tsv').read_bytes()
    with (out/'terms.tsv').open('rb') as f:
        require(p==f.read(len(p)),'pilot')
        require(int(f.readline().split()[0])>=2**20,'pilot end')
    print('PASS pilot equal as bytes through 1048575')
late=blocks['value',23,1024]
print('late fraction first step >1024',int(late['direct_gt_k'])/int(late['count']))
print('fraction of late path distance for the five leading a values',
      sum(int(r['late_distance']) for r in impact[:5])/int(late['total_distance']))
print('term-file SHA256',hashlib.sha256((out/'terms.tsv').read_bytes()).hexdigest())
