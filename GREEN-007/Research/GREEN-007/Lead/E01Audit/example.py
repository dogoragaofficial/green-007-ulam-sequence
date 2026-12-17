"""Small illustrative example. Independent literal greedy algorithm. Exploratory."""
from itertools import combinations
def pairs(t):
    return [(a,b) for a,b in combinations(u,2) if a+b==t]
u=[1,2]
while u[-1]<56:
    u.append(next(t for t in range(u[-1]+1,u[-1]+u[-2]+1) if len(pairs(t))==1))
print(u)
print("gap before 53:",53-u[u.index(53)-1])
for t in [3,53,56]:
    print(t,pairs(t),t in u)
for a,b in pairs(56):
    if (a,b)!=(3,53): print(a,b,53-a,53-b,53-a in u,53-b in u)
print("regrouped",[(6+t,47+3-t) for t in (1,2) if 6+t in u and 47+3-t in u])
