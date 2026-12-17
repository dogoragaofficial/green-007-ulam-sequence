"""17 Dec 2026. Recheck chosen certificates. Exploratory, not proof input."""
from itertools import combinations
assert __debug__
U={1,2}
for x in range(3,257):
    if sum(x-i in U for i in U if i*2<x)==1:U.add(x)
def V(h):
    return {i for i in U if i<=h}
def E(v,w):
    return v in U and w in U and abs(v-w) in U
def free(W):
    return all(not E(v,w) for v,w in combinations(W,2))
def T(r,h):
    return {v for v in V(h) if r+v in U}
def cycles(seq):
    assert len(seq)%2==1 and all(E(x,y) for x,y in zip(seq,seq[1:]+seq[:1]))
def disjoint(*sets):
    A=set().union(*sets)
    assert len(A)==sum(map(len,sets))
    return A
def edges(L):
    assert all(v<w and E(v,w) for v,w in L)
    return disjoint(*L)
def model(h,P,R,B,a=None):
    assert disjoint(P,R,B)==V(h)
    assert free(B)
    if a is None:
        assert free(R)
    else:
        assert a in V(h) and R<=T(a,h)
    print('model',h,'P',sorted(P),'R',sorted(R),'B',sorted(B),'a',a)
print("prefix",sorted(V(154)))
assert len(V(128))==30
K=V(8)
for r in sorted(K): print('small translate',r,sorted(T(r,8)))
assert max(len(T(r,128)) for r in V(128))==9
assert len(edges([(1,48),(57,126),(106,114),(99,102),(28,97),(26,62),(13,82),
                  (18,87),(36,38),(11,47),(53,69),(3,72),(8,16),(2,4)]))==28
assert T(2,57).isdisjoint({47,48,53,57})
assert edges([(47,48),(53,57)])=={47,48,53,57}
cycles([1,2,3])
cycles([4,6,8])
cycles([2,4,6])
C=[1,2,3,4]
A=[6,8,11,47,53]
B=[16,18,36,72,69]
assert all(E(v,w) for v,w in combinations(C,2))
cycles(A)
cycles(B)
assert disjoint(A,B,C)<=V(72)
templates=dict(A=(8,77),B=(47,48),C=(53,57),D=(69,72),E=(1,2),F=(4,6),G=(36,38),H=(18,26))
assert edges(list(templates.values()))<=V(77)
for a in sorted(V(77)):
    valid=[''.join(p) for p in ('ABCD','EFGB','FHGC','HGBD') if
           all(v+a not in U for name in p for v in templates[name])]
    assert valid
    print('packings',a,','.join(valid))
# Simpler lower bound 14 when there is exactly one shared summand.
clique2={2,3,4,6}
assert all(E(v,w) for v,w in combinations(clique2,2))
E2=edges([(1,48),(36,38),(69,72),(8,77),(13,82),(11,47),(16,18),
          (26,62),(28,97),(99,102),(53,57),(106,114)])
assert len(E2)==24 and disjoint(E2,clique2)<=V(114)
assert max(len(T(r,114)) for r in V(114))<=9 and len(V(114))==29
# Abstract models do not require these partitions to arise from actual gaps.
R={1,2,4,6,11,16,26,36}
model(56,{47},R,{3,8,13,18,28,38,48,53},2)
model(76,{47,53,72},R,{3,8,13,18,28,38,48,57,62,69},2)
model(128,{1,2,6,36},{3,8,13,18,28,38,47,57,62,69,99,106},
      {4,11,16,26,48,53,72,77,82,87,97,102,114,126})
print('Finite checks passed. Exploratory, no Lean claim.')
