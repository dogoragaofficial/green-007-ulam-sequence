from collections import Counter
import heapq
with open('pilot/terms.tsv') as f:
    next(f)
    rows=[tuple(map(int,r.split())) for r in f]
print("pilot only")
print("counts",Counter(a for x,a,b in rows).most_common(20))
print("largest a",heapq.nlargest(10,rows,key=lambda r:r[1]))
paths={2:(0,0,0,0,0)}
for x,a,b in rows[2:]:
    paths[x]=tuple(d+(a if a>k else 0) for d,k in zip(paths[b],[16,64,256,1024,10000]))
for j in range(10,20):
    print(j,[(max((d[i]/(x-2),x,d[i]) for x,d in paths.items() if x>>j==1)) for i in range(5)])
