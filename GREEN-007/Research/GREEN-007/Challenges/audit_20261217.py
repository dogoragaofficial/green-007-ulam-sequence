"""GREEN-007, Challenges. 2026-12-17. Exploratory only. No Lean certificate.
Python 3.13 stdlib. Run without -O. No downloads, randomness or input files.
Sources and limitations in Challenges-2026-12-17.md. All indices one-based.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
B = 100_000
P, Q = 409258580317, 10**12  # [Sh] section 7.1, treated as rational only

def arc(x, width=3):
    return Q < width * (P*x % Q) < (width - 1)*Q

def half(x):
    return Q < 4 * (P*x % Q) < 3*Q

def greedy(bound):
    # Store 0,1,2+ representations as two bit masks. Shift earlier members
    # only, avoiding the diagonal. Process positive candidates in order.
    seen = single = many = 0
    limit = (1 << (bound+1))-1
    terms = []
    for z in range(1, bound+1):
        if z <= 2 or (single >> z) & 1:
            terms.append(z)
            new = (seen << z) & limit
            many |= single & new
            single = (single | new) & ~many
            seen |= 1 << z
    return terms

def recount(a, bound=None):
    # Second algorithm. Count all pairs, no saturation. Include every
    # skipped integer in the greedy test if a bound is supplied.
    assert a[:2] == [1,2] and all(x<y for x,y in zip(a,a[1:]))
    if bound is not None:
        count = [0]*(bound+1)
        first = [None]*(bound+1)
        for i,x in enumerate(a):
            if x*2 >= bound:
                break
            for j in range(i+1, len(a)):
                y = a[j]
                if x+y > bound:
                    break
                count[x+y] += 1
                first[x+y] = (x,y)
        assert [1,2]+[z for z in range(3,bound+1) if count[z]==1] == a
        return {z:first[z] for z in a[2:]}
    # Auxiliary lists: enumerate all pairs that could hit a chosen member.
    hits = {x:[] for x in a}
    for x,y in combinations(a,2):
        if x+y in hits:
            hits[x+y].append((x,y))
    assert all(len(hits[x])==1 for x in a[2:])
    return {z:hits[z][0] for z in a[2:]}

def path(z, parents):
    xs = [z]
    while z>2:
        x,y = parents[z]
        assert 0 < x < y and x+y == z
        xs.append(y)
        z = y
    assert z == 2 and sum(parents[x][0] for x in xs[:-1]) == xs[0]-2
    return xs

def digest(a):
    return sha256((','.join(map(str,a))+'\n').encode('ascii')).hexdigest()

def actual():
    a = greedy(B)
    assert a[:13] == [1,2,3,4,6,8,11,13,16,18,26,28,36]
    ps = recount(a,B)
    gaps = {z:z-y for y,z in zip(a[1:],a[2:])}
    depth = {2:0}
    samples = {}
    out = [x for x in a if not arc(x)]
    uses = Counter()
    for z,(s,t) in ps.items():
        assert gaps[z] <= s and s < t and z == s+t
        depth[z] = depth[t]+1
        if arc(z):
            assert not (arc(s) and arc(t))
            for x in [s,t]:
                if not arc(x):
                    uses[x] += 1
        for key,yes in [
            ('half_not_sum_free',half(s) and half(t) and half(z)),
            ('only_larger_outside',arc(z) and arc(s) and not arc(t)),
            ('only_smaller_outside',arc(z) and not arc(s) and arc(t)),
            ('both_outside_inlier_child',arc(z) and not arc(s) and not arc(t)),
            ('outlier_child_two_inside',not arc(z) and arc(s) and arc(t)),
            ('s_over_1000_gap_at_most_2',s>1000 and gaps[z]<=2),
        ]:
            if yes and key not in samples:
                samples[key] = [z,s,t,gaps[z],[P*x % Q for x in [z,s,t]]]
    ans = {'max_value_scanned':B, 'count':len(a), 'last':a[-1], 'term_hash':digest(a),
           'out_W':out,'out_H':[x for x in a if not half(x)],'incidences_W':uses.most_common(),
           'first_examples_z_s_t_g_residues':samples}
    m,z = min(enumerate(a[2:],3),key=lambda p:Fraction(depth[p[1]],p[0]-2))
    ans['min_edges_per_nonseed'] = [m,z,depth[z]]
    ans['min_path'] = path(z,ps)
    ans['checkpoints'] = []
    for n in [64,256,1024,4096,len(a)]:
        u = a[n-1]
        xs = path(u,ps)
        ans['checkpoints'].append({'n':n,'u_n':u,'edges':len(xs)-1,
        'max_gap':max(gaps[x] for x in a[2:n]),
        'sum_smaller':sum(ps[x][0] for x in a[2:n]),
        'threshold_count_gap_mass_s_mass_path_count_path_mass':[
        [K,sum(ps[x][0]>K for x in a[2:n]),
         sum(gaps[x] for x in a[2:n] if ps[x][0]>K),
         sum(ps[x][0] for x in a[2:n] if ps[x][0]>K),
         sum(ps[x][0]>K for x in xs[:-1]),
         sum(ps[x][0] for x in xs[:-1] if ps[x][0]>K)] for K in [4,100,1000,10000]]})
    return ans

def blocks(mode, levels):
    a = [1,2,3,4]
    x = 7
    rows = []
    for k in range(1,levels+1):
        L = 2**k if mode == 'sparse' else 2+x//16
        Y = a[-1]
        last = x+4*(L-1)
        e = 2*x+4
        assert Y+last < e and L>=2 and x%2==1 and e%4==2
        if k>=2:
            assert x == a[-1]+a[-2]
        if mode=='sparse':
            assert x == 15*3**(k-1)-4*2**k
        else:
            assert 4*Y < 3*x
        a.extend(range(x,last+1,4))
        a.append(e)
        if mode=='sparse':
            assert len(a) == 2**(k+1)+k+2
        rows.append([k,x,L,last,e,len(a)])
        x = last+e
    ps = recount(a)
    for k,x,L,last,e,n in rows:
        xs = path(e,ps)
        assert len(xs)-1 == 3*k+2
        assert sum(ps[z][0]>4 for z in xs[:-1]) == 2*k-1
        assert sum(ps[z][0]>4 for z in a[2:n]) == 2*k-1
        assert sum(z%2==0 for z in a[:n]) == k+2
        assert xs[:3]==[e,x+4,x]
        assert ps[e] == (x,x+4)
    assert a[:6] == [1,2,3,4,7,11] and greedy(7)==[1,2,3,4,6]
    return {'mode':mode,'rows_k_start_length_last_join_count':rows,
            'first_16':a[:16],'chain':xs,'term_hash':digest(a)}

def main():
    report = {'status':'Exploratory / unverified. No Lean checks.',
              'python':sys.version.split()[0], 'phase_turns':[P,Q],
              'actual':actual(),'sparse':blocks('sparse',11),'dense':blocks('dense',8)}
    print(json.dumps(report,indent=2))
    if len(sys.argv)==2:
        with Path(sys.argv[1]).open('x',encoding='utf-8',newline='\n') as f:
            json.dump(report,f,indent=2)
            f.write('\n')
if __name__ == '__main__':
    main()
