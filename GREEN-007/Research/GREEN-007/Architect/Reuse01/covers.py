"""Finite exploratory difference/sum tests using only the seed recurrence."""
from itertools import combinations
import json
from pathlib import Path
assert __debug__
def prefix(n):
    U=set()
    for x in range(1,n+1):
        if x<=2 or sum(x-u in U for u in U if 2*u<x)==1: U.add(x)
    return U
U=prefix(4096)
K=[1,2,3,4]
L={1:K,2:K+[16,36,53,69,102,138],3:K+[6,8],4:K+[8,18,36,69,72]}
def at_left(W,e,r):
    # e is the one exception, so remove it. Only allow the remaining labels D or B.
    def go(i,D,B):
        if i==len(W):return D,B
        w=W[i]
        if w==e:return go(i+1,D,B)
        if ((r>0 and r+w in U) or (r==0 and sum(w-v in U for v in D)<2)):
            q=go(i+1,D+[w],B)
            if q:return q
        if w+e not in U and w+2*e not in U and all(w-v not in U for v in B):
            return go(i+1,D,B+[w])
    return go(0,[],[])
def at_right(W,r=0,limit=20000):
    # bits A=1,B=2,D=4. D cannot contain three vertices at a directed corner.
    # A and B have no internal difference and no cross-sum in U.
    count=0
    N=len(W)
    forbid=[[] for _ in W]
    for i,w in enumerate(W):
        incident=[j for j in range(i) if w-W[j] in U]
        if not r:
            for a,b in combinations(incident,2):
                for s,t,u in [(a,b,i),(b,i,a),(i,a,b)]:
                    forbid[s].append((t,u))
    adj=[[ (j,abs(w-v) in U,v+w in U) for j,v in enumerate(W) if j!=i and (abs(w-v) in U or w+v in U)] for i,w in enumerate(W)]
    def go(dom):
        nonlocal count
        count+=1
        if count>limit:raise TimeoutError
        todo=[i for i,d in enumerate(dom) if d in [1,2,4]]
        while todo:
            i=todo.pop()
            c=dom[i]
            if c==4:
                for j,k in forbid[i]:
                    if dom[j]!=4 and dom[k]!=4:continue
                    a=k if dom[j]==4 else j
                    d=dom[a]&3
                    if not d:return None
                    if d!=dom[a]:
                        dom[a]=d
                        if d in (1,2):todo.append(a)
            else:
                for a,diff,ad in adj[i]:
                    d=dom[a]&~((c if diff else 0)|((3-c) if ad else 0))
                    if not d:return None
                    if d!=dom[a]:
                        dom[a]=d
                        if d in [1,2,4]:todo.append(a)
        if all(d in [1,2,4] for d in dom):return dom
        j=max((i for i,d in enumerate(dom) if d not in [1,2,4]),key=lambda i:(int(dom[i]!=7),len(adj[i])+len(forbid[i])))
        for v in (4,1,2):
            if dom[j]&v:
                d=dom.copy()
                d[j]=v
                ans=go(d)
                if ans:return ans
    try:
        g=go([7 if not r or r+v in U else 3 for v in W])
    except TimeoutError:return "timeout"
    if not g:return False
    return [[w for w,c in zip(W,g) if c==q] for q in (1,2,4)]
if __name__=="__main__":
    left={}
    for e,W in L.items():
        small=[r for r in range(1,max(W)+1) if r not in U and at_left(W,e,r)]
        bigger=[r for r in small if at_left(sorted(v for v in U if v<=138),e,r)]
        left[e]=dict(W=W,small=small,bigger=bigger,large=at_left(W,e,0))
    print(left,flush=True)
    right={}
    for h in [8,57,138,206,339,500,800,1024,1536,2048]:
        W=sorted(w for w in U if w<=h)
        q=at_right(W)
        print(h,len(W),str(q)[:100],flush=True)
        right[h]=q
        if q==False or q=="timeout":break
    Path("covers.json").write_text(json.dumps(dict(left=left,right=right),indent=2)+"\n",encoding="utf-8")
