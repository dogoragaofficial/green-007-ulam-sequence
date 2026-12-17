"""Internal arithmetic retest only, 17 Dec 2026. Use python -B without -O.
Read the archived exploratory output and rebuild the real prefix by reflection.
No import from the first calculation, no use of Lean or external packages.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json
import sys

if not __debug__:
    raise RuntimeError('Assertions required')
r = json.loads(Path('audit_20261217.json').read_text(encoding='utf-8'))
assert r['phase_turns']==[409258580317,10**12]
p,d = r['phase_turns']
def inside(x):
    return d < 3*((p*x)%d) < 2*d

def fingerprint(xs):
    return sha256((','.join(str(x) for x in xs)+'\n').encode()).hexdigest()

u = r['actual']
N = 100000
assert u['max_value_scanned']==N
a = [1,2]
mem = (1<<1)|(1<<2)
rev = (1<<(N-1))|(1<<(N-2))
pairs = {}
g = {}
h = {2:0}
first = {}
uses = Counter()
for z in range(3,N+1):
    # Bits i of the intersection mean i and z-i are already present.
    # Restrict to 1 <= i < z/2, valid also for even z.
    hit = mem & (rev >> (N-z)) & ((1 << ((z+1)//2))-1)
    if hit.bit_count()!=1:
        continue
    s = hit.bit_length()-1
    t = z-s
    pairs[z] = (s,t)
    g[z] = z-a[-1]
    h[z] = h[t]+1
    assert 0<g[z]<=s<t<z
    mem |= 1<<z
    rev |= 1<<(N-z)
    a.append(z)
    if inside(z):
        for x in (s,t):
            if not inside(x):
                uses[x]+=1
    for name,q in [('larger_only_over_1000',z>1000 and inside(z) and inside(s) and not inside(t)),
                   ('s_over_1000_gap_le_2',s>1000 and g[z]<=2),
                   ('s_over_1000_gap_le_3',s>1000 and g[z]<=3)]:
        if q:
            first.setdefault(name,[len(a),z,s,t,g[z]])
assert len(a)==u['count'] and a[-1]==u['last'] and fingerprint(a)==u['term_hash']
assert [z for z in a if not inside(z)] == u['out_W']
assert [z for z in a if not (d<4*(p*z%d)<3*d)] == u['out_H']
assert dict(u['incidences_W'])==dict(uses)
for z,s,t,gap,res in u['first_examples_z_s_t_g_residues'].values():
    assert pairs[z]==(s,t) and g[z]==gap and res==[x*p%d for x in [z,s,t]]
m,zmin,dep = u['min_edges_per_nonseed']
assert (a[m-1],h[zmin])==(zmin,dep)
assert all(h[z]*(m-2)>=dep*(i-2) for i,z in enumerate(a[2:],3))
ans = {'status':'Exploratory / unverified. Internal retest only.', 'first':first,
       'minimum_gap_s_over_1000':min((g[z],z,pairs[z]) for z in pairs if pairs[z][0]>1000),
       'largest_gaps':[[a.index(z)+1,z,g[z],pairs[z]] for z in g if g[z]==max(g.values())],
       'subset_checks':[]}
for n in [m]+[q['n'] for q in u['checkpoints']]:
    z = a[n-1]
    chain = [z]
    while z!=2:
        z = pairs[z][1]
        chain.append(z)
    assert len(chain)==h[a[n-1]]+1
    if n==m:
        assert chain==u['min_path']
    rows = []
    for K in (4,100,1000,10000):
        big = [z for z in a[2:n] if pairs[z][0]>K]
        over = [z for z in chain[:-1] if pairs[z][0]>K]
        rows.append([K,len(big),sum(g[z] for z in big),sum(pairs[z][0] for z in big),
                     len(over),sum(pairs[z][0] for z in over)])
        assert a[n-1]-2 == sum(g[z] for z in a[2:n]) == sum(pairs[z][0] for z in chain[:-1])
    if n==m:
        ans['minimum_path_large_steps_n_z_s_t_g']=[[a.index(z)+1,z,*pairs[z],g[z]] for z in chain[:-1] if pairs[z][0]>1000]
    else:
        chk = next(v for v in u['checkpoints'] if v['n']==n)
        assert chk['threshold_count_gap_mass_s_mass_path_count_path_mass']==rows
        assert (chk['max_gap'],chk['sum_smaller'])==(max(g[z] for z in a[2:n]),sum(pairs[z][0] for z in a[2:n]))
        assert (chk['edges'],chk['u_n'])==(len(chain)-1,a[n-1])
    ans['subset_checks'].append([n,a[n-1],len(chain)-1,rows[2]])

# Rebuild both auxiliary models and recover their pairs by subtraction.
for case,levels in [('sparse',11),('dense',8)]:
    w = r[case]
    xs = [1,2,3,4]
    for k in range(1,levels+1):
        x = xs[-2]+xs[-1]
        L = 2**k if case=='sparse' else 2+x//16
        b = [x+4*j for j in range(L)]
        e = b[0]+b[1]
        xs += b+[e]
        assert [k,x,L,b[-1],e,len(xs)] == w['rows_k_start_length_last_join_count'][k-1]
    assert xs==sorted(set(xs)) and fingerprint(xs)==w['term_hash']
    S = set(xs)
    pred = {}
    for z in xs[2:]:
        sol = []
        for s in xs:
            if 2*s>=z:
                break
            if z-s in S:
                sol.append(z-s)
        assert len(sol)==1
        pred[z]=sol[0]
    path = [xs[-1]]
    while path[-1]!=2:
        path.append(pred[path[-1]])
    assert path==w['chain']
    assert xs[4]==7 and a[4]==6
    ans[case+'_length_join_edges']=[len(xs),xs[-1],len(path)-1]
print(json.dumps(ans))
if len(sys.argv)==2:
    with Path(sys.argv[1]).open('x',encoding='utf-8',newline='\n') as f:
        json.dump(ans,f,indent=2)
        f.write('\n')
