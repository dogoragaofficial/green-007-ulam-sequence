"""Reuse01. One coordinate at a time, never restarting at a block boundary."""
import csv, json, sys, itertools
from pathlib import Path
from collections import Counter,deque
from contextlib import ExitStack
from math import ceil
out=Path(sys.argv[1])
stack=ExitStack()
def need(b,*args):
    if not b: raise ValueError(args)
def writer(name,header):
    f=stack.enter_context((out/(name+'.tsv')).open('x',newline=''))
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(header.split())
    return w.writerow

def greedy(adj,E):
    choice=[None]*len(E)
    owner={}
    for i,edges in enumerate(adj):
        for r,v in edges:
            if E[i]-r not in owner:
                choice[i]=(r,v); owner[E[i]-r]=i
                break
    return choice,owner

def match(adj,E):
    # Alternating paths from every free gap. Reachability from all remaining
    # free gaps later supplies a separate cardinality check for the assignment.
    chosen,owner=greedy(adj,E)
    for root,edge in enumerate(chosen):
        if edge: continue
        queue=deque([root]); prev={root:None}; solved=False
        while queue and not solved:
            i=queue.popleft()
            for r,v in adj[i]:
                q=E[i]-r
                if q not in owner:
                    step=(r,v)
                    while True:
                        owner[E[i]-step[0]]=i; chosen[i]=step
                        if i==root: break
                        i,step=prev[i]
                    solved=True; break
                j=owner[q]
                if j not in prev:
                    prev[j]=(i,(r,v)); queue.append(j)
    free=[i for i,rv in enumerate(chosen) if rv is None]
    void=[i for i in free if not adj[i]]
    left={i for i in free if adj[i]}; queue=deque(sorted(left)); right=set()
    while queue:
        i=queue.popleft()
        for r,v in adj[i]:
            q=E[i]-r
            if q in right: continue
            right.add(q)
            need(q in owner,'unused neighbor',i,q)
            j=owner[q]
            if j not in left:
                left.add(j);queue.append(j)
    need(len(owner)==len(E)-len(free),'owner')
    need(len(free)==len(void)+len(left)-len(right),'deficiency')
    need(all(rv is None or (rv in adj[i] and owner[E[i]-rv[0]]==i) for i,rv in enumerate(chosen)),'bad matching')
    cert=dict(empty=[i+1 for i in void],competing=[i+1 for i in sorted(left)],neighbors=sorted(right),
              uncovered=[i+1 for i in free])
    return chosen,cert
def first(adj): return [r[0] if r else None for r in adj]
def stats(chosen,E,ids):
    raw=[(i,E[i]-chosen[i][0]) for i in ids if chosen[i]]
    keys=Counter(key for i,key in raw)
    worst=max(keys,key=keys.get,default=None)
    return [len(ids),len(raw),len(keys),len(raw)-len(keys),worst,keys.get(worst,0)]
def load():
    groups=[]; summaries=[]; masks=Counter(); source=Counter(); legacy=Counter(); holes=Counter()
    wrong=0; raw_misses=[]; first_diff=None
    with (out/'first.tsv').open() as f:
        next(f)
        for i,line in enumerate(f,1):
            ident,p,z,a,v,c,d,mask,up=map(int,line.split())
            if ident>len(groups): groups.append([]);summaries.append((p,z,a))
            need(ident==len(groups) and summaries[-1]==(p,z,a),'gap alignment')
            groups[-1].append((v,c,d,mask))
            h=z-p-v
            if up in (1,2):
                wrong+=1
                if first_diff is None: first_diff=[i,p,z,v,c,d,h]
            for bit,u,w in ((1,c,d),(2,d,c)):
                if up&bit:
                    need(u+h==z-w,'label')
                    source[u,h]+=1; legacy[w,h]+=1; holes[z-w]+=1
            if not mask: raw_misses.append([ident,p,z,a,v,c,d])
            masks[mask]+=1
    changed=sum(source[k]!=legacy[k] for k in set(source)|set(legacy))
    control=dict(rows=i,wrong_source_rows=wrong,first_credit_discrepancy=first_diff,
                 correct_keys=len(source),legacy_keys=len(legacy),changed_keys=changed,
                 corrected_3_143=source[3,143],missing_168=holes[168],first_orientation_masks=dict(masks))
    need([wrong,len(source),len(legacy),changed,source[3,143],holes[168]]==[2065,230872,230803,2208,1322,14267],'correction')
    need(len(groups)==7591 and all(len(g)==30 for g in groups),'row totals')
    (out/'control.json').open('x').write(json.dumps(control,indent=2)+'\n')
    return groups,summaries,raw_misses
def near(side):
    graph=[]
    with (out/'near.tsv').open() as f:
        next(f)
        for i,line in enumerate(f):
            fields=line.rstrip('\n').split('\t')
            limit=max(1024,G[i])
            need(int(fields[0])==i+1 and int(fields[1+side])>=limit,'incomplete')
            rv=[]
            for item in fields[3+side].split(','):
                if not item: continue
                r,v=map(int,item.split(':'))
                if r>limit:break
                rv.append((r,v))
            need(rv and rv==sorted(set(rv)),'near list',i)
            graph.append(rv)
    need(len(graph)==len(rows),'near length')
    return graph

def write_case(tag,chosen,cert=None):
    if cert is not None:
        certificates[S+'_'+tag]=cert
    coords={}; repeats=set(); cross=set(); local=set()
    for i,rv in enumerate(chosen):
        p,z,a=rows[i]
        if rv is None:
            obstruct([S,tag,i+1,p,z,a,G[i],J[i],'no_edge' if cert and i+1 in set(cert['empty']) else 'unmatched','','',''])
            continue
        r,v=rv
        u,w=(r,p+v-r) if S=='x' else (p+v-r,r)
        x,y=p-u,z-w
        key=E[i]-r
        need(key==(x if S=='x' else y) and y==u+G[i]-v and x==w-v,'orientation')
        witness([S,tag,i+1,J[i],p,z,a,G[i],v,u,w,x,y,key,r,G[i]-v,key-(E[i-1] if i else 0)])
        if key in coords:
            j=coords[key]
            repeats.add(i)
            if J[j]!=J[i]: cross.add(i)
            obstruct([S,tag,i+1,p,z,a,G[i],J[i],'repeat',key,j+1,rows[j][1]])
        else: coords[key]=i
    for group,ids in scopes:
        total,n,uniq,extra,key,mult=stats(chosen,E,ids)
        valid=[i for i in ids if chosen[i]]
        radii=sorted(chosen[i][0] for i in valid)
        mx=max(valid,key=lambda i:chosen[i][0],default=None)
        quant=lambda pct:radii[(pct*n+99)//100-1] if n else None
        row=[S,tag,group,total,n,total-n,uniq,extra,sum(i in repeats for i in valid),
             sum(i in cross for i in valid),key,mult,quant(50),quant(95),quant(100),
             rows[mx][1] if mx is not None else None,sum(r>128 for r in radii),
             sum(chosen[i][0]>=G[i] for i in valid),sum(i>0 and E[i]-chosen[i][0]<=E[i-1] for i in valid)]
        blocks(row)
        if group=='all': print('case',*row,flush=True)
def first_list(row):
    # Ordered by v, then increasing (s,t) before decreasing.
    v,c,d,mask=row
    return [(u if S=='x' else w,v) for bit,u,w in ((1,c,d),(2,d,c)) if mask&bit]
def run_side():
    firstgraph=[[rv for row in group for rv in first_list(row)] for group in groups]
    write_case('first',first(firstgraph))
    write_case('nearest_first',first([sorted(alts) for alts in firstgraph]))
    write_case('match_first',*match([sorted(alts) for alts in firstgraph],E))
    for k in range(30):
        v=groups[0][k][0]
        g=[first_list(group[k]) for group in groups]
        pick=first(g)
        best,cert=match(g,E)
        certificates[S+'_probe'+str(v)]=cert
        for label,ids in scopes:
            probe([S,v,label,*stats(pick,E,ids),sum(not g[i] for i in ids),sum(best[i] is not None for i in ids),
                   sum(best[i] is None and bool(g[i]) for i in ids)])
        for i,rv in enumerate(best):
            if rv: probesol([S,v,i+1,E[i]-rv[0]])
    del firstgraph
    g=near(int(S=='y'))
    B=max(alts[0][0] for alts in g)
    print(S,'candidate count',sum(map(len,g)),'max local minimum',B)
    write_case('nearest',first(g))
    write_case('greedy',greedy(g,E)[0])
    def limited(r):
        return [[item for item in options if item[0]<=r] for options in g]
    def trial(r):
        return match(limited(r),E)
    write_case('cap128',*trial(128))
    write_case('strict_gap',*match([[rv for rv in opts if rv[0]<G[i]] for i,opts in enumerate(g)],E))
    result=trial(B)
    if result[1]['uncovered']:
        a,b=B,1024
        need(not trial(b)[1]['uncovered'],'bound unresolved')
        while b-a>1:
            m=(a+b)//2
            if trial(m)[1]['uncovered']: a=m
            else: b=m
        B=b; result=trial(B)
    print(S,'smallest successful tested cap',B)
    write_case('tight',*result)
    write_case('one_less',*trial(B-1))
    for i,opts in enumerate(g):
        p,z,a=rows[i]; r,v=opts[0]
        minima([S,i+1,J[i],p,z,a,G[i],r,v,E[i]-r,sum(rr<=128 for rr,vv in opts),
                sum(rr<G[i] for rr,vv in opts),sum(rr<=B for rr,vv in opts),
                B,int(r==B),E[i]-r-(E[i-1] if i else 0)])
    del g
if __name__=='__main__':
    with stack:
        # A small augmenting-path case plus a collision and an empty vertex.
        demo,cert=match([[(1,1),(2,1)],[(2,1)],[(3,1)],[]],[4,5,6,7])
        need(demo[0]==(2,1) and len(cert['uncovered'])==2 and cert['empty']==[4] and cert['neighbors']==[3],'demo')
        groups,rows,miss=load()
        J=[z.bit_length()-1 for p,z,a in rows]
        G=[z-p for p,z,a in rows]
        scopes=[('all',list(range(len(rows)))),('a339',[i for i,item in enumerate(rows) if item[2]==339])]
        scopes += [(str(j),[i for i,b in enumerate(J) if b==j]) for j in range(12,26)]
        certificates={}
        blocks=writer('blocks','side rule scope gaps assigned unassigned distinct_in_scope repeats_in_scope repeats_global first_owner_other_block mode_value mode_count r50 r95 rmax z_at_rmax r_gt128 r_ge_g reaches_previous')
        witness=writer('witnesses','side rule id j p z a g v s t x y coordinate radius h clearance')
        obstruct=writer('obstructions','side rule id p z a g j type coordinate first_id first_z')
        probe=writer('probes','side v scope gaps assigned_first distinct_first extra_first mode_value mode_count no_good_first_pair matched_global unmatched_with_candidates')
        probesol=writer('probe_selections','side v id coordinate')
        minima=writer('minima','side id j p z a g min_r v coordinate n_radius128 n_strict_gap n_tight tight_cap forces_cap clearance')
        bad=writer('bad_first','id p z a v c d')
        for row in miss: bad(row)
        for S in ('x','y'):
            E=[row[int(S=='y')] for row in rows]
            run_side()
        with (out/'certificates.json').open('x') as f: json.dump(certificates,f,sort_keys=True)
        print('comparison complete')
