"""Read back the four cap-setting rows. Reconstruct the short set of predecessors."""
from pathlib import Path
import csv,sys
D=Path(sys.argv[1])
def check(test):
    if not test: raise ValueError('extreme-row check')
def rows(name):
    with (D/(name+'.tsv')).open() as f:
        yield from csv.DictReader(f,delimiter='\t')
hard=list(rows('exceptions')); check(len(hard)==4)
need={int(r['p'])-k for r in hard for k in range(178)}
known=set()
with open(sys.argv[2],'rb') as f:
    next(f)
    for line in f:
        u=int(line.partition(b'\t')[0])
        if u<=1200 or u in need:known.add(u)
V=sorted(n for n in known if n<=128)
check(len(V)==30)
with (D/'predecessors.tsv').open('x') as out:
    print('side id p z k p_minus_k k_member g_plus_k g_plus_k_member v_available v_good'.replace(' ','\t'),file=out)
    for row in hard:
        side=row['side']
        p,z,R=map(int,[row['p'],row['z'],row['radius']]);g=z-p
        check(max(R,g+R)<1200 and R<=177 and p>2*R)
        found=[]
        for k in range(1,R):
            if p-k not in known:continue
            vs=[v for v in V if k+v<=R and k+v in known]
            if side=='x':
                ok=[v for v in vs if p-k-v not in known and g+k not in known]
            else:
                check(g<=R or all(z-k-v>p for v in vs))
                ok=[v for v in vs if k not in known and (z-k-v>p or z-k-v not in known)]
            print(side,row['id'],p,z,k,p-k,int(k in known),g+k,int(g+k in known),
                  ','.join(map(str,vs)),','.join(map(str,ok)),sep='\t',file=out)
            found.extend((k+v,v) for v in ok)
        print('id',row['id'],'feasible (radius,probe) through boundary',found)
        check(min(found)==(R,int(row['v'])))
