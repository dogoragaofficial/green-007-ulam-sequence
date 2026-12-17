"""Exploratory finite nonvacuity and prefix check. No role in Lean proofs."""
from pathlib import Path
from itertools import combinations
import re, sys
assert __debug__
print(sys.version)
limit = 2**15
multiplicity = [0]*(limit+1)
terms = []
for k in range(1,limit+1):
    if k <= 2 or multiplicity[k] == 1:
        for older in terms:
            if k+older>limit: break
            multiplicity[k+older] += 1
        terms.append(k)
src=Path("Run01/ForceDefs.lean").read_text(encoding="utf-8")
expected=[int(k) for k in re.search(r'def prefixList .*?\[(.*?)\]',src).group(1).split(',')]
assert [k for k in terms if k<=154]==expected
print("Listed prefix through 154 matches",len(expected),"members. Number of unordered distinct pairs for 154:",multiplicity[154])
U=set(terms)
for h in (57,77):
    found=False
    for m in range(len(terms)-2):
        p,z=terms[m+1:m+3]
        if z-p<=h: continue
        found=True
        rows=[]
        for v in expected:
            if v>h: break
            pairs=[(s,p+v-s) for s in terms if v<s<p and v<p+v-s<p and p+v-s in U and 2*s!=p+v]
            assert pairs
            good=[(s,t,p-s,z-t) for s,t in pairs if p-s not in U and z-t not in U]
            if good:rows.append((v,good[0]))
        assert len(rows)>=(2 if h==57 else 4)
        print("h, slot, p, z, gap, good row count:",h,m,p,z,z-p,len(rows))
        print("examples (v,(s,t,x,y))",rows[:4])
        break
    assert found
print("Exploratory screen only. No external data or proof inputs.")
