"""Exploratory finite tests for proposed phase-to-gap estimates, 2026-12-17.
Use python -B without -O. This shares the first script's generator.
"""
from pathlib import Path
import json
import sys
from fractions import Fraction
from math import isqrt
from audit_20261217 import greedy, recount, P, Q, B, arc
if not __debug__:
    raise RuntimeError('Assertions required')
def norm(r):
    return min(r%Q, (-r)%Q)
a = greedy(B)
pairs = recount(a,B)
gaps = {a[i]:a[i]-a[i-1] for i in range(2,len(a))}
outside = [x for x in a if not arc(x)]
def eta(x):
    return Q-3*norm(P*x)
assert all(eta(x)>=0 for x in outside)
def envelope(M):
    return max((eta(x) for x in outside if x>=M),default=0)

topg = max((Fraction(gaps[z]**2,s),z,s,gaps[z]) for z,(s,t) in pairs.items())
tope = max((Fraction(eta(x)**4*x**3,Q**4),x,eta(x)) for x in outside)
for z,(s,t) in pairs.items():
    assert norm(3*P*z)<=2*envelope(s)
assert [x for x in a if norm(3*P*x)==0]==[]
# The threshold is inclusive. A zero envelope is checked by exhaustion.
rows = []
for j in range(16):
    M = 1<<j
    delta = envelope(M)
    zs = [z for z,(s,t) in pairs.items() if s>=M]
    first = next((h for h in range(1,B+1) if norm(3*h*P)<=4*delta),B+1)
    assert all(norm(3*P*z)<=2*delta for z in zs)
    assert all(v-u>=first for u,v in zip([0]+zs,zs))
    assert len(zs)*first <= B
    rows.append([M,delta,len(zs),first,B//first,max((gaps[z] for z in zs),default=0)])
# A five-integer window in the specified turn interval. Try the given rational.
out = []
for k in range(3,317):
    x = next(x for x in range(k*k,k*k+5) if arc(x))
    out.append(x)
assert out==sorted(set(out))
ans={'status':'Exploratory / unverified. Local finite data only.',
     'bound':B,'phase_turns':[P,Q],'max_gap_squared_over_s_z_s_g':[str(topg[0]),*topg[1:]],
     'max_eta_fourth_times_x_cubed_x_numerator':[str(tope[0]),*tope[1:]],
     'M_etaNumerator_count_spacing_cap_maxGap':rows,
     'square_windows_first_five_and_last':[out[:5],out[-1]]}
print(json.dumps(ans))
if len(sys.argv)==2:
    with Path(sys.argv[1]).open('x',encoding='utf-8',newline='\n') as f:
        json.dump(ans,f,indent=2)
        f.write('\n')
